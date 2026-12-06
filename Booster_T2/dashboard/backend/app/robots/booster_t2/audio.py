"""Booster T2 microphone for the dashboard (Sensors page, Microphone panel).

The robot's audio service is reached the way the Booster SDK's
``AudioManager`` / ``AudioCaptureStream`` reach it (Fake_booster_t2
docs/AUDIO_PROTOCOL.md), over ROS 2 with the wire-identical types of the
``booster_msgs`` package (ros2_ws/src/booster_sdk_msgs). No SDK is linked:

* one Booster RPC channel per method: ``/booster/audio/<method>Req`` /
  ``...Resp`` (DDS ``rt/booster/audio/...``), ``RpcReqMsg`` / ``RpcRespMsg``
  with JSON header and body, correlated by ``uuid``;
* ``register_client`` -> ``init_capture_stream`` -> ``start_capture_stream``,
  then ``AudioCaptureFrameTopic`` samples on the topic the service names;
  ``stop_capture_stream`` + ``destroy_capture_stream`` when done.

Sessions are on demand: the API "touches" the lease on every monitored read
and while a listener is connected; ``AudioSessionController`` opens a session
while the lease is held and closes it ``LEASE_S`` after the last read. This
module has no rclpy (``ros/audio_bridge.py`` provides the transport), and no
audio processing beyond the level meter: PCM is relayed as received.
"""

from __future__ import annotations

import itertools
import json
import logging
import math
import threading
import time
from collections import deque
from dataclasses import dataclass
from typing import Any, Callable, Optional, Sequence

from app.models.audio import AudioStatus, AudioStreamState

logger = logging.getLogger(__name__)

CHANNEL_PREFIX = "rt/booster/audio/"
SERVICE_LABEL = "Booster audio service (rt/booster/audio)"
CAPTURE_STREAM_SESSION = 3  # booster_msgs::audio::SessionType::CAPTURE_STREAM_SESSION
# What the dashboard asks for (the Booster SDK's PcmFormat default); the service may answer otherwise.
REQUESTED_FORMAT = {"sample_rate_hz": 16000, "channels": 1, "bits_per_sample": 16}
METHODS = ("register_client", "init_capture_stream", "start_capture_stream", "stop_capture_stream",
           "destroy_capture_stream")

LEASE_S = 5.0  # a session is kept this long after the last monitored read
STALE_MS = 2000  # LIVE -> STALE without frames for this long
REOPEN_S = 10.0  # no frames for this long: close the session and open a new one
RETRY_S = 2.0  # pause after a failed call before trying again
BUFFER_S = 2.0  # PCM kept for listeners
LEVEL_FRAMES = 10  # level meter window (10 x 20 ms)
SILENCE_DBFS = -120.0

# Reply timeouts (s). The service must answer stop within 500 ms and destroy within 1 s for the SDK.
CALL_TIMEOUT_S = {"stop_capture_stream": 0.5, "destroy_capture_stream": 1.0}
DEFAULT_TIMEOUT_S = 3.0

# Return codes as the SDK reports them (docs/AUDIO_PROTOCOL.md section 1.4).
RC_TIMEOUT = 100
RC_BAD_REPLY = 500

# Keys (and JSON types) a reply must carry, as the SDK checks them.
REQUIRED_KEYS: dict[str, dict[str, type]] = {
    "register_client": {"client_id": str},
    "init_capture_stream": {"session_id": int, "data_topic_name": str, "raw_enabled": bool, "naec_enabled": bool,
                            "actual_raw_format": dict, "actual_naec_format": dict},
}


class AudioCallError(Exception):
    def __init__(self, method: str, rc: int, message: str = "") -> None:
        super().__init__(f"{method}: rc={rc}{' ' + message if message else ''}")
        self.method = method
        self.rc = rc
        self.message = message


def _is_type(value: Any, kind: type) -> bool:
    if kind is int:
        return isinstance(value, int) and not isinstance(value, bool)
    if kind is str:
        return isinstance(value, str) and value != ""
    return isinstance(value, kind)


def request_header() -> str:
    return json.dumps({"api_id": 0, "expect_response": True})


def parse_reply(method: str, header: str, body: str) -> dict[str, Any]:
    """A reply's body, or AudioCallError with the code the SDK would return."""
    try:
        status = json.loads(header or "{}").get("status", 0)
    except (ValueError, AttributeError):
        raise AudioCallError(method, RC_BAD_REPLY, "reply header is not JSON") from None
    if status != 0:
        raise AudioCallError(method, int(status) if isinstance(status, int) else RC_BAD_REPLY, "RPC status")
    try:
        data = json.loads(body or "")
    except ValueError:
        raise AudioCallError(method, RC_BAD_REPLY, "reply body is not JSON") from None
    if not isinstance(data, dict) or not _is_type(data.get("ret_code"), int):
        raise AudioCallError(method, RC_BAD_REPLY, "reply has no integer ret_code")
    if data["ret_code"] != 0:
        raise AudioCallError(method, data["ret_code"], str(data.get("ret_msg", "")))
    for key, kind in REQUIRED_KEYS.get(method, {}).items():
        if not _is_type(data.get(key), kind):
            raise AudioCallError(method, RC_BAD_REPLY, f"reply lacks {key}")
    return data


def ros_topic(dds_topic: str) -> tuple[str, bool]:
    """ROS 2 name of a DDS topic, and whether it must be used verbatim (no ``rt/`` prefix on the wire)."""
    if dds_topic.startswith("rt/"):
        return "/" + dds_topic[3:], False
    return dds_topic, True


def frame_matches(session_type: int, session_id: int, client_id: str, want_session: int, want_client: str) -> bool:
    """The SDK's filter: only frames of this capture session reach the application."""
    return session_type == CAPTURE_STREAM_SESSION and session_id == want_session and client_id == want_client


def _dbfs(amplitude: float) -> float:
    return max(SILENCE_DBFS, 20 * math.log10(amplitude / 32768.0)) if amplitude > 0 else SILENCE_DBFS


def level_dbfs(samples: Sequence[int]) -> tuple[float, float]:
    """(RMS, peak) of 16-bit samples in dBFS; -120 for digital silence."""
    if not samples:
        return SILENCE_DBFS, SILENCE_DBFS
    return _dbfs(math.sqrt(sum(s * s for s in samples) / len(samples))), _dbfs(max(abs(s) for s in samples))


@dataclass(frozen=True)
class AudioChunk:
    seq: int
    pcm: bytes  # s16le, interleaved
    rate: int
    channels: int


class AudioStore:
    """Session state, recent PCM and the level meter; written by the ROS side, read by the API."""

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self._lock = threading.Lock()
        self._lease_until = 0.0
        self._listeners = 0
        self._state = AudioStreamState.IDLE
        self._detail = "No capture session (opened while the Microphone panel is shown)"
        self._setup_error: Optional[str] = None
        self._session_id: Optional[int] = None
        self._topic: Optional[str] = None
        self._rate: Optional[int] = None
        self._channels: Optional[int] = None
        self._frames = 0
        self._seq = 0
        self._last_frame: Optional[float] = None
        self._arrivals: deque[float] = deque(maxlen=100)
        self._levels: deque[tuple[float, int, int]] = deque(maxlen=LEVEL_FRAMES)  # (sum of squares, count, peak)
        self._chunks: deque[AudioChunk] = deque()

    # ---- lease (API side) -----------------------------------------------------------------

    def touch(self) -> None:
        with self._lock:
            self._lease_until = self._clock() + LEASE_S

    def open_listener(self) -> None:
        with self._lock:
            self._listeners += 1

    def close_listener(self) -> None:
        with self._lock:
            self._listeners = max(0, self._listeners - 1)
            self._lease_until = max(self._lease_until, self._clock() + LEASE_S)

    def wanted(self) -> bool:
        with self._lock:
            return self._listeners > 0 or self._clock() < self._lease_until

    # ---- session state (controller side) --------------------------------------------------

    def set_setup_error(self, message: str) -> None:
        with self._lock:
            self._setup_error = message

    def set_state(self, state: AudioStreamState, detail: str) -> None:
        with self._lock:
            self._state = state
            self._detail = detail

    def begin_session(self, session_id: int, topic: str, rate: int, channels: int) -> None:
        with self._lock:
            self._state = AudioStreamState.CONNECTING
            self._detail = "Capture session open; waiting for the first frame"
            self._session_id, self._topic, self._rate, self._channels = session_id, topic, rate, channels
            self._last_frame = None
            self._arrivals.clear()
            self._levels.clear()
            self._chunks.clear()

    def end_session(self, state: AudioStreamState, detail: str) -> None:
        with self._lock:
            self._state, self._detail = state, detail
            self._session_id = None
            self._last_frame = None
            self._levels.clear()
            self._chunks.clear()

    def frame_age_s(self) -> Optional[float]:
        with self._lock:
            return None if self._last_frame is None else self._clock() - self._last_frame

    def put_frame(self, samples: Sequence[int], pcm: bytes, rate: int, channels: int) -> None:
        """One frame of the open session (already matched to it)."""
        sumsq = sum(s * s for s in samples)
        peak = max((abs(s) for s in samples), default=0)
        now = self._clock()
        with self._lock:
            if self._session_id is None:
                return
            self._seq += 1
            self._frames += 1
            self._last_frame = now
            self._arrivals.append(now)
            self._rate, self._channels = rate, channels
            self._levels.append((float(sumsq), len(samples), peak))
            self._chunks.append(AudioChunk(self._seq, pcm, rate, channels))
            while self._chunks and len(self._chunks) * max(1, len(samples) // max(1, channels)) > BUFFER_S * rate:
                self._chunks.popleft()

    # ---- reads (API side) -----------------------------------------------------------------

    def chunks_after(self, seq: int) -> list[AudioChunk]:
        with self._lock:
            return [c for c in self._chunks if c.seq > seq]

    def latest_seq(self) -> int:
        with self._lock:
            return self._seq

    def format(self) -> tuple[Optional[int], Optional[int]]:
        with self._lock:
            return self._rate, self._channels

    def snapshot(self, robot_id: str, base_url: str) -> AudioStatus:
        now = self._clock()
        with self._lock:
            if self._setup_error is not None:
                return AudioStatus(robot_id=robot_id, available=False, state=AudioStreamState.UNAVAILABLE,
                                   detail=self._setup_error, service=SERVICE_LABEL)
            state, detail = self._state, self._detail
            age = None if self._last_frame is None else now - self._last_frame
            if self._session_id is not None and age is not None:
                if age * 1000 < STALE_MS:
                    state, detail = AudioStreamState.LIVE, "Receiving the robot's microphone"
                else:
                    state, detail = AudioStreamState.STALE, f"No frame for {age:.1f} s"
            recent = [t for t in self._arrivals if now - t <= 1.0]
            level = peak = None
            if self._levels and state in (AudioStreamState.LIVE, AudioStreamState.STALE):
                count = sum(v[1] for v in self._levels)
                level = _dbfs(math.sqrt(sum(v[0] for v in self._levels) / count) if count else 0.0)
                peak = _dbfs(max(v[2] for v in self._levels))
            return AudioStatus(
                robot_id=robot_id,
                available=True,
                state=state,
                detail=detail,
                service=SERVICE_LABEL,
                topic=self._topic,
                session_id=self._session_id,
                sample_rate=self._rate,
                channels=self._channels,
                frames=self._frames,
                fps=float(len(recent)) if self._session_id is not None else None,
                age_ms=None if age is None else int(age * 1000),
                level_dbfs=None if level is None else round(level, 1),
                peak_dbfs=None if peak is None else round(peak, 1),
                stream_url=f"{base_url}/stream.wav",
            )


class AudioSessionController:
    """Opens and closes the capture session as the lease asks; ``step`` runs on a worker thread.

    ``call(method, body, timeout)`` sends one RPC and returns the parsed reply
    (or raises AudioCallError); ``service_ready()`` says whether the service's
    endpoints are on the graph; ``subscribe(dds_topic)`` makes frames of that
    topic reach ``on_frame``.
    """

    def __init__(self, store: AudioStore, call: Callable[[str, dict, float], dict], service_ready: Callable[[], bool],
                 subscribe: Callable[[str], None], clock: Callable[[], float] = time.monotonic) -> None:
        self._store = store
        self._call = call
        self._ready = service_ready
        self._subscribe = subscribe
        self._clock = clock
        self._ids = itertools.count(1)
        self._lock = threading.Lock()  # client / session, read by on_frame
        self.client_id: Optional[str] = None
        self.session_id: Optional[int] = None
        self._opened_at = 0.0
        self._retry_at = 0.0

    def _request(self, method: str, **fields: Any) -> dict:
        body = {"request_id": f"dashboard_{int(time.time() * 1000)}_{next(self._ids)}", **fields}
        if self.client_id is not None and method != "register_client":
            body["client_id"] = self.client_id
        return self._call(method, body, CALL_TIMEOUT_S.get(method, DEFAULT_TIMEOUT_S))

    def step(self) -> None:
        now = self._clock()
        if not self._store.wanted():
            if self.session_id is not None:
                self.close("No capture session (opened while the Microphone panel is shown)")
            return
        if now < self._retry_at:
            return
        if not self._ready():
            if self.session_id is not None:
                self._forget("The audio service left the network")
            self._store.set_state(AudioStreamState.UNAVAILABLE,
                                  "No Booster audio service on the network (rt/booster/audio/register_client)")
            self._retry_at = now + RETRY_S
            return
        try:
            if self.client_id is None:
                self._store.set_state(AudioStreamState.CONNECTING, "Registering with the audio service")
                self.client_id = self._request("register_client")["client_id"]
            if self.session_id is None:
                self._open(now)
                return
            age = self._store.frame_age_s()
            silent_for = (now - self._opened_at) if age is None else age
            if silent_for > REOPEN_S:
                logger.warning("audio: no frame for %.1f s in session %s; reopening", silent_for, self.session_id)
                self.close("Reopening the capture session (no frames)")
                self._retry_at = now + RETRY_S
        except AudioCallError as exc:
            self._failed(exc, now)

    def _open(self, now: float) -> None:
        self._store.set_state(AudioStreamState.CONNECTING, "Opening a capture session")
        reply = self._request("init_capture_stream", enable_raw_pcm=True, enable_naec_pcm=False,
                              requested_raw_format=dict(REQUESTED_FORMAT))
        fmt = reply["actual_raw_format"]
        session = reply["session_id"]
        topic = reply["data_topic_name"]
        self._subscribe(topic)
        with self._lock:
            self.session_id = session
        self._store.begin_session(session, topic, int(fmt.get("sample_rate_hz") or 16000), int(fmt.get("channels") or 1))
        self._opened_at = now
        try:
            self._request("start_capture_stream", session_id=session)
        except AudioCallError:
            self.close("Start failed")
            raise
        logger.info("audio: capture session %s open (client %s, frames on %s)", session, self.client_id, topic)

    def _failed(self, exc: AudioCallError, now: float) -> None:
        if exc.rc == RC_TIMEOUT:
            state, detail = AudioStreamState.UNAVAILABLE, f"The audio service did not answer {exc.method}"
        else:
            state, detail = AudioStreamState.ERROR, f"The audio service refused {exc.method}: rc={exc.rc} {exc.message}".rstrip()
        logger.warning("audio: %s", detail)
        # The service may have restarted and forgotten us: register and open again next time.
        self._forget(detail, state)
        self.client_id = None
        self._retry_at = now + RETRY_S

    def _forget(self, detail: str, state: AudioStreamState = AudioStreamState.UNAVAILABLE) -> None:
        with self._lock:
            self.session_id = None
        self._store.end_session(state, detail)

    def close(self, detail: str = "Capture session closed") -> None:
        """Stop and destroy the session (best effort: the service may be gone)."""
        session = self.session_id
        if session is None:
            return
        with self._lock:
            self.session_id = None
        for method in ("stop_capture_stream", "destroy_capture_stream"):
            try:
                self._request(method, session_id=session)
            except AudioCallError as exc:
                logger.info("audio: %s while closing session %s", exc, session)
        self._store.end_session(AudioStreamState.IDLE, detail)
        logger.info("audio: capture session %s closed", session)

    def on_frame(self, session_type: int, session_id: int, client_id: str, valid: bool, rate: int, channels: int,
                 samples: Sequence[int], pcm: bytes) -> None:
        """A frame from the subscribed topic; frames of other sessions/clients are ignored (as the SDK does)."""
        with self._lock:
            want_session, want_client = self.session_id, self.client_id
        if want_session is None or want_client is None or not valid:
            return
        if not frame_matches(session_type, session_id, client_id, want_session, want_client):
            return
        self._store.put_frame(samples, pcm, rate, channels)
