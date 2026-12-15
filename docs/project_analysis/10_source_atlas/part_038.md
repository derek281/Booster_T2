# Source atlas · Part 38

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_037.md) · [Next part](part_039.md)

<a id="f-abac149eb6bc3d"></a>

#### 10.291 Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py

- Package and format — · python · dashboard Python service. 385 lines.
- Role Booster T2 camera frames for the Teleop camera panels (display only)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/camera_bridge.py](#f-81fde5024c6690), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/sensors.py](part_040.md#f-2df10425849fde), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/tests/test_cameras.py](part_045.md#f-bc3212385b0926), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d), [Booster_T2/dashboard/backend/tests/test_perception_runtime.py](part_047.md#f-324632eb29fb07), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions CameraSpec L63, CameraFrame L80, _Stream L94, CameraStore L107, classify_topic L244, discover_cameras L309, _jpeg_size L334, compressed_frame L358, raw_frame L374, __init__ L97, __init__ L110, specs L119, add L124, set_setup_error L132, set_publishers L137, arrival L143, put L159, fail L169, frame L174, snapshot L180, _stream_view L204.

**Original source with line numbers**

```python
    1  """Booster T2 camera frames for the Teleop camera panels (display only).
    2  
    3  The cameras are discovered on the ROS 2 graph (``discover_cameras``): every
    4  sensor_msgs Image / CompressedImage topic, grouped into cameras by its path
    5  (``/camera/head/color/...`` and ``/camera/head/aligned_depth_to_color/...``
    6  are the head camera's colour and depth). The robot's own catalog
    7  (CameraClient::GetCameras) advertises the same topics to SDK programs.
    8  ``CameraStore`` keeps the latest frame of each stream; the ROS callbacks
    9  (``ros/camera_bridge.py``) write it and the API reads it. The backend runs no
   10  image processing (tests/test_perception.py): compressed frames (JPEG / PNG)
   11  are relayed unchanged, and raw images (colour, mono, depth) are relayed as
   12  their pixel bytes for the browser to draw. Nothing is generated: without
   13  frames from the robot a stream stays WAITING.
   14  
   15  Data flow::
   16  
   17      ROS 2 topic --(camera_bridge callback)--> CameraStore.arrival()  # fps + rate limit
   18                                            --> compressed_frame() / raw_frame()
   19                                            --> CameraStore.put()      # latest frame kept
   20      HTTP API    --> CameraStore.snapshot()  # list + state of every stream
   21                  --> CameraStore.frame()     # bytes of the latest frame
   22  """
   23  
   24  from __future__ import annotations
   25  
   26  import re
   27  import struct
   28  import threading
   29  import time
   30  from collections import deque
   31  from dataclasses import dataclass
   32  from typing import Any, Optional
   33  
   34  from app.models.cameras import CameraFrameMedia, CameraList, CameraStream, CameraStreamState
   35  
   36  # ---- tuning constants -------------------------------------------------------------------------
   37  
   38  # A stream without a new frame for this long is STALE.
   39  STALE_MS = 2000
   40  # Raw images are kept at most this often (the browser polls them); every message still counts for fps.
   41  MAX_RAW_HZ = 15.0
   42  
   43  # Raw encodings the browser can draw (frontend/src/utils/rawImage.ts).
   44  # Keep this set in sync with the frontend decoder: anything else is reported as an ERROR.
   45  RAW_ENCODINGS = {"rgb8", "bgr8", "rgba8", "bgra8", "mono8", "8uc1", "16uc1", "mono16", "32fc1"}
   46  
   47  
   48  # ---- topic discovery --------------------------------------------------------------------------
   49  
   50  # The two ROS 2 message types treated as camera images.
   51  IMAGE_TYPE = "sensor_msgs/msg/Image"
   52  COMPRESSED_TYPE = "sensor_msgs/msg/CompressedImage"
   53  # Path segments that name the image inside a camera, not the camera itself.
   54  # They are stripped from the end of a topic path to find the camera name,
   55  # e.g. /camera/head/color/image_raw/compressed -> "head".
   56  _IMAGE_SEGMENTS = {"compressed", "image_raw", "image_rect_raw", "image_rect", "image", "color", "rgb", "depth",
   57                     "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"}
   58  # Teleop slot order: head first, then waist, then anything else.
   59  POSITION_ORDER = {"head": 0, "waist": 1, "other": 2}
   60  
   61  
   62  @dataclass(frozen=True)
   63  class CameraSpec:
   64      """One camera stream (one topic) as discovered on the ROS 2 graph.
   65  
   66      A physical camera can have two specs: its colour stream and its depth stream.
   67      """
   68  
   69      key: str  # URL-safe stream id, e.g. "head_color"
   70      label: str  # e.g. "Head camera (color)"
   71      kind: str  # "color" | "depth"
   72      topic: str
   73      camera: str = ""  # camera id from the topic path, e.g. "head"
   74      camera_label: str = ""  # e.g. "Head camera"
   75      position: str = "other"  # "head" | "waist" | "other"
   76      compressed: bool = False  # sensor_msgs/CompressedImage
   77  
   78  
   79  @dataclass(frozen=True)
   80  class CameraFrame:
   81      """One frame as relayed to the browser."""
   82  
   83      seq: int  # increases by one per stored frame, so the browser can skip frames it already drew
   84      media: CameraFrameMedia  # COMPRESSED (JPEG / PNG bytes) or RAW (pixel bytes)
   85      content_type: str  # HTTP Content-Type of ``data``
   86      data: bytes
   87      width: int
   88      height: int
   89      encoding: str  # ROS encoding of a raw image (e.g. "rgb8"), or the compressed format
   90      step: int = 0  # raw images only: bytes per row (may include padding)
   91      big_endian: bool = False  # raw images only: byte order of 16 / 32-bit pixels
   92  
   93  
   94  class _Stream:
   95      """Mutable per-stream state inside ``CameraStore`` (always accessed under its lock)."""
   96  
   97      def __init__(self, spec: CameraSpec) -> None:
   98          self.spec = spec
   99          self.frame: Optional[CameraFrame] = None  # latest frame kept, None until the first one
  100          self.last_frame: Optional[float] = None  # monotonic
  101          self.last_keep = 0.0  # monotonic time of the last frame kept by the MAX_RAW_HZ rate limit
  102          self.arrivals: deque[float] = deque()  # message times over the last second (fps)
  103          self.error: Optional[str] = None  # last conversion error, cleared by the next good frame
  104          self.publishers: Optional[int] = None  # publisher count on the topic, None = not checked yet
  105  
  106  
  107  class CameraStore:
  108      """Latest frame per stream; written by the ROS executor thread, read by the API."""
  109  
  110      def __init__(self, specs: Optional[list[CameraSpec]] = None) -> None:
  111          # One lock guards every stream: the ROS thread writes while the API threads read.
  112          self._lock = threading.Lock()
  113          # Streams without a topic are ignored; more are added later by discovery (``add``).
  114          self._streams = {s.key: _Stream(s) for s in (specs or []) if s.topic}
  115          # Set when the camera bridge itself could not start (e.g. ROS 2 unavailable).
  116          self._setup_error: Optional[str] = None
  117  
  118      @property
  119      def specs(self) -> list[CameraSpec]:
  120          """All known streams, in insertion order."""
  121          with self._lock:
  122              return [s.spec for s in self._streams.values()]
  123  
  124      def add(self, spec: CameraSpec) -> bool:
  125          """Adds a discovered stream; False when its key or topic is already known."""
  126          with self._lock:
  127              if spec.key in self._streams or any(st.spec.topic == spec.topic for st in self._streams.values()):
  128                  return False
  129              self._streams[spec.key] = _Stream(spec)
  130              return True
  131  
  132      def set_setup_error(self, error: str) -> None:
  133          """Marks every stream as ERROR with this reason (the bridge could not be set up)."""
  134          with self._lock:
  135              self._setup_error = error
  136  
  137      def set_publishers(self, key: str, count: int) -> None:
  138          """Records how many publishers the stream's topic has (0 explains a WAITING stream)."""
  139          with self._lock:
  140              if key in self._streams:
  141                  self._streams[key].publishers = count
  142  
  143      def arrival(self, key: str, now: Optional[float] = None) -> bool:
  144          """Counts one message; True when a raw frame should be kept (rate limit)."""
  145          now = time.monotonic() if now is None else now
  146          with self._lock:
  147              st = self._streams[key]
  148              # Sliding one-second window of arrival times: its length is the fps.
  149              st.arrivals.append(now)
  150              while st.arrivals and now - st.arrivals[0] > 1.0:
  151                  st.arrivals.popleft()
  152              # Rate limit: drop the frame if one was kept less than 1 / MAX_RAW_HZ seconds ago,
  153              # so converting / copying images does not outpace the browser's polling.
  154              if now - st.last_keep < 1.0 / MAX_RAW_HZ:
  155                  return False
  156              st.last_keep = now
  157              return True
  158  
  159      def put(self, key: str, frame: dict[str, Any], now: Optional[float] = None) -> None:
  160          """Stores a converted message (``compressed_frame`` / ``raw_frame`` output)."""
  161          now = time.monotonic() if now is None else now
  162          with self._lock:
  163              st = self._streams[key]
  164              seq = st.frame.seq + 1 if st.frame is not None else 1
  165              st.frame = CameraFrame(seq=seq, **frame)
  166              st.last_frame = now
  167              st.error = None  # a good frame clears an earlier conversion error
  168  
  169      def fail(self, key: str, error: str) -> None:
  170          """Records a conversion error; it shows as ERROR only while no frame has been stored."""
  171          with self._lock:
  172              self._streams[key].error = error
  173  
  174      def frame(self, key: str) -> Optional[CameraFrame]:
  175          """The latest frame of a stream; None for an unknown stream or before the first frame."""
  176          with self._lock:
  177              st = self._streams.get(key)
  178              return None if st is None else st.frame
  179  
  180      def snapshot(self, robot_id: str, url_prefix: str, now: Optional[float] = None) -> CameraList:
  181          """The camera list for the API: state, fps and frame URLs of every stream.
  182  
  183          ``url_prefix`` is the API path the stream keys are appended to
  184          (``<url_prefix>/<key>/frame`` and ``<url_prefix>/<key>/stream.mjpg``).
  185          """
  186          now = time.monotonic() if now is None else now
  187          # Build the views under the lock, then sort and summarise outside it.
  188          with self._lock:
  189              setup_error = self._setup_error
  190              cameras = [self._stream_view(st, url_prefix, now, setup_error) for st in self._streams.values()]
  191          if setup_error and not cameras:
  192              # The bridge never started and nothing was configured: cameras are unavailable.
  193              return CameraList(robot_id=robot_id, available=False, detail=setup_error)
  194          if not cameras:
  195              # ROS 2 works but no image topic was discovered (yet).
  196              return CameraList(robot_id=robot_id, available=True,
  197                                detail="No camera image topic (sensor_msgs Image / CompressedImage) found on the ROS 2 graph yet")
  198          # Teleop slot order: by position (head, waist, other), then camera id, colour before depth.
  199          cameras.sort(key=lambda c: (POSITION_ORDER.get(c.position, 2), c.camera, c.kind != "color"))
  200          live = sum(c.state == CameraStreamState.LIVE for c in cameras)
  201          return CameraList(robot_id=robot_id, available=True, detail=f"{live} of {len(cameras)} camera streams live", cameras=cameras)
  202  
  203      @staticmethod
  204      def _stream_view(st: _Stream, url_prefix: str, now: float, setup_error: Optional[str]) -> CameraStream:
  205          """One stream as the API model; the caller holds the store lock."""
  206          spec, frame = st.spec, st.frame
  207          age_ms = None if st.last_frame is None else int((now - st.last_frame) * 1000)
  208          recent = sum(1 for t in st.arrivals if now - t <= 1.0)  # messages in the last second = fps
  209          # Stream state, first match wins:
  210          #   ERROR   - bridge setup failed, or conversion failed before any frame was stored
  211          #   WAITING - no frame yet (with the reason: no publisher, or none received yet)
  212          #   STALE   - the last frame is older than STALE_MS (it is still shown)
  213          #   LIVE    - frames are arriving
  214          if setup_error:
  215              state, detail = CameraStreamState.ERROR, setup_error
  216          elif st.error and frame is None:
  217              state, detail = CameraStreamState.ERROR, st.error
  218          elif frame is None:
  219              state = CameraStreamState.WAITING
  220              if st.publishers == 0:
  221                  detail = f"No publisher on {spec.topic}: the robot is not sending this camera"
  222              else:
  223                  detail = f"Waiting for the first frame on {spec.topic}"
  224          elif age_ms is not None and age_ms > STALE_MS:
  225              state, detail = CameraStreamState.STALE, f"No new frame for {age_ms / 1000:.1f} s: showing the last one"
  226          else:
  227              state, detail = CameraStreamState.LIVE, f"{spec.topic} · {frame.width}x{frame.height} {frame.encoding}"
  228          base = f"{url_prefix}/{spec.key}"
  229          media = frame.media if frame is not None else None
  230          return CameraStream(
  231              key=spec.key, label=spec.label, kind=spec.kind, topic=spec.topic, camera=spec.camera,
  232              camera_label=spec.camera_label, position=spec.position, state=state, detail=detail,
  233              # fps: None before the first frame, 0 when not LIVE, else the messages of the last second.
  234              fps=(float(recent) if state == CameraStreamState.LIVE else 0.0) if frame is not None else None,
  235              age_ms=age_ms, media=media,
  236              width=frame.width if frame else None, height=frame.height if frame else None,
  237              encoding=frame.encoding if frame else None,
  238              frame_url=f"{base}/frame",
  239              # MJPEG streaming only makes sense for compressed frames; raw frames are polled via frame_url.
  240              stream_url=f"{base}/stream.mjpg" if media == CameraFrameMedia.COMPRESSED else None,
  241          )
  242  
  243  
  244  def classify_topic(topic: str, type_name: str) -> Optional[CameraSpec]:
  245      """The camera stream an image topic belongs to, from its path; None for a non-image topic.
  246  
  247      ``/camera/waist/aligned_depth_to_color/image_raw`` -> camera "waist", depth;
  248      ``/camera/head/color/image_raw/compressed`` -> camera "head", colour.
  249      """
  250      if type_name not in (IMAGE_TYPE, COMPRESSED_TYPE):
  251          return None
  252  
  253      # TEMPORARY BOOSTER T2 HEAD CAMERA TOPIC MAPPING
  254      # Assumption for dashboard testing:
  255      #   /camera/color/image_raw = Booster T2 head color camera
  256      #
  257      # Remove or update this block after confirming the real Booster T2
  258      # camera topic names on the physical robot.
  259      if topic == "/camera/color/image_raw" and type_name == IMAGE_TYPE:
  260          return CameraSpec(
  261              key="head_color",
  262              label="Head camera (color)",
  263              kind="color",
  264              topic=topic,
  265              camera="head",
  266              camera_label="Head camera",
  267              position="head",
  268              compressed=False,
  269          )
  270  
  271  
  272      # TEMPORARY BOOSTER T2 WAIST CAMERA TOPIC MAPPING
  273      # Temporary topic for dashboard testing.
  274      # Replace this topic after the real Booster T2 waist camera topic is confirmed.
  275      if topic == "/camera/waist/color/image_raw" and type_name == IMAGE_TYPE:
  276          return CameraSpec(
  277              key="waist_color",
  278              label="Waist camera (color)",
  279              kind="color",
  280              topic=topic,
  281              camera="waist",
  282              camera_label="Waist camera",
  283              position="waist",
  284              compressed=False,
  285          )
  286  
  287      # Generic rule: derive everything from the topic path.
  288      segments = [seg for seg in topic.strip("/").split("/") if seg]
  289      if not segments:
  290          return None
  291      # Any segment mentioning "depth" makes it the depth stream; otherwise it is colour.
  292      kind = "depth" if any("depth" in seg.lower() for seg in segments) else "color"
  293      # Strip trailing image segments (image_raw, compressed, color, ...); what is left ends with the camera name.
  294      path = list(segments)
  295      while len(path) > 1 and path[-1].lower() in _IMAGE_SEGMENTS:
  296          path.pop()
  297      # URL-safe camera id from the last remaining segment.
  298      camera = re.sub(r"[^a-z0-9_]", "_", path[-1].lower()) or "camera"
  299      # Mounting position from keywords anywhere in the camera path.
  300      joined = "/".join(path).lower()
  301      position = "head" if "head" in joined else "waist" if any(w in joined for w in ("waist", "abdom", "belly", "torso")) else "other"
  302      # Human-readable label: "head" -> "Head camera", "front_camera" -> "Front camera".
  303      words = camera.replace("_", " ").strip()
  304      camera_label = words.capitalize() if "camera" in words else f"{words.capitalize()} camera"
  305      return CameraSpec(key=f"{camera}_{kind}", label=f"{camera_label} ({kind})", kind=kind, topic=topic, camera=camera,
  306                        camera_label=camera_label, position=position, compressed=type_name == COMPRESSED_TYPE)
  307  
  308  
  309  def discover_cameras(topics_and_types: list[tuple[str, list[str]]], only: Optional[set[str]] = None) -> list[CameraSpec]:
  310      """One colour and one depth stream per camera from the ROS 2 graph (``get_topic_names_and_types``).
  311  
  312      A compressed topic is preferred over the raw image of the same camera and kind. ``only``
  313      restricts discovery to those topic names (DASHBOARD_CAMERA_TOPICS).
  314      """
  315      best: dict[str, CameraSpec] = {}  # stream key -> chosen spec
  316      # Sorted so the choice is deterministic when several topics map to the same key.
  317      for topic, types in sorted(topics_and_types):
  318          if only is not None and topic not in only:
  319              continue
  320          for type_name in types:
  321              spec = classify_topic(topic, type_name)
  322              if spec is None:
  323                  continue
  324              # Keep the first topic for a key, unless a compressed one replaces a raw one (less bandwidth).
  325              current = best.get(spec.key)
  326              if current is None or (spec.compressed and not current.compressed):
  327                  best[spec.key] = spec
  328      return list(best.values())
  329  
  330  
  331  # ---- message relay (no image processing) ------------------------------------------------------
  332  
  333  
  334  def _jpeg_size(data: bytes) -> tuple[int, int]:
  335      """(width, height) from the JPEG start-of-frame segment."""
  336      # Walk the JPEG marker segments (each: 0xFF, marker byte, 2-byte big-endian length),
  337      # starting after the SOI marker (FF D8) at offset 0.
  338      i = 2
  339      while i + 9 < len(data):
  340          if data[i] != 0xFF:
  341              raise ValueError("malformed JPEG")
  342          marker = data[i + 1]
  343          # SOI, TEM and RST0-7 are stand-alone markers without a length field.
  344          if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
  345              i += 2
  346              continue
  347          (length,) = struct.unpack(">H", data[i + 2:i + 4])
  348          # SOF0-SOF15 hold the image size; C4 (DHT), C8 (JPG) and CC (DAC) share the range but are not SOF.
  349          # SOF layout after the length: precision (1 byte), height (2), width (2).
  350          if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
  351              height, width = struct.unpack(">HH", data[i + 5:i + 9])
  352              return width, height
  353          # Skip this segment (the length includes its own two bytes, not the marker).
  354          i += 2 + length
  355      raise ValueError("JPEG without a frame header")
  356  
  357  
  358  def compressed_frame(msg: Any) -> dict[str, Any]:
  359      """sensor_msgs/CompressedImage (JPEG or PNG), relayed unchanged."""
  360      data = bytes(msg.data)
  361      # The format is detected from the magic bytes; ``msg.format`` is only used as the encoding label.
  362      if data[:2] == b"\xff\xd8":  # JPEG SOI marker
  363          width, height = _jpeg_size(data)
  364          return dict(media=CameraFrameMedia.COMPRESSED, content_type="image/jpeg", data=data, width=width, height=height,
  365                      encoding=msg.format or "jpeg")
  366      # PNG signature followed by the IHDR chunk, which holds width and height (big-endian uint32).
  367      if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
  368          width, height = struct.unpack(">II", data[16:24])
  369          return dict(media=CameraFrameMedia.COMPRESSED, content_type="image/png", data=data, width=width, height=height,
  370                      encoding=msg.format or "png")
  371      raise ValueError(f"unsupported compressed format '{msg.format}' (JPEG or PNG expected)")
  372  
  373  
  374  def raw_frame(msg: Any) -> dict[str, Any]:
  375      """sensor_msgs/Image, relayed as its pixel bytes for the browser to draw."""
  376      encoding = msg.encoding.lower()
  377      if encoding not in RAW_ENCODINGS:
  378          raise ValueError(f"unsupported image encoding {msg.encoding}")
  379      data = bytes(msg.data)
  380      # Reject truncated or empty images before the browser tries to decode them.
  381      if msg.step * msg.height > len(data) or msg.width <= 0 or msg.height <= 0:
  382          raise ValueError(f"image data too short for {msg.width}x{msg.height} step {msg.step}")
  383      # step and endianness travel with the bytes so the browser can decode rows and 16 / 32-bit pixels.
  384      return dict(media=CameraFrameMedia.RAW, content_type="application/octet-stream", data=data, width=msg.width,
  385                  height=msg.height, encoding=encoding, step=msg.step, big_endian=bool(msg.is_bigendian))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 camera frames for the Teleop camera panels (display only). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The cameras are discovered on the ROS 2 graph (``discover_cameras``): every | Statement / continuation | Contributes The cameras are discovered on the ROS 2 graph (``discover_cameras``): every to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | sensor_msgs Image / CompressedImage topic, grouped into cameras by its path | Statement / continuation | Contributes sensor_msgs Image / CompressedImage topic, grouped into cameras by its path to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | (``/camera/head/color/...`` and ``/camera/head/aligned_depth_to_color/...`` | Statement / continuation | Contributes (``/camera/head/color/...`` and ``/camera/head/aligned_depth_to_color/...`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | are the head camera's colour and depth). The robot's own catalog | Statement / continuation | Contributes are the head camera's colour and depth). The robot's own catalog to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | (CameraClient::GetCameras) advertises the same topics to SDK programs. | Statement / continuation | Contributes (CameraClient::GetCameras) advertises the same topics to SDK programs. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ``CameraStore`` keeps the latest frame of each stream; the ROS callbacks | Statement / continuation | Contributes ``CameraStore`` keeps the latest frame of each stream; the ROS callbacks to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | (``ros/camera_bridge.py``) write it and the API reads it. The backend runs no | Statement / continuation | Contributes (``ros/camera_bridge.py``) write it and the API reads it. The backend runs no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | image processing (tests/test_perception.py): compressed frames (JPEG / PNG) | Statement / continuation | Contributes image processing (tests/test_perception.py): compressed frames (JPEG / PNG) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | are relayed unchanged, and raw images (colour, mono, depth) are relayed as | Statement / continuation | Contributes are relayed unchanged, and raw images (colour, mono, depth) are relayed as to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | their pixel bytes for the browser to draw. Nothing is generated: without | Statement / continuation | Contributes their pixel bytes for the browser to draw. Nothing is generated: without to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | frames from the robot a stream stays WAITING. | Statement / continuation | Contributes frames from the robot a stream stays WAITING. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Data flow:: | Statement / continuation | Contributes Data flow:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | ROS 2 topic --(camera_bridge callback)--&gt; CameraStore.arrival()  # fps + rate limit | Statement / continuation | Contributes ROS 2 topic --(camera_bridge callback)--&gt; CameraStore.arrival() # fps + rate limit to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | --&gt; compressed_frame() / raw_frame() | Statement / continuation | Contributes --&gt; compressed_frame() / raw_frame() to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | --&gt; CameraStore.put()      # latest frame kept | Statement / continuation | Contributes --&gt; CameraStore.put() # latest frame kept to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | HTTP API    --&gt; CameraStore.snapshot()  # list + state of every stream | Statement / continuation | Contributes HTTP API --&gt; CameraStore.snapshot() # list + state of every stream to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | --&gt; CameraStore.frame()     # bytes of the latest frame | Statement / continuation | Contributes --&gt; CameraStore.frame() # bytes of the latest frame to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | import struct | Python import | import struct | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from collections import deque | Python import | from collections import deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | from app.models.cameras import CameraFrameMedia, CameraList, CameraStream, CameraStreamState | Python import | from app.models.cameras import CameraFrameMedia, CameraList, CameraStream, CameraStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | # ---- tuning constants ------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | # A stream without a new frame for this long is STALE. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | STALE_MS = 2000 | Assignment / annotation | Updates STALE_MS from 2000. | Evaluated in module / file scope; state changes may affect later calls. | STALE_MS |
| 40 | # Raw images are kept at most this often (the browser polls them); every message still counts for fps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | MAX_RAW_HZ = 15.0 | Assignment / annotation | Updates MAX_RAW_HZ from 15.0. | Evaluated in module / file scope; state changes may affect later calls. | MAX_RAW_HZ |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | # Raw encodings the browser can draw (frontend/src/utils/rawImage.ts). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | # Keep this set in sync with the frontend decoder: anything else is reported as an ERROR. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | RAW_ENCODINGS = {"rgb8", "bgr8", "rgba8", "bgra8", "mono8", "8uc1", "16uc1", "mono16", "32fc1"} | Assignment / annotation | Updates RAW_ENCODINGS from {'rgb8', 'bgr8', 'rgba8', 'bgra8', 'mono8', '8uc1', '16uc1', 'mono16', '32fc1'}. | Evaluated in module / file scope; state changes may affect later calls. | RAW_ENCODINGS |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | # ---- topic discovery -------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | # The two ROS 2 message types treated as camera images. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | IMAGE_TYPE = "sensor_msgs/msg/Image" | Assignment / annotation | Updates IMAGE_TYPE from 'sensor_msgs/msg/Image'. | Evaluated in module / file scope; state changes may affect later calls. | IMAGE_TYPE |
| 52 | COMPRESSED_TYPE = "sensor_msgs/msg/CompressedImage" | Assignment / annotation | Updates COMPRESSED_TYPE from 'sensor_msgs/msg/CompressedImage'. | Evaluated in module / file scope; state changes may affect later calls. | COMPRESSED_TYPE |
| 53 | # Path segments that name the image inside a camera, not the camera itself. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | # They are stripped from the end of a topic path to find the camera name, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | # e.g. /camera/head/color/image_raw/compressed -&gt; "head". | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | _IMAGE_SEGMENTS = {"compressed", "image_raw", "image_rect_raw", "image_rect", "image", "color", "rgb", "depth", | Assignment / annotation | Updates _IMAGE_SEGMENTS from {'compressed', 'image_raw', 'image_rect_raw', 'image_rect', 'image', 'color', 'rgb', 'depth', 'aligned_depth_to_color', 'aligned_depth_to_infra1', 'infra1', 'i…. | Evaluated in module / file scope; state changes may affect later calls. | _IMAGE_SEGMENTS |
| 57 | "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"} | Statement / continuation | Contributes "aligned_depth_to_color", "aligned_depth_to_infra1", "infra1", "infra2"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | # Teleop slot order: head first, then waist, then anything else. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | POSITION_ORDER = {"head": 0, "waist": 1, "other": 2} | Assignment / annotation | Updates POSITION_ORDER from {'head': 0, 'waist': 1, 'other': 2}. | Evaluated in module / file scope; state changes may affect later calls. | POSITION_ORDER |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 63 | class CameraSpec: | Class definition | Binds CameraSpec with bases object. | Class body is evaluated when the definition is reached. | CameraSpec |
| 64 | """One camera stream (one topic) as discovered on the ROS 2 graph. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | A physical camera can have two specs: its colour stream and its depth stream. | Statement / continuation | Contributes A physical camera can have two specs: its colour stream and its depth stream. to the surrounding expression, declaration or configuration. | Interpreted in CameraSpec; effects depend on adjacent lines. | Enclosing construct |
| 67 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in CameraSpec; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | key: str  # URL-safe stream id, e.g. "head_color" | Assignment / annotation | Updates key from (annotation only). | Evaluated in CameraSpec; state changes may affect later calls. | key |
| 70 | label: str  # e.g. "Head camera (color)" | Assignment / annotation | Updates label from (annotation only). | Evaluated in CameraSpec; state changes may affect later calls. | label |
| 71 | kind: str  # "color" \| "depth" | Assignment / annotation | Updates kind from (annotation only). | Evaluated in CameraSpec; state changes may affect later calls. | kind |
| 72 | topic: str | Assignment / annotation | Updates topic from (annotation only). | Evaluated in CameraSpec; state changes may affect later calls. | topic |
| 73 | camera: str = ""  # camera id from the topic path, e.g. "head" | Assignment / annotation | Updates camera from ''. | Evaluated in CameraSpec; state changes may affect later calls. | camera |
| 74 | camera_label: str = ""  # e.g. "Head camera" | Assignment / annotation | Updates camera_label from ''. | Evaluated in CameraSpec; state changes may affect later calls. | camera_label |
| 75 | position: str = "other"  # "head" \| "waist" \| "other" | Assignment / annotation | Updates position from 'other'. | Evaluated in CameraSpec; state changes may affect later calls. | position |
| 76 | compressed: bool = False  # sensor_msgs/CompressedImage | Assignment / annotation | Updates compressed from False. | Evaluated in CameraSpec; state changes may affect later calls. | compressed |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 80 | class CameraFrame: | Class definition | Binds CameraFrame with bases object. | Class body is evaluated when the definition is reached. | CameraFrame |
| 81 | """One frame as relayed to the browser.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | seq: int  # increases by one per stored frame, so the browser can skip frames it already drew | Assignment / annotation | Updates seq from (annotation only). | Evaluated in CameraFrame; state changes may affect later calls. | seq |
| 84 | media: CameraFrameMedia  # COMPRESSED (JPEG / PNG bytes) or RAW (pixel bytes) | Assignment / annotation | Updates media from (annotation only). | Evaluated in CameraFrame; state changes may affect later calls. | media |
| 85 | content_type: str  # HTTP Content-Type of ``data`` | Assignment / annotation | Updates content_type from (annotation only). | Evaluated in CameraFrame; state changes may affect later calls. | content_type |
| 86 | data: bytes | Assignment / annotation | Updates data from (annotation only). | Evaluated in CameraFrame; state changes may affect later calls. | data |
| 87 | width: int | Assignment / annotation | Updates width from (annotation only). | Evaluated in CameraFrame; state changes may affect later calls. | width |
| 88 | height: int | Assignment / annotation | Updates height from (annotation only). | Evaluated in CameraFrame; state changes may affect later calls. | height |
| 89 | encoding: str  # ROS encoding of a raw image (e.g. "rgb8"), or the compressed format | Assignment / annotation | Updates encoding from (annotation only). | Evaluated in CameraFrame; state changes may affect later calls. | encoding |
| 90 | step: int = 0  # raw images only: bytes per row (may include padding) | Assignment / annotation | Updates step from 0. | Evaluated in CameraFrame; state changes may affect later calls. | step |
| 91 | big_endian: bool = False  # raw images only: byte order of 16 / 32-bit pixels | Assignment / annotation | Updates big_endian from False. | Evaluated in CameraFrame; state changes may affect later calls. | big_endian |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | class _Stream: | Class definition | Binds _Stream with bases object. | Class body is evaluated when the definition is reached. | _Stream |
| 95 | """Mutable per-stream state inside ``CameraStore`` (always accessed under its lock).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def __init__(self, spec: CameraSpec) -&gt; None: | Function definition | Binds __init__ with arguments self, spec: CameraSpec . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 98 | self.spec = spec | Assignment / annotation | Updates self.spec from spec. | Evaluated in _Stream.__init__; state changes may affect later calls. | self.spec |
| 99 | self.frame: Optional[CameraFrame] = None  # latest frame kept, None until the first one | Assignment / annotation | Updates self.frame from None. | Evaluated in _Stream.__init__; state changes may affect later calls. | self.frame |
| 100 | self.last_frame: Optional[float] = None  # monotonic | Assignment / annotation | Updates self.last_frame from None. | Evaluated in _Stream.__init__; state changes may affect later calls. | self.last_frame |
| 101 | self.last_keep = 0.0  # monotonic time of the last frame kept by the MAX_RAW_HZ rate limit | Assignment / annotation | Updates self.last_keep from 0.0. | Evaluated in _Stream.__init__; state changes may affect later calls. | self.last_keep |
| 102 | self.arrivals: deque[float] = deque()  # message times over the last second (fps) | Assignment / annotation | Updates self.arrivals from deque(). | Evaluated in _Stream.__init__; state changes may affect later calls. | self.arrivals |
| 103 | self.error: Optional[str] = None  # last conversion error, cleared by the next good frame | Assignment / annotation | Updates self.error from None. | Evaluated in _Stream.__init__; state changes may affect later calls. | self.error |
| 104 | self.publishers: Optional[int] = None  # publisher count on the topic, None = not checked yet | Assignment / annotation | Updates self.publishers from None. | Evaluated in _Stream.__init__; state changes may affect later calls. | self.publishers |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | class CameraStore: | Class definition | Binds CameraStore with bases object. | Class body is evaluated when the definition is reached. | CameraStore |
| 108 | """Latest frame per stream; written by the ROS executor thread, read by the API.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def __init__(self, specs: Optional[list[CameraSpec]] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, specs: Optional[list[CameraSpec]]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 111 | # One lock guards every stream: the ROS thread writes while the API threads read. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in CameraStore.__init__; state changes may affect later calls. | self._lock |
| 113 | # Streams without a topic are ignored; more are added later by discovery (``add``). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | self._streams = {s.key: _Stream(s) for s in (specs or []) if s.topic} | Assignment / annotation | Updates self._streams from {s.key: _Stream(s) for s in specs or [] if s.topic}. | Evaluated in CameraStore.__init__; state changes may affect later calls. | self._streams |
| 115 | # Set when the camera bridge itself could not start (e.g. ROS 2 unavailable). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | self._setup_error: Optional[str] = None | Assignment / annotation | Updates self._setup_error from None. | Evaluated in CameraStore.__init__; state changes may affect later calls. | self._setup_error |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in CameraStore; effects depend on adjacent lines. | Enclosing construct |
| 119 | def specs(self) -&gt; list[CameraSpec]: | Function definition | Binds specs with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | specs |
| 120 | """All known streams, in insertion order.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 121 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 122 | return [s.spec for s in self._streams.values()] | Return | Exits with [s.spec for s in self._streams.values()]. | Control and any result return to the caller. | Caller |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def add(self, spec: CameraSpec) -&gt; bool: | Function definition | Binds add with arguments self, spec: CameraSpec . | Defines the callable during module or class initialization; body runs on invocation. | add |
| 125 | """Adds a discovered stream; False when its key or topic is already known.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 126 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 127 | if spec.key in self._streams or any(st.spec.topic == spec.topic for st in self._streams.values()): | Conditional | Checks spec.key in self._streams or any((st.spec.topic == spec.topic for st in self._streams.values())). | Only the matching branch executes in CameraStore.add. | Branch body |
| 128 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 129 | self._streams[spec.key] = _Stream(spec) | Assignment / annotation | Updates self._streams[spec.key] from _Stream(spec). | Evaluated in CameraStore.add; state changes may affect later calls. | self._streams[spec.key] |
| 130 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | def set_setup_error(self, error: str) -&gt; None: | Function definition | Binds set_setup_error with arguments self, error: str . | Defines the callable during module or class initialization; body runs on invocation. | set_setup_error |
| 133 | """Marks every stream as ERROR with this reason (the bridge could not be set up).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 134 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 135 | self._setup_error = error | Assignment / annotation | Updates self._setup_error from error. | Evaluated in CameraStore.set_setup_error; state changes may affect later calls. | self._setup_error |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def set_publishers(self, key: str, count: int) -&gt; None: | Function definition | Binds set_publishers with arguments self, key: str, count: int . | Defines the callable during module or class initialization; body runs on invocation. | set_publishers |
| 138 | """Records how many publishers the stream's topic has (0 explains a WAITING stream).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 139 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 140 | if key in self._streams: | Conditional | Checks key in self._streams. | Only the matching branch executes in CameraStore.set_publishers. | Branch body |
| 141 | self._streams[key].publishers = count | Assignment / annotation | Updates self._streams[key].publishers from count. | Evaluated in CameraStore.set_publishers; state changes may affect later calls. | self._streams[key].publishers |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def arrival(self, key: str, now: Optional[float] = None) -&gt; bool: | Function definition | Binds arrival with arguments self, key: str, now: Optional[float]=None . | Defines the callable during module or class initialization; body runs on invocation. | arrival |
| 144 | """Counts one message; True when a raw frame should be kept (rate limit).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 145 | now = time.monotonic() if now is None else now | Assignment / annotation | Updates now from time.monotonic() if now is None else now. | Evaluated in CameraStore.arrival; state changes may affect later calls. | now |
| 146 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 147 | st = self._streams[key] | Assignment / annotation | Updates st from self._streams[key]. | Evaluated in CameraStore.arrival; state changes may affect later calls. | st |
| 148 | # Sliding one-second window of arrival times: its length is the fps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | st.arrivals.append(now) | Function or method call | Applies st.arrivals.append to now. | Runs when CameraStore.arrival reaches the expression. | st.arrivals.append |
| 150 | while st.arrivals and now - st.arrivals[0] &gt; 1.0: | Conditional loop | Repeats while st.arrivals and now - st.arrivals[0] &gt; 1.0 is true. | Runs until the guard changes or control exits. | Loop body |
| 151 | st.arrivals.popleft() | Function or method call | Applies st.arrivals.popleft to the configured arguments. | Runs when CameraStore.arrival reaches the expression. | st.arrivals.popleft |
| 152 | # Rate limit: drop the frame if one was kept less than 1 / MAX_RAW_HZ seconds ago, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 | # so converting / copying images does not outpace the browser's polling. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | if now - st.last_keep &lt; 1.0 / MAX_RAW_HZ: | Conditional | Checks now - st.last_keep &lt; 1.0 / MAX_RAW_HZ. | Only the matching branch executes in CameraStore.arrival. | Branch body |
| 155 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 156 | st.last_keep = now | Assignment / annotation | Updates st.last_keep from now. | Evaluated in CameraStore.arrival; state changes may affect later calls. | st.last_keep |
| 157 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | def put(self, key: str, frame: dict[str, Any], now: Optional[float] = None) -&gt; None: | Function definition | Binds put with arguments self, key: str, frame: dict[str, Any], now: Optional[float]=None . | Defines the callable during module or class initialization; body runs on invocation. | put |
| 160 | """Stores a converted message (``compressed_frame`` / ``raw_frame`` output).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 161 | now = time.monotonic() if now is None else now | Assignment / annotation | Updates now from time.monotonic() if now is None else now. | Evaluated in CameraStore.put; state changes may affect later calls. | now |
| 162 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 163 | st = self._streams[key] | Assignment / annotation | Updates st from self._streams[key]. | Evaluated in CameraStore.put; state changes may affect later calls. | st |
| 164 | seq = st.frame.seq + 1 if st.frame is not None else 1 | Assignment / annotation | Updates seq from st.frame.seq + 1 if st.frame is not None else 1. | Evaluated in CameraStore.put; state changes may affect later calls. | seq |
| 165 | st.frame = CameraFrame(seq=seq, **frame) | Assignment / annotation | Updates st.frame from CameraFrame(seq=seq, **frame). | Evaluated in CameraStore.put; state changes may affect later calls. | st.frame |
| 166 | st.last_frame = now | Assignment / annotation | Updates st.last_frame from now. | Evaluated in CameraStore.put; state changes may affect later calls. | st.last_frame |
| 167 | st.error = None  # a good frame clears an earlier conversion error | Assignment / annotation | Updates st.error from None. | Evaluated in CameraStore.put; state changes may affect later calls. | st.error |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | def fail(self, key: str, error: str) -&gt; None: | Function definition | Binds fail with arguments self, key: str, error: str . | Defines the callable during module or class initialization; body runs on invocation. | fail |
| 170 | """Records a conversion error; it shows as ERROR only while no frame has been stored.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 171 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 172 | self._streams[key].error = error | Assignment / annotation | Updates self._streams[key].error from error. | Evaluated in CameraStore.fail; state changes may affect later calls. | self._streams[key].error |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | def frame(self, key: str) -&gt; Optional[CameraFrame]: | Function definition | Binds frame with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | frame |
| 175 | """The latest frame of a stream; None for an unknown stream or before the first frame.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 176 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 177 | st = self._streams.get(key) | Assignment / annotation | Updates st from self._streams.get(key). | Evaluated in CameraStore.frame; state changes may affect later calls. | st |
| 178 | return None if st is None else st.frame | Return | Exits with None if st is None else st.frame. | Control and any result return to the caller. | Caller |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def snapshot(self, robot_id: str, url_prefix: str, now: Optional[float] = None) -&gt; CameraList: | Function definition | Binds snapshot with arguments self, robot_id: str, url_prefix: str, now: Optional[float]=None . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 181 | """The camera list for the API: state, fps and frame URLs of every stream. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | ``url_prefix`` is the API path the stream keys are appended to | Statement / continuation | Contributes ``url_prefix`` is the API path the stream keys are appended to to the surrounding expression, declaration or configuration. | Interpreted in CameraStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 184 | (``&lt;url_prefix&gt;/&lt;key&gt;/frame`` and ``&lt;url_prefix&gt;/&lt;key&gt;/stream.mjpg``). | Statement / continuation | Contributes (``&lt;url_prefix&gt;/&lt;key&gt;/frame`` and ``&lt;url_prefix&gt;/&lt;key&gt;/stream.mjpg``). to the surrounding expression, declaration or configuration. | Interpreted in CameraStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 185 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in CameraStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 186 | now = time.monotonic() if now is None else now | Assignment / annotation | Updates now from time.monotonic() if now is None else now. | Evaluated in CameraStore.snapshot; state changes may affect later calls. | now |
| 187 | # Build the views under the lock, then sort and summarise outside it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 188 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 189 | setup_error = self._setup_error | Assignment / annotation | Updates setup_error from self._setup_error. | Evaluated in CameraStore.snapshot; state changes may affect later calls. | setup_error |
| 190 | cameras = [self._stream_view(st, url_prefix, now, setup_error) for st in self._streams.values()] | Assignment / annotation | Updates cameras from [self._stream_view(st, url_prefix, now, setup_error) for st in self._streams.values()]. | Evaluated in CameraStore.snapshot; state changes may affect later calls. | cameras |
| 191 | if setup_error and not cameras: | Conditional | Checks setup_error and (not cameras). | Only the matching branch executes in CameraStore.snapshot. | Branch body |
| 192 | # The bridge never started and nothing was configured: cameras are unavailable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 | return CameraList(robot_id=robot_id, available=False, detail=setup_error) | Return | Exits with CameraList(robot_id=robot_id, available=False, detail=setup_error). | Control and any result return to the caller. | Caller |
| 194 | if not cameras: | Conditional | Checks not cameras. | Only the matching branch executes in CameraStore.snapshot. | Branch body |
| 195 | # ROS 2 works but no image topic was discovered (yet). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 196 | return CameraList(robot_id=robot_id, available=True, | Return | Exits with CameraList(robot_id=robot_id, available=True, detail='No camera image topic (sensor_msgs Image / CompressedImage) found on the ROS 2 graph yet'). | Control and any result return to the caller. | Caller |
| 197 | detail="No camera image topic (sensor_msgs Image / CompressedImage) found on the ROS 2 graph yet") | Statement / continuation | Contributes detail="No camera image topic (sensor_msgs Image / CompressedImage) found on the ROS 2 graph yet") to the surrounding expression, declaration or configuration. | Interpreted in CameraStore.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 198 | # Teleop slot order: by position (head, waist, other), then camera id, colour before depth. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | cameras.sort(key=lambda c: (POSITION_ORDER.get(c.position, 2), c.camera, c.kind != "color")) | Function or method call | Applies cameras.sort to the configured arguments. | Runs when CameraStore.snapshot reaches the expression. | cameras.sort |
| 200 | live = sum(c.state == CameraStreamState.LIVE for c in cameras) | Assignment / annotation | Updates live from sum((c.state == CameraStreamState.LIVE for c in cameras)). | Evaluated in CameraStore.snapshot; state changes may affect later calls. | live |
| 201 | return CameraList(robot_id=robot_id, available=True, detail=f"{live} of {len(cameras)} camera streams live", cameras=cameras) | Return | Exits with CameraList(robot_id=robot_id, available=True, detail=f'{live} of {len(cameras)} camera streams live', cameras=cameras). | Control and any result return to the caller. | Caller |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in CameraStore; effects depend on adjacent lines. | Enclosing construct |
| 204 | def _stream_view(st: _Stream, url_prefix: str, now: float, setup_error: Optional[str]) -&gt; CameraStream: | Function definition | Binds _stream_view with arguments st: _Stream, url_prefix: str, now: float, setup_error: Optional[str] . | Defines the callable during module or class initialization; body runs on invocation. | _stream_view |
| 205 | """One stream as the API model; the caller holds the store lock.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 206 | spec, frame = st.spec, st.frame | Assignment / annotation | Updates (spec, frame) from (st.spec, st.frame). | Evaluated in CameraStore._stream_view; state changes may affect later calls. | (spec, frame) |
| 207 | age_ms = None if st.last_frame is None else int((now - st.last_frame) * 1000) | Assignment / annotation | Updates age_ms from None if st.last_frame is None else int((now - st.last_frame) * 1000). | Evaluated in CameraStore._stream_view; state changes may affect later calls. | age_ms |
| 208 | recent = sum(1 for t in st.arrivals if now - t &lt;= 1.0)  # messages in the last second = fps | Assignment / annotation | Updates recent from sum((1 for t in st.arrivals if now - t &lt;= 1.0)). | Evaluated in CameraStore._stream_view; state changes may affect later calls. | recent |
| 209 | # Stream state, first match wins: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 210 | #   ERROR   - bridge setup failed, or conversion failed before any frame was stored | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | #   WAITING - no frame yet (with the reason: no publisher, or none received yet) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 212 | #   STALE   - the last frame is older than STALE_MS (it is still shown) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 213 | #   LIVE    - frames are arriving | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 214 | if setup_error: | Conditional | Checks setup_error. | Only the matching branch executes in CameraStore._stream_view. | Branch body |
| 215 | state, detail = CameraStreamState.ERROR, setup_error | Assignment / annotation | Updates (state, detail) from (CameraStreamState.ERROR, setup_error). | Evaluated in CameraStore._stream_view; state changes may affect later calls. | (state, detail) |
| 216 | elif st.error and frame is None: | Conditional | Checks st.error and frame is None. | Only the matching branch executes in CameraStore._stream_view. | Branch body |
| 217 | state, detail = CameraStreamState.ERROR, st.error | Assignment / annotation | Updates (state, detail) from (CameraStreamState.ERROR, st.error). | Evaluated in CameraStore._stream_view; state changes may affect later calls. | (state, detail) |
| 218 | elif frame is None: | Conditional | Checks frame is None. | Only the matching branch executes in CameraStore._stream_view. | Branch body |
| 219 | state = CameraStreamState.WAITING | Assignment / annotation | Updates state from CameraStreamState.WAITING. | Evaluated in CameraStore._stream_view; state changes may affect later calls. | state |
| 220 | if st.publishers == 0: | Conditional | Checks st.publishers == 0. | Only the matching branch executes in CameraStore._stream_view. | Branch body |
| 221 | detail = f"No publisher on {spec.topic}: the robot is not sending this camera" | Assignment / annotation | Updates detail from f'No publisher on {spec.topic}: the robot is not sending this camera'. | Evaluated in CameraStore._stream_view; state changes may affect later calls. | detail |
| 222 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 223 | detail = f"Waiting for the first frame on {spec.topic}" | Assignment / annotation | Updates detail from f'Waiting for the first frame on {spec.topic}'. | Evaluated in CameraStore._stream_view; state changes may affect later calls. | detail |
| 224 | elif age_ms is not None and age_ms &gt; STALE_MS: | Conditional | Checks age_ms is not None and age_ms &gt; STALE_MS. | Only the matching branch executes in CameraStore._stream_view. | Branch body |
| 225 | state, detail = CameraStreamState.STALE, f"No new frame for {age_ms / 1000:.1f} s: showing the last one" | Assignment / annotation | Updates (state, detail) from (CameraStreamState.STALE, f'No new frame for {age_ms / 1000:.1f} s: showing the last one'). | Evaluated in CameraStore._stream_view; state changes may affect later calls. | (state, detail) |
| 226 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 227 | state, detail = CameraStreamState.LIVE, f"{spec.topic} · {frame.width}x{frame.height} {frame.encoding}" | Assignment / annotation | Updates (state, detail) from (CameraStreamState.LIVE, f'{spec.topic} · {frame.width}x{frame.height} {frame.encoding}'). | Evaluated in CameraStore._stream_view; state changes may affect later calls. | (state, detail) |
| 228 | base = f"{url_prefix}/{spec.key}" | Assignment / annotation | Updates base from f'{url_prefix}/{spec.key}'. | Evaluated in CameraStore._stream_view; state changes may affect later calls. | base |
| 229 | media = frame.media if frame is not None else None | Assignment / annotation | Updates media from frame.media if frame is not None else None. | Evaluated in CameraStore._stream_view; state changes may affect later calls. | media |
| 230 | return CameraStream( | Return | Exits with CameraStream(key=spec.key, label=spec.label, kind=spec.kind, topic=spec.topic, camera=spec.camera, camera_label=spec.camera_label, position=spec…. | Control and any result return to the caller. | Caller |
| 231 | key=spec.key, label=spec.label, kind=spec.kind, topic=spec.topic, camera=spec.camera, | Statement / continuation | Contributes key=spec.key, label=spec.label, kind=spec.kind, topic=spec.topic, camera=spec.camera, to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 232 | camera_label=spec.camera_label, position=spec.position, state=state, detail=detail, | Statement / continuation | Contributes camera_label=spec.camera_label, position=spec.position, state=state, detail=detail, to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 233 | # fps: None before the first frame, 0 when not LIVE, else the messages of the last second. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 234 | fps=(float(recent) if state == CameraStreamState.LIVE else 0.0) if frame is not None else None, | Function or method call | Applies float to recent. | Runs when CameraStore._stream_view reaches the expression. | float |
| 235 | age_ms=age_ms, media=media, | Statement / continuation | Contributes age_ms=age_ms, media=media, to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 236 | width=frame.width if frame else None, height=frame.height if frame else None, | Statement / continuation | Contributes width=frame.width if frame else None, height=frame.height if frame else None, to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 237 | encoding=frame.encoding if frame else None, | Statement / continuation | Contributes encoding=frame.encoding if frame else None, to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 238 | frame_url=f"{base}/frame", | Statement / continuation | Contributes frame_url=f"{base}/frame", to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 239 | # MJPEG streaming only makes sense for compressed frames; raw frames are polled via frame_url. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 240 | stream_url=f"{base}/stream.mjpg" if media == CameraFrameMedia.COMPRESSED else None, | Statement / continuation | Contributes stream_url=f"{base}/stream.mjpg" if media == CameraFrameMedia.COMPRESSED else None, to the surrounding expression, declaration or configuration. | Interpreted in CameraStore._stream_view; effects depend on adjacent lines. | Enclosing construct |
| 241 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | def classify_topic(topic: str, type_name: str) -&gt; Optional[CameraSpec]: | Function definition | Binds classify_topic with arguments topic: str, type_name: str . | Defines the callable during module or class initialization; body runs on invocation. | classify_topic |
| 245 | """The camera stream an image topic belongs to, from its path; None for a non-image topic. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | ``/camera/waist/aligned_depth_to_color/image_raw`` -&gt; camera "waist", depth; | Statement / continuation | Contributes ``/camera/waist/aligned_depth_to_color/image_raw`` -&gt; camera "waist", depth; to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 248 | ``/camera/head/color/image_raw/compressed`` -&gt; camera "head", colour. | Statement / continuation | Contributes ``/camera/head/color/image_raw/compressed`` -&gt; camera "head", colour. to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 249 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 250 | if type_name not in (IMAGE_TYPE, COMPRESSED_TYPE): | Conditional | Checks type_name not in (IMAGE_TYPE, COMPRESSED_TYPE). | Only the matching branch executes in classify_topic. | Branch body |
| 251 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | # TEMPORARY BOOSTER T2 HEAD CAMERA TOPIC MAPPING | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | # Assumption for dashboard testing: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 255 | #   /camera/color/image_raw = Booster T2 head color camera | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 256 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 257 | # Remove or update this block after confirming the real Booster T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 258 | # camera topic names on the physical robot. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 259 | if topic == "/camera/color/image_raw" and type_name == IMAGE_TYPE: | Conditional | Checks topic == '/camera/color/image_raw' and type_name == IMAGE_TYPE. | Only the matching branch executes in classify_topic. | Branch body |
| 260 | return CameraSpec( | Return | Exits with CameraSpec(key='head_color', label='Head camera (color)', kind='color', topic=topic, camera='head', camera_label='Head camera', position='head',…. | Control and any result return to the caller. | Caller |
| 261 | key="head_color", | Statement / continuation | Contributes key="head_color", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 262 | label="Head camera (color)", | Statement / continuation | Contributes label="Head camera (color)", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 263 | kind="color", | Statement / continuation | Contributes kind="color", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 264 | topic=topic, | Statement / continuation | Contributes topic=topic, to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 265 | camera="head", | Statement / continuation | Contributes camera="head", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 266 | camera_label="Head camera", | Statement / continuation | Contributes camera_label="Head camera", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 267 | position="head", | Statement / continuation | Contributes position="head", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 268 | compressed=False, | Statement / continuation | Contributes compressed=False, to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 269 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | # TEMPORARY BOOSTER T2 WAIST CAMERA TOPIC MAPPING | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 273 | # Temporary topic for dashboard testing. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 274 | # Replace this topic after the real Booster T2 waist camera topic is confirmed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | if topic == "/camera/waist/color/image_raw" and type_name == IMAGE_TYPE: | Conditional | Checks topic == '/camera/waist/color/image_raw' and type_name == IMAGE_TYPE. | Only the matching branch executes in classify_topic. | Branch body |
| 276 | return CameraSpec( | Return | Exits with CameraSpec(key='waist_color', label='Waist camera (color)', kind='color', topic=topic, camera='waist', camera_label='Waist camera', position='wa…. | Control and any result return to the caller. | Caller |
| 277 | key="waist_color", | Statement / continuation | Contributes key="waist_color", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 278 | label="Waist camera (color)", | Statement / continuation | Contributes label="Waist camera (color)", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 279 | kind="color", | Statement / continuation | Contributes kind="color", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 280 | topic=topic, | Statement / continuation | Contributes topic=topic, to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 281 | camera="waist", | Statement / continuation | Contributes camera="waist", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 282 | camera_label="Waist camera", | Statement / continuation | Contributes camera_label="Waist camera", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 283 | position="waist", | Statement / continuation | Contributes position="waist", to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 284 | compressed=False, | Statement / continuation | Contributes compressed=False, to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 285 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | # Generic rule: derive everything from the topic path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 288 | segments = [seg for seg in topic.strip("/").split("/") if seg] | Assignment / annotation | Updates segments from [seg for seg in topic.strip('/').split('/') if seg]. | Evaluated in classify_topic; state changes may affect later calls. | segments |
| 289 | if not segments: | Conditional | Checks not segments. | Only the matching branch executes in classify_topic. | Branch body |
| 290 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 291 | # Any segment mentioning "depth" makes it the depth stream; otherwise it is colour. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 292 | kind = "depth" if any("depth" in seg.lower() for seg in segments) else "color" | Assignment / annotation | Updates kind from 'depth' if any(('depth' in seg.lower() for seg in segments)) else 'color'. | Evaluated in classify_topic; state changes may affect later calls. | kind |
| 293 | # Strip trailing image segments (image_raw, compressed, color, ...); what is left ends with the camera name. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 294 | path = list(segments) | Assignment / annotation | Updates path from list(segments). | Evaluated in classify_topic; state changes may affect later calls. | path |
| 295 | while len(path) &gt; 1 and path[-1].lower() in _IMAGE_SEGMENTS: | Conditional loop | Repeats while len(path) &gt; 1 and path[-1].lower() in _IMAGE_SEGMENTS is true. | Runs until the guard changes or control exits. | Loop body |
| 296 | path.pop() | Function or method call | Applies path.pop to the configured arguments. | Runs when classify_topic reaches the expression. | path.pop |
| 297 | # URL-safe camera id from the last remaining segment. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 298 | camera = re.sub(r"[^a-z0-9_]", "_", path[-1].lower()) or "camera" | Assignment / annotation | Updates camera from re.sub('[^a-z0-9_]', '_', path[-1].lower()) or 'camera'. | Evaluated in classify_topic; state changes may affect later calls. | camera |
| 299 | # Mounting position from keywords anywhere in the camera path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 300 | joined = "/".join(path).lower() | Assignment / annotation | Updates joined from '/'.join(path).lower(). | Evaluated in classify_topic; state changes may affect later calls. | joined |
| 301 | position = "head" if "head" in joined else "waist" if any(w in joined for w in ("waist", "abdom", "belly", "torso")) else "other" | Assignment / annotation | Updates position from 'head' if 'head' in joined else 'waist' if any((w in joined for w in ('waist', 'abdom', 'belly', 'torso'))) else 'other'. | Evaluated in classify_topic; state changes may affect later calls. | position |
| 302 | # Human-readable label: "head" -&gt; "Head camera", "front_camera" -&gt; "Front camera". | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 303 | words = camera.replace("_", " ").strip() | Assignment / annotation | Updates words from camera.replace('_', ' ').strip(). | Evaluated in classify_topic; state changes may affect later calls. | words |
| 304 | camera_label = words.capitalize() if "camera" in words else f"{words.capitalize()} camera" | Assignment / annotation | Updates camera_label from words.capitalize() if 'camera' in words else f'{words.capitalize()} camera'. | Evaluated in classify_topic; state changes may affect later calls. | camera_label |
| 305 | return CameraSpec(key=f"{camera}_{kind}", label=f"{camera_label} ({kind})", kind=kind, topic=topic, camera=camera, | Return | Exits with CameraSpec(key=f'{camera}_{kind}', label=f'{camera_label} ({kind})', kind=kind, topic=topic, camera=camera, camera_label=camera_label, position=…. | Control and any result return to the caller. | Caller |
| 306 | camera_label=camera_label, position=position, compressed=type_name == COMPRESSED_TYPE) | Statement / continuation | Contributes camera_label=camera_label, position=position, compressed=type_name == COMPRESSED_TYPE) to the surrounding expression, declaration or configuration. | Interpreted in classify_topic; effects depend on adjacent lines. | Enclosing construct |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | def discover_cameras(topics_and_types: list[tuple[str, list[str]]], only: Optional[set[str]] = None) -&gt; list[CameraSpec]: | Function definition | Binds discover_cameras with arguments topics_and_types: list[tuple[str, list[str]]], only: Optional[set[str]]=None . | Defines the callable during module or class initialization; body runs on invocation. | discover_cameras |
| 310 | """One colour and one depth stream per camera from the ROS 2 graph (``get_topic_names_and_types``). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | A compressed topic is preferred over the raw image of the same camera and kind. ``only`` | Statement / continuation | Contributes A compressed topic is preferred over the raw image of the same camera and kind. ``only`` to the surrounding expression, declaration or configuration. | Interpreted in discover_cameras; effects depend on adjacent lines. | Enclosing construct |
| 313 | restricts discovery to those topic names (DASHBOARD_CAMERA_TOPICS). | Statement / continuation | Contributes restricts discovery to those topic names (DASHBOARD_CAMERA_TOPICS). to the surrounding expression, declaration or configuration. | Interpreted in discover_cameras; effects depend on adjacent lines. | Enclosing construct |
| 314 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in discover_cameras; effects depend on adjacent lines. | Enclosing construct |
| 315 | best: dict[str, CameraSpec] = {}  # stream key -&gt; chosen spec | Assignment / annotation | Updates best from {}. | Evaluated in discover_cameras; state changes may affect later calls. | best |
| 316 | # Sorted so the choice is deterministic when several topics map to the same key. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 317 | for topic, types in sorted(topics_and_types): | Iteration | Binds (topic, types) for members of sorted(topics_and_types). | Repeats the enclosed operations in discover_cameras. | Loop body |
| 318 | if only is not None and topic not in only: | Conditional | Checks only is not None and topic not in only. | Only the matching branch executes in discover_cameras. | Branch body |
| 319 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in discover_cameras; effects depend on adjacent lines. | Enclosing construct |
| 320 | for type_name in types: | Iteration | Binds type_name for members of types. | Repeats the enclosed operations in discover_cameras. | Loop body |
| 321 | spec = classify_topic(topic, type_name) | Assignment / annotation | Updates spec from classify_topic(topic, type_name). | Evaluated in discover_cameras; state changes may affect later calls. | spec |
| 322 | if spec is None: | Conditional | Checks spec is None. | Only the matching branch executes in discover_cameras. | Branch body |
| 323 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in discover_cameras; effects depend on adjacent lines. | Enclosing construct |
| 324 | # Keep the first topic for a key, unless a compressed one replaces a raw one (less bandwidth). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 325 | current = best.get(spec.key) | Assignment / annotation | Updates current from best.get(spec.key). | Evaluated in discover_cameras; state changes may affect later calls. | current |
| 326 | if current is None or (spec.compressed and not current.compressed): | Conditional | Checks current is None or (spec.compressed and (not current.compressed)). | Only the matching branch executes in discover_cameras. | Branch body |
| 327 | best[spec.key] = spec | Assignment / annotation | Updates best[spec.key] from spec. | Evaluated in discover_cameras; state changes may affect later calls. | best[spec.key] |
| 328 | return list(best.values()) | Return | Exits with list(best.values()). | Control and any result return to the caller. | Caller |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | # ---- message relay (no image processing) ------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | def _jpeg_size(data: bytes) -&gt; tuple[int, int]: | Function definition | Binds _jpeg_size with arguments data: bytes . | Defines the callable during module or class initialization; body runs on invocation. | _jpeg_size |
| 335 | """(width, height) from the JPEG start-of-frame segment.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 336 | # Walk the JPEG marker segments (each: 0xFF, marker byte, 2-byte big-endian length), | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 337 | # starting after the SOI marker (FF D8) at offset 0. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 338 | i = 2 | Assignment / annotation | Updates i from 2. | Evaluated in _jpeg_size; state changes may affect later calls. | i |
| 339 | while i + 9 &lt; len(data): | Conditional loop | Repeats while i + 9 &lt; len(data) is true. | Runs until the guard changes or control exits. | Loop body |
| 340 | if data[i] != 0xFF: | Conditional | Checks data[i] != 255. | Only the matching branch executes in _jpeg_size. | Branch body |
| 341 | raise ValueError("malformed JPEG") | Exception | Raises ValueError('malformed JPEG'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 342 | marker = data[i + 1] | Assignment / annotation | Updates marker from data[i + 1]. | Evaluated in _jpeg_size; state changes may affect later calls. | marker |
| 343 | # SOI, TEM and RST0-7 are stand-alone markers without a length field. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 344 | if marker in (0xD8, 0x01) or 0xD0 &lt;= marker &lt;= 0xD7: | Conditional | Checks marker in (216, 1) or 208 &lt;= marker &lt;= 215. | Only the matching branch executes in _jpeg_size. | Branch body |
| 345 | i += 2 | Assignment / annotation | Updates i from 2. | Evaluated in _jpeg_size; state changes may affect later calls. | i |
| 346 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in _jpeg_size; effects depend on adjacent lines. | Enclosing construct |
| 347 | (length,) = struct.unpack("&gt;H", data[i + 2:i + 4]) | Assignment / annotation | Updates (length,) from struct.unpack('&gt;H', data[i + 2:i + 4]). | Evaluated in _jpeg_size; state changes may affect later calls. | (length,) |
| 348 | # SOF0-SOF15 hold the image size; C4 (DHT), C8 (JPG) and CC (DAC) share the range but are not SOF. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 349 | # SOF layout after the length: precision (1 byte), height (2), width (2). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 350 | if 0xC0 &lt;= marker &lt;= 0xCF and marker not in (0xC4, 0xC8, 0xCC): | Conditional | Checks 192 &lt;= marker &lt;= 207 and marker not in (196, 200, 204). | Only the matching branch executes in _jpeg_size. | Branch body |
| 351 | height, width = struct.unpack("&gt;HH", data[i + 5:i + 9]) | Assignment / annotation | Updates (height, width) from struct.unpack('&gt;HH', data[i + 5:i + 9]). | Evaluated in _jpeg_size; state changes may affect later calls. | (height, width) |
| 352 | return width, height | Return | Exits with (width, height). | Control and any result return to the caller. | Caller |
| 353 | # Skip this segment (the length includes its own two bytes, not the marker). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 354 | i += 2 + length | Assignment / annotation | Updates i from 2 + length. | Evaluated in _jpeg_size; state changes may affect later calls. | i |
| 355 | raise ValueError("JPEG without a frame header") | Exception | Raises ValueError('JPEG without a frame header'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | def compressed_frame(msg: Any) -&gt; dict[str, Any]: | Function definition | Binds compressed_frame with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | compressed_frame |
| 359 | """sensor_msgs/CompressedImage (JPEG or PNG), relayed unchanged.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 360 | data = bytes(msg.data) | Assignment / annotation | Updates data from bytes(msg.data). | Evaluated in compressed_frame; state changes may affect later calls. | data |
| 361 | # The format is detected from the magic bytes; ``msg.format`` is only used as the encoding label. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 362 | if data[:2] == b"\\xff\\xd8":  # JPEG SOI marker | Conditional | Checks data[:2] == b'\\xff\\xd8'. | Only the matching branch executes in compressed_frame. | Branch body |
| 363 | width, height = _jpeg_size(data) | Assignment / annotation | Updates (width, height) from _jpeg_size(data). | Evaluated in compressed_frame; state changes may affect later calls. | (width, height) |
| 364 | return dict(media=CameraFrameMedia.COMPRESSED, content_type="image/jpeg", data=data, width=width, height=height, | Return | Exits with dict(media=CameraFrameMedia.COMPRESSED, content_type='image/jpeg', data=data, width=width, height=height, encoding=msg.format or 'jpeg'). | Control and any result return to the caller. | Caller |
| 365 | encoding=msg.format or "jpeg") | Statement / continuation | Contributes encoding=msg.format or "jpeg") to the surrounding expression, declaration or configuration. | Interpreted in compressed_frame; effects depend on adjacent lines. | Enclosing construct |
| 366 | # PNG signature followed by the IHDR chunk, which holds width and height (big-endian uint32). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 367 | if data[:8] == b"\\x89PNG\\r\\n\\x1a\\n" and data[12:16] == b"IHDR": | Conditional | Checks data[:8] == b'\\x89PNG\\r\\n\\x1a\\n' and data[12:16] == b'IHDR'. | Only the matching branch executes in compressed_frame. | Branch body |
| 368 | width, height = struct.unpack("&gt;II", data[16:24]) | Assignment / annotation | Updates (width, height) from struct.unpack('&gt;II', data[16:24]). | Evaluated in compressed_frame; state changes may affect later calls. | (width, height) |
| 369 | return dict(media=CameraFrameMedia.COMPRESSED, content_type="image/png", data=data, width=width, height=height, | Return | Exits with dict(media=CameraFrameMedia.COMPRESSED, content_type='image/png', data=data, width=width, height=height, encoding=msg.format or 'png'). | Control and any result return to the caller. | Caller |
| 370 | encoding=msg.format or "png") | Statement / continuation | Contributes encoding=msg.format or "png") to the surrounding expression, declaration or configuration. | Interpreted in compressed_frame; effects depend on adjacent lines. | Enclosing construct |
| 371 | raise ValueError(f"unsupported compressed format '{msg.format}' (JPEG or PNG expected)") | Exception | Raises ValueError(f"unsupported compressed format '{msg.format}' (JPEG or PNG expected)"). | Unwinds until a compatible handler catches it. | Exception handlers |
| 372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | def raw_frame(msg: Any) -&gt; dict[str, Any]: | Function definition | Binds raw_frame with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | raw_frame |
| 375 | """sensor_msgs/Image, relayed as its pixel bytes for the browser to draw.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 376 | encoding = msg.encoding.lower() | Assignment / annotation | Updates encoding from msg.encoding.lower(). | Evaluated in raw_frame; state changes may affect later calls. | encoding |
| 377 | if encoding not in RAW_ENCODINGS: | Conditional | Checks encoding not in RAW_ENCODINGS. | Only the matching branch executes in raw_frame. | Branch body |
| 378 | raise ValueError(f"unsupported image encoding {msg.encoding}") | Exception | Raises ValueError(f'unsupported image encoding {msg.encoding}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 379 | data = bytes(msg.data) | Assignment / annotation | Updates data from bytes(msg.data). | Evaluated in raw_frame; state changes may affect later calls. | data |
| 380 | # Reject truncated or empty images before the browser tries to decode them. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 381 | if msg.step * msg.height &gt; len(data) or msg.width &lt;= 0 or msg.height &lt;= 0: | Conditional | Checks msg.step * msg.height &gt; len(data) or msg.width &lt;= 0 or msg.height &lt;= 0. | Only the matching branch executes in raw_frame. | Branch body |
| 382 | raise ValueError(f"image data too short for {msg.width}x{msg.height} step {msg.step}") | Exception | Raises ValueError(f'image data too short for {msg.width}x{msg.height} step {msg.step}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 383 | # step and endianness travel with the bytes so the browser can decode rows and 16 / 32-bit pixels. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 384 | return dict(media=CameraFrameMedia.RAW, content_type="application/octet-stream", data=data, width=msg.width, | Return | Exits with dict(media=CameraFrameMedia.RAW, content_type='application/octet-stream', data=data, width=msg.width, height=msg.height, encoding=encoding, step…. | Control and any result return to the caller. | Caller |
| 385 | height=msg.height, encoding=encoding, step=msg.step, big_endian=bool(msg.is_bigendian)) | Function or method call | Applies bool to msg.is_bigendian. | Runs when raw_frame reaches the expression. | bool |

<a id="f-84ec4e0967b45c"></a>

#### 10.292 Booster_T2/dashboard/backend/app/robots/booster_t2/config.py

- Package and format — · python · dashboard Python service. 78 lines.
- Role Booster T2 configuration fields (Stage 31): declared by the Booster adapter, never common..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/schema.py](part_035.md#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0).
- Referenced by [Booster_T2/dashboard/backend/app/api/config.py](part_035.md#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/config/persistence.py](part_035.md#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3).
- Definitions _spec L22, _below_limit L26, booster_config_fields L33, check L27.

**Original source with line numbers**

```python
    1  """Booster T2 configuration fields (Stage 31): declared by the Booster adapter, never common.
    2  
    3  The Booster feed's ROS 2 topics, stale thresholds, teleop defaults and
    4  limits, and the T2 identity. Editable: topic names, ROS domain / namespace and
    5  stale thresholds (next start), teleop step defaults (live, never above the
    6  limits). Read-only: the bridge topic contract, locomotion limits, deadman
    7  lease and watchdog (safety-relevant: changed in code review only).
    8  """
    9  
   10  from __future__ import annotations
   11  
   12  from app.config.schema import FieldSpec
   13  from app.config.settings import Settings
   14  
   15  BOOSTER_T2_ID = "booster_t2"
   16  TOPIC = r"/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}"
   17  NAMESPACE = r"(/[A-Za-z0-9_]+)*"
   18  SAFETY = "Safety-relevant: changed only in code review, never from the browser"
   19  CONTRACT = "Fixed by the booster_t2_ros_bridge topic contract"
   20  
   21  
   22  def _spec(key: str, label: str, type_: str, read, default, **kw) -> FieldSpec:  # type: ignore[no-untyped-def]
   23      return FieldSpec(f"{BOOSTER_T2_ID}.{key}", BOOSTER_T2_ID, label, type_, read, default, robot_id=BOOSTER_T2_ID, **kw)
   24  
   25  
   26  def _below_limit(axis: str):  # type: ignore[no-untyped-def]
   27      def check(value, effective):  # type: ignore[no-untyped-def]
   28          limit = effective(f"{BOOSTER_T2_ID}.limits.{axis}_max")
   29          return None if value <= limit else f"must not exceed the {axis} limit {limit}"
   30      return check
   31  
   32  
   33  def booster_config_fields(workspace: str, replay_root: str) -> list[FieldSpec]:
   34      robot_topics = ("low_state", "robot_states", "odometer", "fall_down", "ai_subtitle")
   35      env_topic = {"low_state": "LOW_STATE", "robot_states": "STATES", "odometer": "ODOMETER", "fall_down": "FALL_DOWN", "ai_subtitle": "AI_SUBTITLE"}
   36      defaults = Settings()
   37      specs = [
   38          _spec("identity.variant", "Variant", "str", lambda s: "T2 · 31 DoF", "T2 · 31 DoF", read_only_reason="The T2 hardware variant"),
   39          _spec("workspace", "Workspace", "path", lambda s: workspace, workspace, read_only_reason="The Booster project location"),
   40          _spec("replay_root", "Recordings", "path", lambda s: replay_root, replay_root, read_only_reason="Section 30 telemetry directory"),
   41          _spec("ros_domain_id", "ROS domain id", "int", lambda s: s.ros_domain_id, 0, env="ROS_DOMAIN_ID", settings_path="ros_domain_id",
   42                editable=True, minimum=0, maximum=232),
   43          _spec("ros_namespace", "ROS namespace", "str", lambda s: s.ros_namespace, "", env="DASHBOARD_ROS_NAMESPACE",
   44                settings_path="ros_namespace", editable=True, pattern=NAMESPACE),
   45      ]
   46      for name in robot_topics:
   47          specs.append(_spec(f"robot_topics.{name}", f"Topic {name}", "str", lambda s, n=name: getattr(s.robot_topics, n),
   48                             getattr(defaults.robot_topics, name), env=f"DASHBOARD_ROBOT_{env_topic[name]}_TOPIC",
   49                             settings_path=f"robot_topics.{name}", editable=True, pattern=TOPIC))
   50      specs.append(_spec("camera_topics", "Camera topics", "str",
   51                         lambda s: ", ".join(s.camera_topics) or "auto (every image topic on the ROS 2 graph)",
   52                         "auto (every image topic on the ROS 2 graph)", env="DASHBOARD_CAMERA_TOPICS",
   53                         read_only_reason="Discovered on the ROS 2 graph; restrict with DASHBOARD_CAMERA_TOPICS (comma separated)"))
   54      for name in ("bridge_status", "bridge_capabilities", "teleop_status", "teleop_cmd_vel", "teleop_deadman", "teleop_execute_enable"):
   55          specs.append(_spec(f"topics.{name}", f"Bridge topic {name}", "str", lambda s, n=name: getattr(s.topics, n),
   56                             getattr(defaults.topics, name), read_only_reason=CONTRACT))
   57      for key, attr, env, label in (("robot_state_ms", "robot_stale_ms", "DASHBOARD_ROBOT_STALE_MS", "/low_state stale after"),
   58                                    ("robot_states_ms", "robot_states_stale_ms", "DASHBOARD_ROBOT_STATES_STALE_MS", "/robot_states stale after"),
   59                                    ("bridge_status_ms", "bridge_stale_ms", None, "Bridge status stale after"),
   60                                    ("capabilities_ms", "capabilities_stale_ms", None, "Capabilities stale after"),
   61                                    ("teleop_status_ms", "teleop_stale_ms", None, "Teleop status stale after")):
   62          specs.append(_spec(f"stale.{key}", label, "int", lambda s, a=attr: getattr(s, a), getattr(defaults, attr), env=env,
   63                             settings_path=attr, units="ms", editable=True, minimum=100, maximum=60_000))
   64      for axis, unit in (("vx", "m/s"), ("vy", "m/s"), ("vyaw", "rad/s")):
   65          specs.append(_spec(f"limits.{axis}_max", f"{axis} limit", "float", lambda s, a=axis: getattr(s.limits, f"{a}_max"),
   66                             getattr(defaults.limits, f"{axis}_max"), units=unit, read_only_reason=SAFETY))
   67          specs.append(_spec(f"teleop_defaults.{axis}", f"{axis} step default", "float", lambda s, a=axis: getattr(s.teleop_defaults, a),
   68                             getattr(defaults.teleop_defaults, axis), units=unit, editable=True, restart_required=False, minimum=0.01,
   69                             maximum=10.0, check=_below_limit(axis), description="Keyboard teleop step (applied live)"))
   70      specs += [
   71          _spec("deadman_lease_ms", "Deadman lease", "int", lambda s: s.deadman_lease_ms, defaults.deadman_lease_ms, units="ms",
   72                read_only_reason=SAFETY),
   73          _spec("teleop_watchdog_ms", "Teleop watchdog", "int", lambda s: s.teleop_watchdog_ms, defaults.teleop_watchdog_ms, units="ms",
   74                read_only_reason="Owned by the teleop node (display only)"),
   75          _spec("robot_summary_hz", "Robot summary rate", "float", lambda s: s.robot_summary_hz, defaults.robot_summary_hz, units="Hz",
   76                read_only_reason="Fixed in code"),
   77      ]
   78      return specs
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 configuration fields (Stage 31): declared by the Booster adapter, never common. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The Booster feed's ROS 2 topics, stale thresholds, teleop defaults and | Statement / continuation | Contributes The Booster feed's ROS 2 topics, stale thresholds, teleop defaults and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | limits, and the T2 identity. Editable: topic names, ROS domain / namespace and | Statement / continuation | Contributes limits, and the T2 identity. Editable: topic names, ROS domain / namespace and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | stale thresholds (next start), teleop step defaults (live, never above the | Statement / continuation | Contributes stale thresholds (next start), teleop step defaults (live, never above the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | limits). Read-only: the bridge topic contract, locomotion limits, deadman | Statement / continuation | Contributes limits). Read-only: the bridge topic contract, locomotion limits, deadman to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | lease and watchdog (safety-relevant: changed in code review only). | Statement / continuation | Contributes lease and watchdog (safety-relevant: changed in code review only). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from app.config.schema import FieldSpec | Python import | from app.config.schema import FieldSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | BOOSTER_T2_ID = "booster_t2" | Assignment / annotation | Updates BOOSTER_T2_ID from 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_T2_ID |
| 16 | TOPIC = r"/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}" | Assignment / annotation | Updates TOPIC from '/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}'. | Evaluated in module / file scope; state changes may affect later calls. | TOPIC |
| 17 | NAMESPACE = r"(/[A-Za-z0-9_]+)*" | Assignment / annotation | Updates NAMESPACE from '(/[A-Za-z0-9_]+)*'. | Evaluated in module / file scope; state changes may affect later calls. | NAMESPACE |
| 18 | SAFETY = "Safety-relevant: changed only in code review, never from the browser" | Assignment / annotation | Updates SAFETY from 'Safety-relevant: changed only in code review, never from the browser'. | Evaluated in module / file scope; state changes may affect later calls. | SAFETY |
| 19 | CONTRACT = "Fixed by the booster_t2_ros_bridge topic contract" | Assignment / annotation | Updates CONTRACT from 'Fixed by the booster_t2_ros_bridge topic contract'. | Evaluated in module / file scope; state changes may affect later calls. | CONTRACT |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def _spec(key: str, label: str, type_: str, read, default, **kw) -&gt; FieldSpec:  # type: ignore[no-untyped-def] | Function definition | Binds _spec with arguments key: str, label: str, type_: str, read, default, **kw . | Defines the callable during module or class initialization; body runs on invocation. | _spec |
| 23 | return FieldSpec(f"{BOOSTER_T2_ID}.{key}", BOOSTER_T2_ID, label, type_, read, default, robot_id=BOOSTER_T2_ID, **kw) | Return | Exits with FieldSpec(f'{BOOSTER_T2_ID}.{key}', BOOSTER_T2_ID, label, type_, read, default, robot_id=BOOSTER_T2_ID, **kw). | Control and any result return to the caller. | Caller |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def _below_limit(axis: str):  # type: ignore[no-untyped-def] | Function definition | Binds _below_limit with arguments axis: str . | Defines the callable during module or class initialization; body runs on invocation. | _below_limit |
| 27 | def check(value, effective):  # type: ignore[no-untyped-def] | Function definition | Binds check with arguments value, effective . | Defines the callable during module or class initialization; body runs on invocation. | check |
| 28 | limit = effective(f"{BOOSTER_T2_ID}.limits.{axis}_max") | Assignment / annotation | Updates limit from effective(f'{BOOSTER_T2_ID}.limits.{axis}_max'). | Evaluated in _below_limit.check; state changes may affect later calls. | limit |
| 29 | return None if value &lt;= limit else f"must not exceed the {axis} limit {limit}" | Return | Exits with None if value &lt;= limit else f'must not exceed the {axis} limit {limit}'. | Control and any result return to the caller. | Caller |
| 30 | return check | Return | Exits with check. | Control and any result return to the caller. | Caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def booster_config_fields(workspace: str, replay_root: str) -&gt; list[FieldSpec]: | Function definition | Binds booster_config_fields with arguments workspace: str, replay_root: str . | Defines the callable during module or class initialization; body runs on invocation. | booster_config_fields |
| 34 | robot_topics = ("low_state", "robot_states", "odometer", "fall_down", "ai_subtitle") | Assignment / annotation | Updates robot_topics from ('low_state', 'robot_states', 'odometer', 'fall_down', 'ai_subtitle'). | Evaluated in booster_config_fields; state changes may affect later calls. | robot_topics |
| 35 | env_topic = {"low_state": "LOW_STATE", "robot_states": "STATES", "odometer": "ODOMETER", "fall_down": "FALL_DOWN", "ai_subtitle": "AI_SUBTITLE"} | Assignment / annotation | Updates env_topic from {'low_state': 'LOW_STATE', 'robot_states': 'STATES', 'odometer': 'ODOMETER', 'fall_down': 'FALL_DOWN', 'ai_subtitle': 'AI_SUBTITLE'}. | Evaluated in booster_config_fields; state changes may affect later calls. | env_topic |
| 36 | defaults = Settings() | Assignment / annotation | Updates defaults from Settings(). | Evaluated in booster_config_fields; state changes may affect later calls. | defaults |
| 37 | specs = [ | Assignment / annotation | Updates specs from [_spec('identity.variant', 'Variant', 'str', lambda s: 'T2 · 31 DoF', 'T2 · 31 DoF', read_only_reason='The T2 hardware variant'), _spec('workspace', 'Workspace…. | Evaluated in booster_config_fields; state changes may affect later calls. | specs |
| 38 | _spec("identity.variant", "Variant", "str", lambda s: "T2 · 31 DoF", "T2 · 31 DoF", read_only_reason="The T2 hardware variant"), | Function or method call | Applies _spec to 'identity.variant', 'Variant', 'str', lambda s: 'T2 · 31 DoF', 'T2 · 31 DoF'. | Runs when booster_config_fields reaches the expression. | _spec |
| 39 | _spec("workspace", "Workspace", "path", lambda s: workspace, workspace, read_only_reason="The Booster project location"), | Function or method call | Applies _spec to 'workspace', 'Workspace', 'path', lambda s: workspace, workspace. | Runs when booster_config_fields reaches the expression. | _spec |
| 40 | _spec("replay_root", "Recordings", "path", lambda s: replay_root, replay_root, read_only_reason="Section 30 telemetry directory"), | Function or method call | Applies _spec to 'replay_root', 'Recordings', 'path', lambda s: replay_root, replay_root. | Runs when booster_config_fields reaches the expression. | _spec |
| 41 | _spec("ros_domain_id", "ROS domain id", "int", lambda s: s.ros_domain_id, 0, env="ROS_DOMAIN_ID", settings_path="ros_domain_id", | Function or method call | Applies _spec to 'ros_domain_id', 'ROS domain id', 'int', lambda s: s.ros_domain_id, 0. | Runs when booster_config_fields reaches the expression. | _spec |
| 42 | editable=True, minimum=0, maximum=232), | Statement / continuation | Contributes editable=True, minimum=0, maximum=232), to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 43 | _spec("ros_namespace", "ROS namespace", "str", lambda s: s.ros_namespace, "", env="DASHBOARD_ROS_NAMESPACE", | Function or method call | Applies _spec to 'ros_namespace', 'ROS namespace', 'str', lambda s: s.ros_namespace, ''. | Runs when booster_config_fields reaches the expression. | _spec |
| 44 | settings_path="ros_namespace", editable=True, pattern=NAMESPACE), | Statement / continuation | Contributes settings_path="ros_namespace", editable=True, pattern=NAMESPACE), to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 45 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | for name in robot_topics: | Iteration | Binds name for members of robot_topics. | Repeats the enclosed operations in booster_config_fields. | Loop body |
| 47 | specs.append(_spec(f"robot_topics.{name}", f"Topic {name}", "str", lambda s, n=name: getattr(s.robot_topics, n), | Function or method call | Applies specs.append to _spec(f'robot_topics.{name}', f'Topic {name}', 'str', lambda s, n=name: getattr(s.robot_topics, n), getattr(defaults.robot_topics, name), env=f'…. | Runs when booster_config_fields reaches the expression. | specs.append |
| 48 | getattr(defaults.robot_topics, name), env=f"DASHBOARD_ROBOT_{env_topic[name]}_TOPIC", | Function or method call | Applies getattr to defaults.robot_topics, name. | Runs when booster_config_fields reaches the expression. | getattr |
| 49 | settings_path=f"robot_topics.{name}", editable=True, pattern=TOPIC)) | Statement / continuation | Contributes settings_path=f"robot_topics.{name}", editable=True, pattern=TOPIC)) to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 50 | specs.append(_spec("camera_topics", "Camera topics", "str", | Function or method call | Applies specs.append to _spec('camera_topics', 'Camera topics', 'str', lambda s: ', '.join(s.camera_topics) or 'auto (every image topic on the ROS 2 graph)', 'auto (eve…. | Runs when booster_config_fields reaches the expression. | specs.append |
| 51 | lambda s: ", ".join(s.camera_topics) or "auto (every image topic on the ROS 2 graph)", | Function or method call | Applies ', '.join to s.camera_topics. | Runs when booster_config_fields reaches the expression. | ', '.join |
| 52 | "auto (every image topic on the ROS 2 graph)", env="DASHBOARD_CAMERA_TOPICS", | Statement / continuation | Contributes "auto (every image topic on the ROS 2 graph)", env="DASHBOARD_CAMERA_TOPICS", to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 53 | read_only_reason="Discovered on the ROS 2 graph; restrict with DASHBOARD_CAMERA_TOPICS (comma separated)")) | Statement / continuation | Contributes read_only_reason="Discovered on the ROS 2 graph; restrict with DASHBOARD_CAMERA_TOPICS (comma separated)")) to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 54 | for name in ("bridge_status", "bridge_capabilities", "teleop_status", "teleop_cmd_vel", "teleop_deadman", "teleop_execute_enable"): | Iteration | Binds name for members of ('bridge_status', 'bridge_capabilities', 'teleop_status', 'teleop_cmd_vel', 'teleop_deadman', 'teleop_execute_enable'). | Repeats the enclosed operations in booster_config_fields. | Loop body |
| 55 | specs.append(_spec(f"topics.{name}", f"Bridge topic {name}", "str", lambda s, n=name: getattr(s.topics, n), | Function or method call | Applies specs.append to _spec(f'topics.{name}', f'Bridge topic {name}', 'str', lambda s, n=name: getattr(s.topics, n), getattr(defaults.topics, name), read_only_reason=…. | Runs when booster_config_fields reaches the expression. | specs.append |
| 56 | getattr(defaults.topics, name), read_only_reason=CONTRACT)) | Function or method call | Applies getattr to defaults.topics, name. | Runs when booster_config_fields reaches the expression. | getattr |
| 57 | for key, attr, env, label in (("robot_state_ms", "robot_stale_ms", "DASHBOARD_ROBOT_STALE_MS", "/low_state stale after"), | Iteration | Binds (key, attr, env, label) for members of (('robot_state_ms', 'robot_stale_ms', 'DASHBOARD_ROBOT_STALE_MS', '/low_state stale after'), ('robot_states_ms', 'robot_states_stale_ms', '…. | Repeats the enclosed operations in booster_config_fields. | Loop body |
| 58 | ("robot_states_ms", "robot_states_stale_ms", "DASHBOARD_ROBOT_STATES_STALE_MS", "/robot_states stale after"), | Statement / continuation | Contributes ("robot_states_ms", "robot_states_stale_ms", "DASHBOARD_ROBOT_STATES_STALE_MS", "/robot_states stale after"), to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 59 | ("bridge_status_ms", "bridge_stale_ms", None, "Bridge status stale after"), | Statement / continuation | Contributes ("bridge_status_ms", "bridge_stale_ms", None, "Bridge status stale after"), to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 60 | ("capabilities_ms", "capabilities_stale_ms", None, "Capabilities stale after"), | Statement / continuation | Contributes ("capabilities_ms", "capabilities_stale_ms", None, "Capabilities stale after"), to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 61 | ("teleop_status_ms", "teleop_stale_ms", None, "Teleop status stale after")): | Statement / continuation | Contributes ("teleop_status_ms", "teleop_stale_ms", None, "Teleop status stale after")): to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 62 | specs.append(_spec(f"stale.{key}", label, "int", lambda s, a=attr: getattr(s, a), getattr(defaults, attr), env=env, | Function or method call | Applies specs.append to _spec(f'stale.{key}', label, 'int', lambda s, a=attr: getattr(s, a), getattr(defaults, attr), env=env, settings_path=attr, units='ms', editable=…. | Runs when booster_config_fields reaches the expression. | specs.append |
| 63 | settings_path=attr, units="ms", editable=True, minimum=100, maximum=60_000)) | Statement / continuation | Contributes settings_path=attr, units="ms", editable=True, minimum=100, maximum=60_000)) to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 64 | for axis, unit in (("vx", "m/s"), ("vy", "m/s"), ("vyaw", "rad/s")): | Iteration | Binds (axis, unit) for members of (('vx', 'm/s'), ('vy', 'm/s'), ('vyaw', 'rad/s')). | Repeats the enclosed operations in booster_config_fields. | Loop body |
| 65 | specs.append(_spec(f"limits.{axis}_max", f"{axis} limit", "float", lambda s, a=axis: getattr(s.limits, f"{a}_max"), | Function or method call | Applies specs.append to _spec(f'limits.{axis}_max', f'{axis} limit', 'float', lambda s, a=axis: getattr(s.limits, f'{a}_max'), getattr(defaults.limits, f'{axis}_max'), …. | Runs when booster_config_fields reaches the expression. | specs.append |
| 66 | getattr(defaults.limits, f"{axis}_max"), units=unit, read_only_reason=SAFETY)) | Function or method call | Applies getattr to defaults.limits, f'{axis}_max'. | Runs when booster_config_fields reaches the expression. | getattr |
| 67 | specs.append(_spec(f"teleop_defaults.{axis}", f"{axis} step default", "float", lambda s, a=axis: getattr(s.teleop_defaults, a), | Function or method call | Applies specs.append to _spec(f'teleop_defaults.{axis}', f'{axis} step default', 'float', lambda s, a=axis: getattr(s.teleop_defaults, a), getattr(defaults.teleop_defau…. | Runs when booster_config_fields reaches the expression. | specs.append |
| 68 | getattr(defaults.teleop_defaults, axis), units=unit, editable=True, restart_required=False, minimum=0.01, | Function or method call | Applies getattr to defaults.teleop_defaults, axis. | Runs when booster_config_fields reaches the expression. | getattr |
| 69 | maximum=10.0, check=_below_limit(axis), description="Keyboard teleop step (applied live)")) | Function or method call | Applies _below_limit to axis. | Runs when booster_config_fields reaches the expression. | _below_limit |
| 70 | specs += [ | Assignment / annotation | Updates specs from [_spec('deadman_lease_ms', 'Deadman lease', 'int', lambda s: s.deadman_lease_ms, defaults.deadman_lease_ms, units='ms', read_only_reason=SAFETY), _spec('teleop…. | Evaluated in booster_config_fields; state changes may affect later calls. | specs |
| 71 | _spec("deadman_lease_ms", "Deadman lease", "int", lambda s: s.deadman_lease_ms, defaults.deadman_lease_ms, units="ms", | Function or method call | Applies _spec to 'deadman_lease_ms', 'Deadman lease', 'int', lambda s: s.deadman_lease_ms, defaults.deadman_lease_ms. | Runs when booster_config_fields reaches the expression. | _spec |
| 72 | read_only_reason=SAFETY), | Statement / continuation | Contributes read_only_reason=SAFETY), to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 73 | _spec("teleop_watchdog_ms", "Teleop watchdog", "int", lambda s: s.teleop_watchdog_ms, defaults.teleop_watchdog_ms, units="ms", | Function or method call | Applies _spec to 'teleop_watchdog_ms', 'Teleop watchdog', 'int', lambda s: s.teleop_watchdog_ms, defaults.teleop_watchdog_ms. | Runs when booster_config_fields reaches the expression. | _spec |
| 74 | read_only_reason="Owned by the teleop node (display only)"), | Statement / continuation | Contributes read_only_reason="Owned by the teleop node (display only)"), to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 75 | _spec("robot_summary_hz", "Robot summary rate", "float", lambda s: s.robot_summary_hz, defaults.robot_summary_hz, units="Hz", | Function or method call | Applies _spec to 'robot_summary_hz', 'Robot summary rate', 'float', lambda s: s.robot_summary_hz, defaults.robot_summary_hz. | Runs when booster_config_fields reaches the expression. | _spec |
| 76 | read_only_reason="Fixed in code"), | Statement / continuation | Contributes read_only_reason="Fixed in code"), to the surrounding expression, declaration or configuration. | Interpreted in booster_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 77 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | return specs | Return | Exits with specs. | Control and any result return to the caller. | Caller |

<a id="f-e2d5c755ffb7b5"></a>

#### 10.293 Booster_T2/dashboard/backend/app/robots/booster_t2/evidence.py

- Package and format — · python · dashboard Python service. 113 lines.
- Role Booster T2 runtime evidence (Stages 10–11): the Booster snapshot in the common model..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/runtime.py](part_037.md#f-4448b6ac67adf6), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3).
- Definitions _low_state L38, _ros_hop L43, _robot_hop L58, booster_evidence L71.

**Original source with line numbers**

```python
    1  """Booster T2 runtime evidence (Stages 10–11): the Booster snapshot in the common model.
    2  
    3  Maps what ``StatusService.snapshot()`` already derives (links, per-topic
    4  ``Freshness``, ``derive_health`` subsystems, alerts) onto the robot-neutral
    5  ``RuntimeEvidence``. No second stale calculation: staleness is the
    6  translators' ``Freshness.stale`` with the configured thresholds.
    7  
    8  Hops (Stage 01 section 11): backend <-> ROS 2 (graph + bridge/teleop status
    9  freshness) and ROS 2 <-> robot (robot topic freshness). In mock mode there is
   10  one hop: the mock feed.
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  from app.models.runtime import ConnectionHop, ConnectionState, RobotIssue, RuntimeEvidence, worst_connection
   16  from app.models.status import DashboardSnapshot, DataSource, Freshness, LinkState, Severity
   17  
   18  # Stage 01 section 11 mapping. UNKNOWN on the ROS hop means "discovering the graph".
   19  _LINK = {
   20      LinkState.CONNECTED: ConnectionState.CONNECTED,
   21      LinkState.DEGRADED: ConnectionState.DEGRADED,
   22      LinkState.DISCONNECTED: ConnectionState.OFFLINE,
   23      LinkState.ERROR: ConnectionState.ERROR,
   24      LinkState.UNKNOWN: ConnectionState.CONNECTING,
   25      LinkState.MOCK: ConnectionState.CONNECTED,
   26  }
   27  
   28  # Stable issue code per alert subsystem (alerts carry no code of their own).
   29  _ALERT_CODES = {
   30      "dashboard": "DATA_SIMULATED",
   31      "ros": "ROS_TRANSPORT",
   32      "application": "APPLICATION_STATE",
   33      "teleop": "TELEOP_STATE",
   34      "robot": "ROBOT_STATE",
   35  }
   36  
   37  
   38  def _low_state(snap: DashboardSnapshot) -> Freshness | None:
   39      topic = next((t for t in snap.robot_state.topics if t.key == "low_state"), None)
   40      return topic.freshness if topic is not None else None
   41  
   42  
   43  def _ros_hop(snap: DashboardSnapshot) -> ConnectionHop:
   44      link = snap.connections.backend_ros
   45      state = _LINK[link.state]
   46      detail = link.detail
   47      if state in (ConnectionState.CONNECTED, ConnectionState.DEGRADED):
   48          stale = [
   49              name
   50              for name, fresh in (("bridge status", snap.bridge.freshness), ("teleop status", snap.teleop.freshness))
   51              if fresh.received and fresh.stale
   52          ]
   53          if stale:
   54              state, detail = ConnectionState.STALE, f"{', '.join(stale)} stale"
   55      return ConnectionHop(key="ros", label="ROS 2", state=state, detail=detail)
   56  
   57  
   58  def _robot_hop(snap: DashboardSnapshot) -> ConnectionHop:
   59      link = snap.robot_state.link
   60      state = _LINK[link.state]
   61      low = _low_state(snap)
   62      # The robot translator reports DISCONNECTED both before any data and after
   63      # data stopped; the second is STALE (Stage 01: Freshness.stale -> STALE).
   64      if link.state == LinkState.DISCONNECTED and low is not None and low.received:
   65          state = ConnectionState.STALE
   66      # Robot telemetry is observation, not proof that an SDK request can be
   67      # published. Keep its health visible without blocking the local teleop path.
   68      return ConnectionHop(key="robot", label="Robot", state=state, detail=link.detail, command_path=False)
   69  
   70  
   71  def booster_evidence(snap: DashboardSnapshot) -> RuntimeEvidence:
   72      mock = snap.source == DataSource.MOCK
   73      if mock:
   74          hops = [
   75              ConnectionHop(
   76                  key="feed",
   77                  label="Mock feed",
   78                  state=ConnectionState.CONNECTED,
   79                  detail="Simulated bridge and robot topics; ROS 2 and the robot are not used",
   80              )
   81          ]
   82      else:
   83          hops = [_ros_hop(snap), _robot_hop(snap)]
   84      connection = worst_connection(h.state for h in hops)
   85      worst = next(h for h in hops if h.state == connection)
   86      ros_link = snap.connections.backend_ros.state
   87      issues = [
   88          RobotIssue(
   89              code=_ALERT_CODES.get(alert.subsystem, "ROBOT_ALERT"),
   90              severity=alert.severity,
   91              message=alert.message,
   92              subsystem=alert.subsystem,
   93              # Link and freshness warnings clear by themselves when data returns.
   94              retryable=alert.severity == Severity.WARN and alert.subsystem in {"ros", "robot"},
   95              timestamp=snap.server_time,
   96          )
   97          for alert in snap.alerts
   98      ]
   99      return RuntimeEvidence(
  100          connection=connection,
  101          detail="Mock feed: simulated robot data" if mock else f"{worst.label}: {worst.detail}",
  102          hops=hops,
  103          telemetry=_low_state(snap),
  104          transport_initialized=None if mock else ros_link not in (LinkState.ERROR, LinkState.DISCONNECTED),
  105          state_reception_started=None if mock else ros_link not in (LinkState.ERROR, LinkState.DISCONNECTED),
  106          issues=issues,
  107          extensions={
  108              # Existing Booster subsystem health (Overview tiles), unchanged.
  109              "subsystems": [h.model_dump(mode="json") for h in snap.health],
  110              "application_state": snap.robot.application_state.value,
  111              "execution": snap.robot.execution.value,
  112          },
  113      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 runtime evidence (Stages 10–11): the Booster snapshot in the common model. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Maps what ``StatusService.snapshot()`` already derives (links, per-topic | Statement / continuation | Contributes Maps what ``StatusService.snapshot()`` already derives (links, per-topic to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``Freshness``, ``derive_health`` subsystems, alerts) onto the robot-neutral | Statement / continuation | Contributes ``Freshness``, ``derive_health`` subsystems, alerts) onto the robot-neutral to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``RuntimeEvidence``. No second stale calculation: staleness is the | Statement / continuation | Contributes ``RuntimeEvidence``. No second stale calculation: staleness is the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | translators' ``Freshness.stale`` with the configured thresholds. | Statement / continuation | Contributes translators' ``Freshness.stale`` with the configured thresholds. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | Hops (Stage 01 section 11): backend &lt;-&gt; ROS 2 (graph + bridge/teleop status | Statement / continuation | Contributes Hops (Stage 01 section 11): backend &lt;-&gt; ROS 2 (graph + bridge/teleop status to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | freshness) and ROS 2 &lt;-&gt; robot (robot topic freshness). In mock mode there is | Statement / continuation | Contributes freshness) and ROS 2 &lt;-&gt; robot (robot topic freshness). In mock mode there is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | one hop: the mock feed. | Statement / continuation | Contributes one hop: the mock feed. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.models.runtime import ConnectionHop, ConnectionState, RobotIssue, RuntimeEvidence, worst_connection | Python import | from app.models.runtime import ConnectionHop, ConnectionState, RobotIssue, RuntimeEvidence, worst_connection | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.status import DashboardSnapshot, DataSource, Freshness, LinkState, Severity | Python import | from app.models.status import DashboardSnapshot, DataSource, Freshness, LinkState, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | # Stage 01 section 11 mapping. UNKNOWN on the ROS hop means "discovering the graph". | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | _LINK = { | Assignment / annotation | Updates _LINK from {LinkState.CONNECTED: ConnectionState.CONNECTED, LinkState.DEGRADED: ConnectionState.DEGRADED, LinkState.DISCONNECTED: ConnectionState.OFFLINE, LinkState.ERROR…. | Evaluated in module / file scope; state changes may affect later calls. | _LINK |
| 20 | LinkState.CONNECTED: ConnectionState.CONNECTED, | Statement / continuation | Contributes LinkState.CONNECTED: ConnectionState.CONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | LinkState.DEGRADED: ConnectionState.DEGRADED, | Statement / continuation | Contributes LinkState.DEGRADED: ConnectionState.DEGRADED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | LinkState.DISCONNECTED: ConnectionState.OFFLINE, | Statement / continuation | Contributes LinkState.DISCONNECTED: ConnectionState.OFFLINE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | LinkState.ERROR: ConnectionState.ERROR, | Statement / continuation | Contributes LinkState.ERROR: ConnectionState.ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | LinkState.UNKNOWN: ConnectionState.CONNECTING, | Statement / continuation | Contributes LinkState.UNKNOWN: ConnectionState.CONNECTING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | LinkState.MOCK: ConnectionState.CONNECTED, | Statement / continuation | Contributes LinkState.MOCK: ConnectionState.CONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | # Stable issue code per alert subsystem (alerts carry no code of their own). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | _ALERT_CODES = { | Assignment / annotation | Updates _ALERT_CODES from {'dashboard': 'DATA_SIMULATED', 'ros': 'ROS_TRANSPORT', 'application': 'APPLICATION_STATE', 'teleop': 'TELEOP_STATE', 'robot': 'ROBOT_STATE'}. | Evaluated in module / file scope; state changes may affect later calls. | _ALERT_CODES |
| 30 | "dashboard": "DATA_SIMULATED", | Statement / continuation | Contributes "dashboard": "DATA_SIMULATED", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "ros": "ROS_TRANSPORT", | Statement / continuation | Contributes "ros": "ROS_TRANSPORT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | "application": "APPLICATION_STATE", | Statement / continuation | Contributes "application": "APPLICATION_STATE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | "teleop": "TELEOP_STATE", | Statement / continuation | Contributes "teleop": "TELEOP_STATE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | "robot": "ROBOT_STATE", | Statement / continuation | Contributes "robot": "ROBOT_STATE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def _low_state(snap: DashboardSnapshot) -&gt; Freshness \| None: | Function definition | Binds _low_state with arguments snap: DashboardSnapshot . | Defines the callable during module or class initialization; body runs on invocation. | _low_state |
| 39 | topic = next((t for t in snap.robot_state.topics if t.key == "low_state"), None) | Assignment / annotation | Updates topic from next((t for t in snap.robot_state.topics if t.key == 'low_state'), None). | Evaluated in _low_state; state changes may affect later calls. | topic |
| 40 | return topic.freshness if topic is not None else None | Return | Exits with topic.freshness if topic is not None else None. | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def _ros_hop(snap: DashboardSnapshot) -&gt; ConnectionHop: | Function definition | Binds _ros_hop with arguments snap: DashboardSnapshot . | Defines the callable during module or class initialization; body runs on invocation. | _ros_hop |
| 44 | link = snap.connections.backend_ros | Assignment / annotation | Updates link from snap.connections.backend_ros. | Evaluated in _ros_hop; state changes may affect later calls. | link |
| 45 | state = _LINK[link.state] | Assignment / annotation | Updates state from _LINK[link.state]. | Evaluated in _ros_hop; state changes may affect later calls. | state |
| 46 | detail = link.detail | Assignment / annotation | Updates detail from link.detail. | Evaluated in _ros_hop; state changes may affect later calls. | detail |
| 47 | if state in (ConnectionState.CONNECTED, ConnectionState.DEGRADED): | Conditional | Checks state in (ConnectionState.CONNECTED, ConnectionState.DEGRADED). | Only the matching branch executes in _ros_hop. | Branch body |
| 48 | stale = [ | Assignment / annotation | Updates stale from [name for name, fresh in (('bridge status', snap.bridge.freshness), ('teleop status', snap.teleop.freshness)) if fresh.received and fresh.stale]. | Evaluated in _ros_hop; state changes may affect later calls. | stale |
| 49 | name | Statement / continuation | Contributes name to the surrounding expression, declaration or configuration. | Interpreted in _ros_hop; effects depend on adjacent lines. | Enclosing construct |
| 50 | for name, fresh in (("bridge status", snap.bridge.freshness), ("teleop status", snap.teleop.freshness)) | Statement / continuation | Contributes for name, fresh in (("bridge status", snap.bridge.freshness), ("teleop status", snap.teleop.freshness)) to the surrounding expression, declaration or configuration. | Interpreted in _ros_hop; effects depend on adjacent lines. | Enclosing construct |
| 51 | if fresh.received and fresh.stale | Statement / continuation | Contributes if fresh.received and fresh.stale to the surrounding expression, declaration or configuration. | Interpreted in _ros_hop; effects depend on adjacent lines. | Enclosing construct |
| 52 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | if stale: | Conditional | Checks stale. | Only the matching branch executes in _ros_hop. | Branch body |
| 54 | state, detail = ConnectionState.STALE, f"{', '.join(stale)} stale" | Assignment / annotation | Updates (state, detail) from (ConnectionState.STALE, f'{', '.join(stale)} stale'). | Evaluated in _ros_hop; state changes may affect later calls. | (state, detail) |
| 55 | return ConnectionHop(key="ros", label="ROS 2", state=state, detail=detail) | Return | Exits with ConnectionHop(key='ros', label='ROS 2', state=state, detail=detail). | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def _robot_hop(snap: DashboardSnapshot) -&gt; ConnectionHop: | Function definition | Binds _robot_hop with arguments snap: DashboardSnapshot . | Defines the callable during module or class initialization; body runs on invocation. | _robot_hop |
| 59 | link = snap.robot_state.link | Assignment / annotation | Updates link from snap.robot_state.link. | Evaluated in _robot_hop; state changes may affect later calls. | link |
| 60 | state = _LINK[link.state] | Assignment / annotation | Updates state from _LINK[link.state]. | Evaluated in _robot_hop; state changes may affect later calls. | state |
| 61 | low = _low_state(snap) | Assignment / annotation | Updates low from _low_state(snap). | Evaluated in _robot_hop; state changes may affect later calls. | low |
| 62 | # The robot translator reports DISCONNECTED both before any data and after | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | # data stopped; the second is STALE (Stage 01: Freshness.stale -&gt; STALE). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | if link.state == LinkState.DISCONNECTED and low is not None and low.received: | Conditional | Checks link.state == LinkState.DISCONNECTED and low is not None and low.received. | Only the matching branch executes in _robot_hop. | Branch body |
| 65 | state = ConnectionState.STALE | Assignment / annotation | Updates state from ConnectionState.STALE. | Evaluated in _robot_hop; state changes may affect later calls. | state |
| 66 | # Robot telemetry is observation, not proof that an SDK request can be | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | # published. Keep its health visible without blocking the local teleop path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | return ConnectionHop(key="robot", label="Robot", state=state, detail=link.detail, command_path=False) | Return | Exits with ConnectionHop(key='robot', label='Robot', state=state, detail=link.detail, command_path=False). | Control and any result return to the caller. | Caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def booster_evidence(snap: DashboardSnapshot) -&gt; RuntimeEvidence: | Function definition | Binds booster_evidence with arguments snap: DashboardSnapshot . | Defines the callable during module or class initialization; body runs on invocation. | booster_evidence |
| 72 | mock = snap.source == DataSource.MOCK | Assignment / annotation | Updates mock from snap.source == DataSource.MOCK. | Evaluated in booster_evidence; state changes may affect later calls. | mock |
| 73 | if mock: | Conditional | Checks mock. | Only the matching branch executes in booster_evidence. | Branch body |
| 74 | hops = [ | Assignment / annotation | Updates hops from [ConnectionHop(key='feed', label='Mock feed', state=ConnectionState.CONNECTED, detail='Simulated bridge and robot topics; ROS 2 and the robot are not used')]. | Evaluated in booster_evidence; state changes may affect later calls. | hops |
| 75 | ConnectionHop( | Function or method call | Applies ConnectionHop to the configured arguments. | Runs when booster_evidence reaches the expression. | ConnectionHop |
| 76 | key="feed", | Statement / continuation | Contributes key="feed", to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 77 | label="Mock feed", | Statement / continuation | Contributes label="Mock feed", to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 78 | state=ConnectionState.CONNECTED, | Statement / continuation | Contributes state=ConnectionState.CONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 79 | detail="Simulated bridge and robot topics; ROS 2 and the robot are not used", | Statement / continuation | Contributes detail="Simulated bridge and robot topics; ROS 2 and the robot are not used", to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 80 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 83 | hops = [_ros_hop(snap), _robot_hop(snap)] | Assignment / annotation | Updates hops from [_ros_hop(snap), _robot_hop(snap)]. | Evaluated in booster_evidence; state changes may affect later calls. | hops |
| 84 | connection = worst_connection(h.state for h in hops) | Assignment / annotation | Updates connection from worst_connection((h.state for h in hops)). | Evaluated in booster_evidence; state changes may affect later calls. | connection |
| 85 | worst = next(h for h in hops if h.state == connection) | Assignment / annotation | Updates worst from next((h for h in hops if h.state == connection)). | Evaluated in booster_evidence; state changes may affect later calls. | worst |
| 86 | ros_link = snap.connections.backend_ros.state | Assignment / annotation | Updates ros_link from snap.connections.backend_ros.state. | Evaluated in booster_evidence; state changes may affect later calls. | ros_link |
| 87 | issues = [ | Assignment / annotation | Updates issues from [RobotIssue(code=_ALERT_CODES.get(alert.subsystem, 'ROBOT_ALERT'), severity=alert.severity, message=alert.message, subsystem=alert.subsystem, retryable=alert.s…. | Evaluated in booster_evidence; state changes may affect later calls. | issues |
| 88 | RobotIssue( | Function or method call | Applies RobotIssue to the configured arguments. | Runs when booster_evidence reaches the expression. | RobotIssue |
| 89 | code=_ALERT_CODES.get(alert.subsystem, "ROBOT_ALERT"), | Function or method call | Applies _ALERT_CODES.get to alert.subsystem, 'ROBOT_ALERT'. | Runs when booster_evidence reaches the expression. | _ALERT_CODES.get |
| 90 | severity=alert.severity, | Statement / continuation | Contributes severity=alert.severity, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 91 | message=alert.message, | Statement / continuation | Contributes message=alert.message, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 92 | subsystem=alert.subsystem, | Statement / continuation | Contributes subsystem=alert.subsystem, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 93 | # Link and freshness warnings clear by themselves when data returns. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | retryable=alert.severity == Severity.WARN and alert.subsystem in {"ros", "robot"}, | Statement / continuation | Contributes retryable=alert.severity == Severity.WARN and alert.subsystem in {"ros", "robot"}, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 95 | timestamp=snap.server_time, | Statement / continuation | Contributes timestamp=snap.server_time, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 96 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | for alert in snap.alerts | Statement / continuation | Contributes for alert in snap.alerts to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 98 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | return RuntimeEvidence( | Return | Exits with RuntimeEvidence(connection=connection, detail='Mock feed: simulated robot data' if mock else f'{worst.label}: {worst.detail}', hops=hops, teleme…. | Control and any result return to the caller. | Caller |
| 100 | connection=connection, | Statement / continuation | Contributes connection=connection, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 101 | detail="Mock feed: simulated robot data" if mock else f"{worst.label}: {worst.detail}", | Statement / continuation | Contributes detail="Mock feed: simulated robot data" if mock else f"{worst.label}: {worst.detail}", to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 102 | hops=hops, | Statement / continuation | Contributes hops=hops, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 103 | telemetry=_low_state(snap), | Function or method call | Applies _low_state to snap. | Runs when booster_evidence reaches the expression. | _low_state |
| 104 | transport_initialized=None if mock else ros_link not in (LinkState.ERROR, LinkState.DISCONNECTED), | Statement / continuation | Contributes transport_initialized=None if mock else ros_link not in (LinkState.ERROR, LinkState.DISCONNECTED), to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 105 | state_reception_started=None if mock else ros_link not in (LinkState.ERROR, LinkState.DISCONNECTED), | Statement / continuation | Contributes state_reception_started=None if mock else ros_link not in (LinkState.ERROR, LinkState.DISCONNECTED), to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 106 | issues=issues, | Statement / continuation | Contributes issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 107 | extensions={ | Statement / continuation | Contributes extensions={ to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 108 | # Existing Booster subsystem health (Overview tiles), unchanged. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | "subsystems": [h.model_dump(mode="json") for h in snap.health], | Function or method call | Applies h.model_dump to the configured arguments. | Runs when booster_evidence reaches the expression. | h.model_dump |
| 110 | "application_state": snap.robot.application_state.value, | Statement / continuation | Contributes "application_state": snap.robot.application_state.value, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 111 | "execution": snap.robot.execution.value, | Statement / continuation | Contributes "execution": snap.robot.execution.value, to the surrounding expression, declaration or configuration. | Interpreted in booster_evidence; effects depend on adjacent lines. | Enclosing construct |
| 112 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-c4b402bfd10788"></a>

#### 10.294 Booster_T2/dashboard/backend/app/robots/booster_t2/feed.py

- Package and format — · python · dashboard Python service. 43 lines.
- Role Interface between the API layer and whatever produces telemetry..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](part_039.md#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/subtitle_log.py](part_039.md#f-4e5df9dffb2237).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/booster_t2/teleop_service.py](part_039.md#f-bc0c236ff9ecd0).
- Definitions TelemetryFeed L22, start L31, stop L33, backend_ros_link L35, ros_robot_link L37, publish_cmd_vel L39, publish_deadman L41, publish_execute_request L43.

**Original source with line numbers**

```python
    1  """Interface between the API layer and whatever produces telemetry.
    2  
    3  Two implementations exist:
    4  
    5  * ``RosManager`` (app.robots.booster_t2.ros.ros_manager): real ROS 2 topics via rclpy.
    6  * ``MockFeed`` (app.robots.booster_t2.mock_feed): simulated bridge output, no ROS.
    7  
    8  Both write raw bridge JSON into a ``TopicCache`` so the translation path is
    9  identical in mock and ROS mode. Route handlers only ever see this protocol.
   10  """
   11  
   12  from __future__ import annotations
   13  
   14  from typing import Protocol
   15  
   16  from app.models.robots import RobotId
   17  from app.models.status import DataSource, Link
   18  from app.robots.booster_t2.ros.topic_cache import TopicCache
   19  from app.robots.booster_t2.subtitle_log import SubtitleLog
   20  
   21  
   22  class TelemetryFeed(Protocol):
   23      source: DataSource
   24      # The robot this feed's data and command topics belong to (Stage 05).
   25      # Every robot-specific payload built from the feed carries it.
   26      robot_id: RobotId
   27      cache: TopicCache
   28      # Robot AI conversation (rt/ai_subtitle), read-only.
   29      subtitles: SubtitleLog
   30  
   31      async def start(self) -> None: ...
   32  
   33      async def stop(self) -> None: ...
   34  
   35      def backend_ros_link(self) -> Link: ...
   36  
   37      def ros_robot_link(self) -> Link: ...
   38  
   39      def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -> None: ...
   40  
   41      def publish_deadman(self, held: bool) -> None: ...
   42  
   43      def publish_execute_request(self, requested: bool) -> None: ...
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Interface between the API layer and whatever produces telemetry. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Two implementations exist: | Statement / continuation | Contributes Two implementations exist: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * ``RosManager`` (app.robots.booster_t2.ros.ros_manager): real ROS 2 topics via rclpy. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * ``MockFeed`` (app.robots.booster_t2.mock_feed): simulated bridge output, no ROS. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | Both write raw bridge JSON into a ``TopicCache`` so the translation path is | Statement / continuation | Contributes Both write raw bridge JSON into a ``TopicCache`` so the translation path is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | identical in mock and ROS mode. Route handlers only ever see this protocol. | Statement / continuation | Contributes identical in mock and ROS mode. Route handlers only ever see this protocol. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from typing import Protocol | Python import | from typing import Protocol | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.models.robots import RobotId | Python import | from app.models.robots import RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.models.status import DataSource, Link | Python import | from app.models.status import DataSource, Link | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.booster_t2.ros.topic_cache import TopicCache | Python import | from app.robots.booster_t2.ros.topic_cache import TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.booster_t2.subtitle_log import SubtitleLog | Python import | from app.robots.booster_t2.subtitle_log import SubtitleLog | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | class TelemetryFeed(Protocol): | Class definition | Binds TelemetryFeed with bases Protocol. | Class body is evaluated when the definition is reached. | TelemetryFeed |
| 23 | source: DataSource | Assignment / annotation | Updates source from (annotation only). | Evaluated in TelemetryFeed; state changes may affect later calls. | source |
| 24 | # The robot this feed's data and command topics belong to (Stage 05). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | # Every robot-specific payload built from the feed carries it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | robot_id: RobotId | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in TelemetryFeed; state changes may affect later calls. | robot_id |
| 27 | cache: TopicCache | Assignment / annotation | Updates cache from (annotation only). | Evaluated in TelemetryFeed; state changes may affect later calls. | cache |
| 28 | # Robot AI conversation (rt/ai_subtitle), read-only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | subtitles: SubtitleLog | Assignment / annotation | Updates subtitles from (annotation only). | Evaluated in TelemetryFeed; state changes may affect later calls. | subtitles |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | async def start(self) -&gt; None: ... | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | async def stop(self) -&gt; None: ... | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def backend_ros_link(self) -&gt; Link: ... | Function definition | Binds backend_ros_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | backend_ros_link |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def ros_robot_link(self) -&gt; Link: ... | Function definition | Binds ros_robot_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | ros_robot_link |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -&gt; None: ... | Function definition | Binds publish_cmd_vel with arguments self, vx: float, vy: float, vyaw: float . | Defines the callable during module or class initialization; body runs on invocation. | publish_cmd_vel |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def publish_deadman(self, held: bool) -&gt; None: ... | Function definition | Binds publish_deadman with arguments self, held: bool . | Defines the callable during module or class initialization; body runs on invocation. | publish_deadman |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def publish_execute_request(self, requested: bool) -&gt; None: ... | Function definition | Binds publish_execute_request with arguments self, requested: bool . | Defines the callable during module or class initialization; body runs on invocation. | publish_execute_request |

<a id="f-24a7eb9c303fa0"></a>

#### 10.295 Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py

- Package and format — · python · dashboard Python service. 156 lines.
- Role Booster T2 manipulation in the common model (Stage 27)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60).
- Definitions _action L67, _arms L81, booster_manipulation_snapshot L100.

**Original source with line numbers**

```python
    1  """Booster T2 manipulation in the common model (Stage 27).
    2  
    3  Built from what the dashboard already has for the T2, nothing new:
    4  
    5  * actions: the end-effector entries of the Booster SDK motion catalog
    6    (``motion_catalog``: gripper, dexterous hand, arm Cartesian / custom
    7    control), with the modes the Booster motion path offers. Hand and gripper
    8    actions are not approved in the Booster action port, so they are dry-run
    9    validation only; arm Cartesian motion is not supported on T2 (SDK 1.7.3)
   10    and upper-body custom control is excluded by project policy. No action is
   11    added here.
   12  * arm state: the arm joints of the Booster sensor snapshot (Stage 23, the
   13    T2 joint layout's "Left Arm" / "Right Arm" groups); no layout, no arms.
   14  * hand / gripper state and manipulation activity: not published to the
   15    dashboard (``rt/booster_hand_data`` is not bridged to ROS 2).
   16  
   17  Requests go through the Booster motion path (``MotionService``) unchanged.
   18  """
   19  
   20  from __future__ import annotations
   21  
   22  import time
   23  from typing import Optional
   24  
   25  from app.models.manipulation import (
   26      ActionKind,
   27      ActivitySection,
   28      ArmSection,
   29      ArmValues,
   30      Effector,
   31      HandSection,
   32      ManipulationAction,
   33      ManipulationCommand,
   34      ManipulationIssue,
   35      ManipulationSnapshot,
   36  )
   37  from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionMode
   38  from app.models.perception import PerceptionSnapshot
   39  from app.models.robots import CapabilitySupport
   40  from app.models.sensors import SensorSnapshot, SensorState
   41  from app.models.status import CapabilityState
   42  from app.robots.manipulation import manip_section, manipulation_capability, targets_from_perception
   43  
   44  BOOSTER_T2_ID = "booster_t2"
   45  
   46  # Motion catalog categories that are manipulation on T2.
   47  MANIPULATION_CATEGORIES = ("gripper", "dexterous_hand", "arms")
   48  # Booster catalog id -> (kind, effector); side comes from the id suffix.
   49  _KINDS: dict[str, tuple[ActionKind, Effector]] = {
   50      "gripper_open": ("open", "gripper"),
   51      "gripper_close": ("close", "gripper"),
   52      "hand_open": ("open", "dexterous_hand"),
   53      "hand_close": ("close", "dexterous_hand"),
   54      "hand_grasp": ("grasp", "dexterous_hand"),
   55      "hand_ee_move": ("cartesian", "arm"),
   56      "dual_hand_ee_move": ("cartesian", "arm"),
   57      "hand_ee_stop": ("stop", "arm"),
   58      "upper_body_custom": ("custom", "arm"),
   59  }
   60  # States in which an action may be requested (the motion catalog lists unsupported ones too).
   61  _REQUESTABLE = (CapabilityState.DRY_RUN, CapabilityState.AVAILABLE, CapabilityState.TEST_LATER)
   62  SIDES = (("left", "Left Arm"), ("right", "Right Arm"))
   63  HAND_REASON = "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard"
   64  ACTIVITY_REASON = "The Booster ROS 2 interface reports no manipulation task state"
   65  
   66  
   67  def _action(a: MotionActionModel, reachable: bool) -> ManipulationAction:
   68      side = next((s for s in ("left", "right") if a.id.endswith(f"_{s}")), None)
   69      base = a.id[: -len(side) - 1] if side else a.id
   70      kind, effector = _KINDS.get(base, ("other", "arm" if a.category == "arms" else "hand"))
   71      requestable = reachable and a.availability in _REQUESTABLE
   72      return ManipulationAction(
   73          id=a.id, label=a.label, kind=kind, effector=effector, side=side, group=a.group, description=a.description,
   74          availability=a.availability, availability_detail=a.availability_detail,
   75          modes=[m for m in a.modes if m != MotionMode.PHYSICAL] if requestable else [],
   76          mode_detail=a.mode_detail, param=a.param, requirement=a.requirement, hazard=a.hazard, protected=a.protected,
   77          extensions=a.extensions,
   78      )
   79  
   80  
   81  def _arms(sensors: SensorSnapshot) -> tuple[list[ArmSection], str]:
   82      joints = sensors.joints
   83      if not joints.available or joints.values is None:
   84          return [manip_section(ArmSection, f"arm:{side}", label, joints.state, side=side, freshness=joints.freshness,
   85                                source=joints.source, origin=joints.origin, reason=joints.reason or "No joint data")
   86                  for side, label in SIDES], ""
   87      if joints.values.layout is None:
   88          return [], "Joint layout not recognised: arm joints cannot be told apart (joints are on the Sensors page)"
   89      sections = []
   90      for side, label in SIDES:
   91          arm = [j for j in joints.values.joints if j.group == label]
   92          sections.append(manip_section(
   93              ArmSection, f"arm:{side}", label, joints.state if arm else SensorState.NO_DATA,
   94              values=ArmValues(side=side, joints=arm) if arm else None, side=side, freshness=joints.freshness,
   95              source=joints.source, origin=joints.origin, reason=joints.reason if arm else f"No {label.lower()} joints in the layout",
   96          ))
   97      return sections, ""
   98  
   99  
  100  def booster_manipulation_snapshot(
  101      sensors: SensorSnapshot,
  102      catalog: Optional[MotionCatalogResponse],
  103      support: CapabilitySupport,
  104      perception: Optional[PerceptionSnapshot],
  105  ) -> ManipulationSnapshot:
  106      """``catalog`` None = the Booster motion path is not attached in this backend (no requests)."""
  107      if sensors.robot_id != BOOSTER_T2_ID or (catalog is not None and catalog.robot_id != BOOSTER_T2_ID):
  108          raise ValueError("Booster manipulation mapping got another robot's data")
  109      reachable = catalog is not None
  110      capability = manipulation_capability(support, reachable)
  111      entries = [a for a in catalog.actions if a.category in MANIPULATION_CATEGORIES] if catalog is not None else []
  112      usable = capability in ("available", "test_later")
  113      actions = [_action(a, usable) for a in entries]
  114      modes = sorted({m for a in actions for m in a.modes}, key=list(MotionMode).index)
  115      arms, arms_reason = _arms(sensors)
  116      targets, dependency = targets_from_perception(perception)
  117  
  118      if not reachable:
  119          detail = "The Booster motion path is not attached in this backend: no manipulation requests"
  120      elif modes:
  121          detail = "Booster SDK end-effector actions through the Booster motion path: " + ", ".join(m.value for m in modes)
  122      else:
  123          detail = "No Booster end-effector action can be requested now"
  124      issues = [
  125          ManipulationIssue(code="end_effector_unverified", severity="info",
  126                            message="Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard"),
  127          ManipulationIssue(code="hand_state_not_reported", severity="info", message=HAND_REASON),
  128      ]
  129      if reachable and MotionMode.SIMULATE not in modes:
  130          issues.append(ManipulationIssue(
  131              code="no_simulation", severity="info",
  132              message="Simulation is not offered: hand and gripper actions are not approved in the Booster action port",
  133          ))
  134      if not dependency.available:
  135          issues.append(ManipulationIssue(code="no_object_source", severity="info", message=f"No object targets: {targets.reason}"))
  136      return ManipulationSnapshot(
  137          robot_id=BOOSTER_T2_ID,
  138          server_time=time.time() * 1000.0,
  139          capability=capability,
  140          supported=capability in ("available", "test_later", "unavailable"),
  141          available=usable,
  142          origin=sensors.origin,
  143          reason=detail,
  144          execution=catalog.execution if catalog is not None else None,
  145          arms=arms,
  146          arms_reason=arms_reason,
  147          hands=[manip_section(HandSection, f"hand:{side}", f"{label.split()[0]} hand / gripper", SensorState.NOT_REPORTED,
  148                               side=side, reason=HAND_REASON) for side, label in SIDES],
  149          activity=manip_section(ActivitySection, "activity", "Manipulation activity", SensorState.NOT_REPORTED, reason=ACTIVITY_REASON),
  150          targets=targets,
  151          perception=dependency,
  152          actions=actions,
  153          actions_reason="" if actions else "The Booster motion path is not attached in this backend",
  154          commands=ManipulationCommand(supported=bool(modes), modes=modes, detail=detail),
  155          issues=issues,
  156      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 manipulation in the common model (Stage 27). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Built from what the dashboard already has for the T2, nothing new: | Statement / continuation | Contributes Built from what the dashboard already has for the T2, nothing new: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * actions: the end-effector entries of the Booster SDK motion catalog | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | (``motion_catalog``: gripper, dexterous hand, arm Cartesian / custom | Statement / continuation | Contributes (``motion_catalog``: gripper, dexterous hand, arm Cartesian / custom to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | control), with the modes the Booster motion path offers. Hand and gripper | Statement / continuation | Contributes control), with the modes the Booster motion path offers. Hand and gripper to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | actions are not approved in the Booster action port, so they are dry-run | Statement / continuation | Contributes actions are not approved in the Booster action port, so they are dry-run to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | validation only; arm Cartesian motion is not supported on T2 (SDK 1.7.3) | Statement / continuation | Contributes validation only; arm Cartesian motion is not supported on T2 (SDK 1.7.3) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | and upper-body custom control is excluded by project policy. No action is | Statement / continuation | Contributes and upper-body custom control is excluded by project policy. No action is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | added here. | Statement / continuation | Contributes added here. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * arm state: the arm joints of the Booster sensor snapshot (Stage 23, the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | T2 joint layout's "Left Arm" / "Right Arm" groups); no layout, no arms. | Statement / continuation | Contributes T2 joint layout's "Left Arm" / "Right Arm" groups); no layout, no arms. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | * hand / gripper state and manipulation activity: not published to the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | dashboard (``rt/booster_hand_data`` is not bridged to ROS 2). | Statement / continuation | Contributes dashboard (``rt/booster_hand_data`` is not bridged to ROS 2). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | Requests go through the Booster motion path (``MotionService``) unchanged. | Statement / continuation | Contributes Requests go through the Booster motion path (``MotionService``) unchanged. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.manipulation import ( | Python import | from app.models.manipulation import ActionKind, ActivitySection, ArmSection, ArmValues, Effector, HandSection, ManipulationAction, ManipulationCommand, ManipulationIssue, Man… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | ActionKind, | Statement / continuation | Contributes ActionKind, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | ActivitySection, | Statement / continuation | Contributes ActivitySection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ArmSection, | Statement / continuation | Contributes ArmSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ArmValues, | Statement / continuation | Contributes ArmValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | Effector, | Statement / continuation | Contributes Effector, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | HandSection, | Statement / continuation | Contributes HandSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ManipulationAction, | Statement / continuation | Contributes ManipulationAction, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ManipulationCommand, | Statement / continuation | Contributes ManipulationCommand, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | ManipulationIssue, | Statement / continuation | Contributes ManipulationIssue, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ManipulationSnapshot, | Statement / continuation | Contributes ManipulationSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionMode | Python import | from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from app.models.robots import CapabilitySupport | Python import | from app.models.robots import CapabilitySupport | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from app.models.sensors import SensorSnapshot, SensorState | Python import | from app.models.sensors import SensorSnapshot, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from app.models.status import CapabilityState | Python import | from app.models.status import CapabilityState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | from app.robots.manipulation import manip_section, manipulation_capability, targets_from_perception | Python import | from app.robots.manipulation import manip_section, manipulation_capability, targets_from_perception | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | BOOSTER_T2_ID = "booster_t2" | Assignment / annotation | Updates BOOSTER_T2_ID from 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_T2_ID |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | # Motion catalog categories that are manipulation on T2. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | MANIPULATION_CATEGORIES = ("gripper", "dexterous_hand", "arms") | Assignment / annotation | Updates MANIPULATION_CATEGORIES from ('gripper', 'dexterous_hand', 'arms'). | Evaluated in module / file scope; state changes may affect later calls. | MANIPULATION_CATEGORIES |
| 48 | # Booster catalog id -&gt; (kind, effector); side comes from the id suffix. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | _KINDS: dict[str, tuple[ActionKind, Effector]] = { | Assignment / annotation | Updates _KINDS from {'gripper_open': ('open', 'gripper'), 'gripper_close': ('close', 'gripper'), 'hand_open': ('open', 'dexterous_hand'), 'hand_close': ('close', 'dexterous_hand')…. | Evaluated in module / file scope; state changes may affect later calls. | _KINDS |
| 50 | "gripper_open": ("open", "gripper"), | Statement / continuation | Contributes "gripper_open": ("open", "gripper"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "gripper_close": ("close", "gripper"), | Statement / continuation | Contributes "gripper_close": ("close", "gripper"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "hand_open": ("open", "dexterous_hand"), | Statement / continuation | Contributes "hand_open": ("open", "dexterous_hand"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "hand_close": ("close", "dexterous_hand"), | Statement / continuation | Contributes "hand_close": ("close", "dexterous_hand"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | "hand_grasp": ("grasp", "dexterous_hand"), | Statement / continuation | Contributes "hand_grasp": ("grasp", "dexterous_hand"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "hand_ee_move": ("cartesian", "arm"), | Statement / continuation | Contributes "hand_ee_move": ("cartesian", "arm"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "dual_hand_ee_move": ("cartesian", "arm"), | Statement / continuation | Contributes "dual_hand_ee_move": ("cartesian", "arm"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "hand_ee_stop": ("stop", "arm"), | Statement / continuation | Contributes "hand_ee_stop": ("stop", "arm"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "upper_body_custom": ("custom", "arm"), | Statement / continuation | Contributes "upper_body_custom": ("custom", "arm"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | # States in which an action may be requested (the motion catalog lists unsupported ones too). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | _REQUESTABLE = (CapabilityState.DRY_RUN, CapabilityState.AVAILABLE, CapabilityState.TEST_LATER) | Assignment / annotation | Updates _REQUESTABLE from (CapabilityState.DRY_RUN, CapabilityState.AVAILABLE, CapabilityState.TEST_LATER). | Evaluated in module / file scope; state changes may affect later calls. | _REQUESTABLE |
| 62 | SIDES = (("left", "Left Arm"), ("right", "Right Arm")) | Assignment / annotation | Updates SIDES from (('left', 'Left Arm'), ('right', 'Right Arm')). | Evaluated in module / file scope; state changes may affect later calls. | SIDES |
| 63 | HAND_REASON = "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard" | Assignment / annotation | Updates HAND_REASON from 'Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard'. | Evaluated in module / file scope; state changes may affect later calls. | HAND_REASON |
| 64 | ACTIVITY_REASON = "The Booster ROS 2 interface reports no manipulation task state" | Assignment / annotation | Updates ACTIVITY_REASON from 'The Booster ROS 2 interface reports no manipulation task state'. | Evaluated in module / file scope; state changes may affect later calls. | ACTIVITY_REASON |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def _action(a: MotionActionModel, reachable: bool) -&gt; ManipulationAction: | Function definition | Binds _action with arguments a: MotionActionModel, reachable: bool . | Defines the callable during module or class initialization; body runs on invocation. | _action |
| 68 | side = next((s for s in ("left", "right") if a.id.endswith(f"_{s}")), None) | Assignment / annotation | Updates side from next((s for s in ('left', 'right') if a.id.endswith(f'_{s}')), None). | Evaluated in _action; state changes may affect later calls. | side |
| 69 | base = a.id[: -len(side) - 1] if side else a.id | Assignment / annotation | Updates base from a.id[:-len(side) - 1] if side else a.id. | Evaluated in _action; state changes may affect later calls. | base |
| 70 | kind, effector = _KINDS.get(base, ("other", "arm" if a.category == "arms" else "hand")) | Assignment / annotation | Updates (kind, effector) from _KINDS.get(base, ('other', 'arm' if a.category == 'arms' else 'hand')). | Evaluated in _action; state changes may affect later calls. | (kind, effector) |
| 71 | requestable = reachable and a.availability in _REQUESTABLE | Assignment / annotation | Updates requestable from reachable and a.availability in _REQUESTABLE. | Evaluated in _action; state changes may affect later calls. | requestable |
| 72 | return ManipulationAction( | Return | Exits with ManipulationAction(id=a.id, label=a.label, kind=kind, effector=effector, side=side, group=a.group, description=a.description, availability=a.ava…. | Control and any result return to the caller. | Caller |
| 73 | id=a.id, label=a.label, kind=kind, effector=effector, side=side, group=a.group, description=a.description, | Statement / continuation | Contributes id=a.id, label=a.label, kind=kind, effector=effector, side=side, group=a.group, description=a.description, to the surrounding expression, declaration or configuration. | Interpreted in _action; effects depend on adjacent lines. | Enclosing construct |
| 74 | availability=a.availability, availability_detail=a.availability_detail, | Statement / continuation | Contributes availability=a.availability, availability_detail=a.availability_detail, to the surrounding expression, declaration or configuration. | Interpreted in _action; effects depend on adjacent lines. | Enclosing construct |
| 75 | modes=[m for m in a.modes if m != MotionMode.PHYSICAL] if requestable else [], | Statement / continuation | Contributes modes=[m for m in a.modes if m != MotionMode.PHYSICAL] if requestable else [], to the surrounding expression, declaration or configuration. | Interpreted in _action; effects depend on adjacent lines. | Enclosing construct |
| 76 | mode_detail=a.mode_detail, param=a.param, requirement=a.requirement, hazard=a.hazard, protected=a.protected, | Statement / continuation | Contributes mode_detail=a.mode_detail, param=a.param, requirement=a.requirement, hazard=a.hazard, protected=a.protected, to the surrounding expression, declaration or configuration. | Interpreted in _action; effects depend on adjacent lines. | Enclosing construct |
| 77 | extensions=a.extensions, | Statement / continuation | Contributes extensions=a.extensions, to the surrounding expression, declaration or configuration. | Interpreted in _action; effects depend on adjacent lines. | Enclosing construct |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def _arms(sensors: SensorSnapshot) -&gt; tuple[list[ArmSection], str]: | Function definition | Binds _arms with arguments sensors: SensorSnapshot . | Defines the callable during module or class initialization; body runs on invocation. | _arms |
| 82 | joints = sensors.joints | Assignment / annotation | Updates joints from sensors.joints. | Evaluated in _arms; state changes may affect later calls. | joints |
| 83 | if not joints.available or joints.values is None: | Conditional | Checks not joints.available or joints.values is None. | Only the matching branch executes in _arms. | Branch body |
| 84 | return [manip_section(ArmSection, f"arm:{side}", label, joints.state, side=side, freshness=joints.freshness, | Return | Exits with ([manip_section(ArmSection, f'arm:{side}', label, joints.state, side=side, freshness=joints.freshness, source=joints.source, origin=joints.origi…. | Control and any result return to the caller. | Caller |
| 85 | source=joints.source, origin=joints.origin, reason=joints.reason or "No joint data") | Statement / continuation | Contributes source=joints.source, origin=joints.origin, reason=joints.reason or "No joint data") to the surrounding expression, declaration or configuration. | Interpreted in _arms; effects depend on adjacent lines. | Enclosing construct |
| 86 | for side, label in SIDES], "" | Statement / continuation | Contributes for side, label in SIDES], "" to the surrounding expression, declaration or configuration. | Interpreted in _arms; effects depend on adjacent lines. | Enclosing construct |
| 87 | if joints.values.layout is None: | Conditional | Checks joints.values.layout is None. | Only the matching branch executes in _arms. | Branch body |
| 88 | return [], "Joint layout not recognised: arm joints cannot be told apart (joints are on the Sensors page)" | Return | Exits with ([], 'Joint layout not recognised: arm joints cannot be told apart (joints are on the Sensors page)'). | Control and any result return to the caller. | Caller |
| 89 | sections = [] | Assignment / annotation | Updates sections from []. | Evaluated in _arms; state changes may affect later calls. | sections |
| 90 | for side, label in SIDES: | Iteration | Binds (side, label) for members of SIDES. | Repeats the enclosed operations in _arms. | Loop body |
| 91 | arm = [j for j in joints.values.joints if j.group == label] | Assignment / annotation | Updates arm from [j for j in joints.values.joints if j.group == label]. | Evaluated in _arms; state changes may affect later calls. | arm |
| 92 | sections.append(manip_section( | Function or method call | Applies sections.append to manip_section(ArmSection, f'arm:{side}', label, joints.state if arm else SensorState.NO_DATA, values=ArmValues(side=side, joints=arm) if arm els…. | Runs when _arms reaches the expression. | sections.append |
| 93 | ArmSection, f"arm:{side}", label, joints.state if arm else SensorState.NO_DATA, | Statement / continuation | Contributes ArmSection, f"arm:{side}", label, joints.state if arm else SensorState.NO_DATA, to the surrounding expression, declaration or configuration. | Interpreted in _arms; effects depend on adjacent lines. | Enclosing construct |
| 94 | values=ArmValues(side=side, joints=arm) if arm else None, side=side, freshness=joints.freshness, | Function or method call | Applies ArmValues to the configured arguments. | Runs when _arms reaches the expression. | ArmValues |
| 95 | source=joints.source, origin=joints.origin, reason=joints.reason if arm else f"No {label.lower()} joints in the layout", | Function or method call | Applies label.lower to the configured arguments. | Runs when _arms reaches the expression. | label.lower |
| 96 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in _arms; effects depend on adjacent lines. | Enclosing construct |
| 97 | return sections, "" | Return | Exits with (sections, ''). | Control and any result return to the caller. | Caller |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | def booster_manipulation_snapshot( | Function definition | Binds booster_manipulation_snapshot with arguments sensors: SensorSnapshot, catalog: Optional[MotionCatalogResponse], support: CapabilitySupport, perception: Optional[PerceptionSna… . | Defines the callable during module or class initialization; body runs on invocation. | booster_manipulation_snapshot |
| 101 | sensors: SensorSnapshot, | Statement / continuation | Contributes sensors: SensorSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 102 | catalog: Optional[MotionCatalogResponse], | Statement / continuation | Contributes catalog: Optional[MotionCatalogResponse], to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 103 | support: CapabilitySupport, | Statement / continuation | Contributes support: CapabilitySupport, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 104 | perception: Optional[PerceptionSnapshot], | Statement / continuation | Contributes perception: Optional[PerceptionSnapshot], to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 105 | ) -&gt; ManipulationSnapshot: | Statement / continuation | Contributes ) -&gt; ManipulationSnapshot: to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 106 | """``catalog`` None = the Booster motion path is not attached in this backend (no requests).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 107 | if sensors.robot_id != BOOSTER_T2_ID or (catalog is not None and catalog.robot_id != BOOSTER_T2_ID): | Conditional | Checks sensors.robot_id != BOOSTER_T2_ID or (catalog is not None and catalog.robot_id != BOOSTER_T2_ID). | Only the matching branch executes in booster_manipulation_snapshot. | Branch body |
| 108 | raise ValueError("Booster manipulation mapping got another robot's data") | Exception | Raises ValueError("Booster manipulation mapping got another robot's data"). | Unwinds until a compatible handler catches it. | Exception handlers |
| 109 | reachable = catalog is not None | Assignment / annotation | Updates reachable from catalog is not None. | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | reachable |
| 110 | capability = manipulation_capability(support, reachable) | Assignment / annotation | Updates capability from manipulation_capability(support, reachable). | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | capability |
| 111 | entries = [a for a in catalog.actions if a.category in MANIPULATION_CATEGORIES] if catalog is not None else [] | Assignment / annotation | Updates entries from [a for a in catalog.actions if a.category in MANIPULATION_CATEGORIES] if catalog is not None else []. | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | entries |
| 112 | usable = capability in ("available", "test_later") | Assignment / annotation | Updates usable from capability in ('available', 'test_later'). | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | usable |
| 113 | actions = [_action(a, usable) for a in entries] | Assignment / annotation | Updates actions from [_action(a, usable) for a in entries]. | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | actions |
| 114 | modes = sorted({m for a in actions for m in a.modes}, key=list(MotionMode).index) | Assignment / annotation | Updates modes from sorted({m for a in actions for m in a.modes}, key=list(MotionMode).index). | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | modes |
| 115 | arms, arms_reason = _arms(sensors) | Assignment / annotation | Updates (arms, arms_reason) from _arms(sensors). | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | (arms, arms_reason) |
| 116 | targets, dependency = targets_from_perception(perception) | Assignment / annotation | Updates (targets, dependency) from targets_from_perception(perception). | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | (targets, dependency) |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | if not reachable: | Conditional | Checks not reachable. | Only the matching branch executes in booster_manipulation_snapshot. | Branch body |
| 119 | detail = "The Booster motion path is not attached in this backend: no manipulation requests" | Assignment / annotation | Updates detail from 'The Booster motion path is not attached in this backend: no manipulation requests'. | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | detail |
| 120 | elif modes: | Conditional | Checks modes. | Only the matching branch executes in booster_manipulation_snapshot. | Branch body |
| 121 | detail = "Booster SDK end-effector actions through the Booster motion path: " + ", ".join(m.value for m in modes) | Assignment / annotation | Updates detail from 'Booster SDK end-effector actions through the Booster motion path: ' + ', '.join((m.value for m in modes)). | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | detail |
| 122 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 123 | detail = "No Booster end-effector action can be requested now" | Assignment / annotation | Updates detail from 'No Booster end-effector action can be requested now'. | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | detail |
| 124 | issues = [ | Assignment / annotation | Updates issues from [ManipulationIssue(code='end_effector_unverified', severity='info', message='Which end effector is installed (gripper or dexterous hand) is not verified by the…. | Evaluated in booster_manipulation_snapshot; state changes may affect later calls. | issues |
| 125 | ManipulationIssue(code="end_effector_unverified", severity="info", | Function or method call | Applies ManipulationIssue to the configured arguments. | Runs when booster_manipulation_snapshot reaches the expression. | ManipulationIssue |
| 126 | message="Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard"), | Statement / continuation | Contributes message="Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard"), to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 127 | ManipulationIssue(code="hand_state_not_reported", severity="info", message=HAND_REASON), | Function or method call | Applies ManipulationIssue to the configured arguments. | Runs when booster_manipulation_snapshot reaches the expression. | ManipulationIssue |
| 128 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | if reachable and MotionMode.SIMULATE not in modes: | Conditional | Checks reachable and MotionMode.SIMULATE not in modes. | Only the matching branch executes in booster_manipulation_snapshot. | Branch body |
| 130 | issues.append(ManipulationIssue( | Function or method call | Applies issues.append to ManipulationIssue(code='no_simulation', severity='info', message='Simulation is not offered: hand and gripper actions are not approved in the Bo…. | Runs when booster_manipulation_snapshot reaches the expression. | issues.append |
| 131 | code="no_simulation", severity="info", | Statement / continuation | Contributes code="no_simulation", severity="info", to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 132 | message="Simulation is not offered: hand and gripper actions are not approved in the Booster action port", | Statement / continuation | Contributes message="Simulation is not offered: hand and gripper actions are not approved in the Booster action port", to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 133 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 134 | if not dependency.available: | Conditional | Checks not dependency.available. | Only the matching branch executes in booster_manipulation_snapshot. | Branch body |
| 135 | issues.append(ManipulationIssue(code="no_object_source", severity="info", message=f"No object targets: {targets.reason}")) | Function or method call | Applies issues.append to ManipulationIssue(code='no_object_source', severity='info', message=f'No object targets: {targets.reason}'). | Runs when booster_manipulation_snapshot reaches the expression. | issues.append |
| 136 | return ManipulationSnapshot( | Return | Exits with ManipulationSnapshot(robot_id=BOOSTER_T2_ID, server_time=time.time() * 1000.0, capability=capability, supported=capability in ('available', 'tes…. | Control and any result return to the caller. | Caller |
| 137 | robot_id=BOOSTER_T2_ID, | Statement / continuation | Contributes robot_id=BOOSTER_T2_ID, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 138 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when booster_manipulation_snapshot reaches the expression. | time.time |
| 139 | capability=capability, | Statement / continuation | Contributes capability=capability, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 140 | supported=capability in ("available", "test_later", "unavailable"), | Statement / continuation | Contributes supported=capability in ("available", "test_later", "unavailable"), to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 141 | available=usable, | Statement / continuation | Contributes available=usable, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 142 | origin=sensors.origin, | Statement / continuation | Contributes origin=sensors.origin, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 143 | reason=detail, | Statement / continuation | Contributes reason=detail, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 144 | execution=catalog.execution if catalog is not None else None, | Statement / continuation | Contributes execution=catalog.execution if catalog is not None else None, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 145 | arms=arms, | Statement / continuation | Contributes arms=arms, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 146 | arms_reason=arms_reason, | Statement / continuation | Contributes arms_reason=arms_reason, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 147 | hands=[manip_section(HandSection, f"hand:{side}", f"{label.split()[0]} hand / gripper", SensorState.NOT_REPORTED, | Function or method call | Applies manip_section to HandSection, f'hand:{side}', f'{label.split()[0]} hand / gripper', SensorState.NOT_REPORTED. | Runs when booster_manipulation_snapshot reaches the expression. | manip_section |
| 148 | side=side, reason=HAND_REASON) for side, label in SIDES], | Statement / continuation | Contributes side=side, reason=HAND_REASON) for side, label in SIDES], to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 149 | activity=manip_section(ActivitySection, "activity", "Manipulation activity", SensorState.NOT_REPORTED, reason=ACTIVITY_REASON), | Function or method call | Applies manip_section to ActivitySection, 'activity', 'Manipulation activity', SensorState.NOT_REPORTED. | Runs when booster_manipulation_snapshot reaches the expression. | manip_section |
| 150 | targets=targets, | Statement / continuation | Contributes targets=targets, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 151 | perception=dependency, | Statement / continuation | Contributes perception=dependency, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 152 | actions=actions, | Statement / continuation | Contributes actions=actions, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 153 | actions_reason="" if actions else "The Booster motion path is not attached in this backend", | Statement / continuation | Contributes actions_reason="" if actions else "The Booster motion path is not attached in this backend", to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 154 | commands=ManipulationCommand(supported=bool(modes), modes=modes, detail=detail), | Function or method call | Applies ManipulationCommand to the configured arguments. | Runs when booster_manipulation_snapshot reaches the expression. | ManipulationCommand |
| 155 | issues=issues, | Statement / continuation | Contributes issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in booster_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 156 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-80c9480cc9dcd6"></a>

#### 10.296 Booster_T2/dashboard/backend/app/robots/booster_t2/mock_feed.py

- Package and format — · python · dashboard Python service. 379 lines.
- Role Mock telemetry feed for development without ROS 2 or the robot..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](part_039.md#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/subtitle_log.py](part_039.md#f-4e5df9dffb2237).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/tests/test_api.py](part_045.md#f-c341c5e24800af), [Booster_T2/dashboard/backend/tests/test_mock_core.py](part_047.md#f-ad20a077f638cc).
- Definitions MockTeleopCore L44, MockFeed L139, __init__ L45, _stop L54, set_deadman L68, set_execute_requested L73, accept L77, evaluate_watchdog L129, __init__ L144, start L162, stop L169, _run L175, tick L180, backend_ros_link L197, ros_robot_link L200, publish_cmd_vel L205, publish_deadman L210, publish_execute_request L215, _mark_manual L222, _manual_active L226, _publish_bridge L229, _publish_robot L251, _publish_chat L309, _publish_teleop L322, _enter L325, _drive_demo L332, _send_wave L374.

**Original source with line numbers**

```python
    1  """Mock telemetry feed for development without ROS 2 or the robot.
    2  
    3  The feed produces the *same raw JSON* the Section 34 bridge and Section 35
    4  teleop node publish, and writes it into a TopicCache, so the real translation
    5  code path is exercised. Every snapshot built from it carries
    6  ``source = MOCK`` and the UI shows a MOCK badge; nothing here can move a
    7  robot because nothing here is connected to one.
    8  
    9  ``MockTeleopCore`` mirrors the decision rules of
   10  ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp so the UI sees
   11  realistic state transitions. It is a simulation, not a controller.
   12  """
   13  
   14  from __future__ import annotations
   15  
   16  import asyncio
   17  import contextlib
   18  import json
   19  import math
   20  import time
   21  from typing import Any, Optional
   22  
   23  from app.config.settings import Settings
   24  from app.models.status import DataSource, Link, LinkState
   25  from app.robots.booster_t2.ros.topic_cache import TopicCache
   26  from app.robots.booster_t2.subtitle_log import ROBOT_USER_ID, SubtitleLog
   27  from app.robots.booster_t2.adapter import BOOSTER_T2_ID
   28  
   29  MOCK_BACKEND_NAME = "MOCK-dashboard-feed"
   30  MOCK_JOINTS = 29  # T2 layout in the SDK (kJointCnt7DofArm)
   31  TICK_S = 0.1
   32  BRIDGE_PERIOD_S = 0.5
   33  DEMO_CYCLE_S = 40.0
   34  # After a manual API request, the demo script yields for this long.
   35  MANUAL_HOLD_S = 5.0
   36  # Scripted AI subtitles (mock only, marked as such in the text).
   37  MOCK_CHAT_PERIOD_S = 30.0
   38  MOCK_CHAT = (
   39      ("mock-user", "Hello Booster, what can you do? (mock subtitle)"),
   40      (ROBOT_USER_ID, "Hello! This is a simulated reply from the mock feed. (mock subtitle)"),
   41  )
   42  
   43  
   44  class MockTeleopCore:
   45      def __init__(self, settings: Settings) -> None:
   46          self._limits = settings.limits
   47          self._watchdog_s = max(1, settings.teleop_watchdog_ms) / 1000.0
   48          self.deadman = False
   49          self.execute_requested = False
   50          self._last_command: Optional[float] = None
   51          self.accepted_count = 0
   52          self.decision = self._stop("NO_COMMAND", watchdog_ok=False)
   53  
   54      def _stop(self, reason: str, watchdog_ok: bool) -> dict[str, Any]:
   55          return {
   56              "valid": False,
   57              "deadman": self.deadman,
   58              "execute_requested": self.execute_requested,
   59              "watchdog_ok": watchdog_ok,
   60              "limits_ok": True,
   61              "finite": True,
   62              "stop_required": True,
   63              "dry_run_only": True,
   64              "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0},
   65              "reason": reason,
   66          }
   67  
   68      def set_deadman(self, held: bool) -> None:
   69          self.deadman = held
   70          if not held:
   71              self.decision = self._stop("DEADMAN_RELEASED", watchdog_ok=True)
   72  
   73      def set_execute_requested(self, requested: bool) -> None:
   74          self.execute_requested = requested
   75          self.decision["execute_requested"] = requested
   76  
   77      def accept(self, vx: float, vy: float, vyaw: float) -> None:
   78          self._last_command = time.monotonic()
   79          finite = all(math.isfinite(v) for v in (vx, vy, vyaw))
   80          base = {
   81              "deadman": self.deadman,
   82              "execute_requested": self.execute_requested,
   83              "watchdog_ok": True,
   84              "dry_run_only": True,
   85              "finite": finite,
   86          }
   87          if not finite:
   88              self.decision = {
   89                  **base,
   90                  "valid": False,
   91                  "limits_ok": False,
   92                  "stop_required": True,
   93                  "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0},
   94                  "reason": "NON_FINITE_COMMAND",
   95              }
   96              return
   97          limits_ok = (
   98              abs(vx) <= self._limits.vx_max
   99              and abs(vy) <= self._limits.vy_max
  100              and abs(vyaw) <= self._limits.vyaw_max
  101          )
  102          if not limits_ok:
  103              self.decision = {
  104                  **base,
  105                  "valid": False,
  106                  "limits_ok": False,
  107                  "stop_required": True,
  108                  "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0},
  109                  "reason": "COMPONENT_LIMIT_REJECTED",
  110              }
  111              return
  112          if not self.deadman:
  113              self.decision = self._stop("DEADMAN_NOT_HELD", watchdog_ok=True)
  114              return
  115          self.accepted_count += 1
  116          self.decision = {
  117              **base,
  118              "valid": True,
  119              "limits_ok": True,
  120              "stop_required": False,
  121              "command": {"vx": vx, "vy": vy, "vyaw": vyaw},
  122              "reason": (
  123                  "VALID_EXECUTION_REQUEST_DRY_RUN"
  124                  if self.execute_requested
  125                  else "VALID_DRY_RUN"
  126              ),
  127          }
  128  
  129      def evaluate_watchdog(self) -> None:
  130          if self._last_command is None:
  131              self.decision = self._stop("NO_COMMAND", watchdog_ok=False)
  132              return
  133          if time.monotonic() - self._last_command > self._watchdog_s:
  134              self.decision = self._stop("WATCHDOG_TIMEOUT", watchdog_ok=False)
  135              return
  136          self.decision["watchdog_ok"] = True
  137  
  138  
  139  class MockFeed:
  140      source = DataSource.MOCK
  141      # Simulates the Booster T2 bridge: the data is Booster-shaped.
  142      robot_id = BOOSTER_T2_ID
  143  
  144      def __init__(self, settings: Settings) -> None:
  145          self._settings = settings
  146          self.cache = TopicCache()
  147          self.subtitles = SubtitleLog()
  148          self._chat_round = 0
  149          self._last_chat: Optional[float] = None
  150          self.core = MockTeleopCore(settings)
  151          self._task: Optional[asyncio.Task[None]] = None
  152          self._started = time.monotonic()
  153          self._last_bridge = 0.0
  154          self._last_manual: Optional[float] = None
  155          self._demo_phase: Optional[str] = None
  156          self._teleop_dropout = False
  157          self._last_fall_publish = 0.0
  158          self._joint_temps = [38.0 + (i % 7) for i in range(MOCK_JOINTS)]
  159  
  160      # -- lifecycle ---------------------------------------------------------
  161  
  162      async def start(self) -> None:
  163          self._started = time.monotonic()
  164          self._publish_bridge()
  165          self._publish_teleop()
  166          self._publish_robot(time.monotonic())
  167          self._task = asyncio.create_task(self._run(), name="mock-feed")
  168  
  169      async def stop(self) -> None:
  170          if self._task is not None:
  171              self._task.cancel()
  172              with contextlib.suppress(asyncio.CancelledError):
  173                  await self._task
  174  
  175      async def _run(self) -> None:
  176          while True:
  177              self.tick()
  178              await asyncio.sleep(TICK_S)
  179  
  180      def tick(self) -> None:
  181          now = time.monotonic()
  182          if self._settings.mock_scenario == "demo" and not self._manual_active(now):
  183              self._drive_demo((now - self._started) % DEMO_CYCLE_S)
  184          else:
  185              self._teleop_dropout = False
  186          self.core.evaluate_watchdog()
  187          if not self._teleop_dropout:
  188              self._publish_teleop()
  189          if now - self._last_bridge >= BRIDGE_PERIOD_S:
  190              self._last_bridge = now
  191              self._publish_bridge()
  192          self._publish_robot(now)
  193          self._publish_chat(now)
  194  
  195      # -- links -------------------------------------------------------------
  196  
  197      def backend_ros_link(self) -> Link:
  198          return Link(state=LinkState.MOCK, detail="Mock feed, ROS 2 not used")
  199  
  200      def ros_robot_link(self) -> Link:
  201          return Link(state=LinkState.MOCK, detail="No robot, simulated status only")
  202  
  203      # -- operator requests (same surface as RosManager) ---------------------
  204  
  205      def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -> None:
  206          self._mark_manual()
  207          self.core.accept(vx, vy, vyaw)
  208          self._publish_teleop()
  209  
  210      def publish_deadman(self, held: bool) -> None:
  211          self._mark_manual()
  212          self.core.set_deadman(held)
  213          self._publish_teleop()
  214  
  215      def publish_execute_request(self, requested: bool) -> None:
  216          self._mark_manual()
  217          self.core.set_execute_requested(requested)
  218          self._publish_teleop()
  219  
  220      # -- internals ---------------------------------------------------------
  221  
  222      def _mark_manual(self) -> None:
  223          self._last_manual = time.monotonic()
  224          self._teleop_dropout = False
  225  
  226      def _manual_active(self, now: float) -> bool:
  227          return self._last_manual is not None and now - self._last_manual < MANUAL_HOLD_S
  228  
  229      def _publish_bridge(self) -> None:
  230          topics = self._settings.topics
  231          status = {
  232              "initialized": True,
  233              "execution_enabled": False,
  234              "application_state": "ACTIVE",
  235              "backend_name": MOCK_BACKEND_NAME,
  236              "operation_count": self.core.accepted_count,
  237          }
  238          # Mirrors the Section 34 bridge authority (read-only state only).
  239          capabilities = {
  240              "read_only_state": True,
  241              "posture": False,
  242              "locomotion": False,
  243              "builtin_action": False,
  244              "head": False,
  245              "gripper": False,
  246              "dexterous_hand": False,
  247          }
  248          self.cache.put(topics.bridge_status, json.dumps(status))
  249          self.cache.put(topics.bridge_capabilities, json.dumps(capabilities))
  250  
  251      def _publish_robot(self, now: float) -> None:
  252          """Simulated robot topics in the same dict shape as robot_msg_convert.
  253  
  254          A standing robot in PREPARE mode. Odometry stays at zero because
  255          execution is dry-run: the simulated robot never moves.
  256          """
  257          t = now - self._started
  258          topics = self._settings.robot_topics
  259          for i, temp in enumerate(self._joint_temps):
  260              drift = 0.02 * math.sin(t / 7.0 + i)
  261              self._joint_temps[i] = min(48.0, max(34.0, temp + drift))
  262          temps = [int(round(v)) for v in self._joint_temps]
  263          hottest = max(range(len(temps)), key=temps.__getitem__)
  264          low_state = {
  265              "imu": {
  266                  "rpy": [0.004 * math.sin(t * 1.3), 0.006 * math.sin(t * 0.9), 0.0],
  267                  "gyro": [0.002 * math.sin(t * 2.1), 0.0015 * math.cos(t * 1.7), 0.0],
  268                  "acc": [0.02 * math.sin(t), 0.01 * math.cos(t), 9.81],
  269              },
  270              "motors": {
  271                  "count": MOCK_JOINTS,
  272                  "max_temp_c": max(temps),
  273                  "mean_temp_c": round(sum(temps) / len(temps), 1),
  274                  "hottest_index": hottest,
  275                  "lost_total": 0,
  276              },
  277              "joints": [
  278                  {
  279                      "q": round(0.05 * math.sin(t / 3.0 + i), 4),
  280                      "dq": round(0.02 * math.cos(t / 3.0 + i), 4),
  281                      "tau": round(0.4 * math.sin(t / 5.0 + 2 * i), 4),
  282                      "temp": temps[i],
  283                      "lost": 0,
  284                  }
  285                  for i in range(MOCK_JOINTS)
  286              ],
  287              "rx_rate_hz": 1 / TICK_S,
  288          }
  289          robot_states = {"current_mode": 1, "current_body_control": 2, "current_actions": [], "rx_rate_hz": 1 / TICK_S}
  290          odometer = {"x": 0.0, "y": 0.0, "theta": 0.0, "rx_rate_hz": 1 / TICK_S}
  291          self.cache.put(topics.low_state, json.dumps(low_state))
  292          self.cache.put(topics.robot_states, json.dumps(robot_states))
  293          self.cache.put(topics.odometer, json.dumps(odometer))
  294          if now - self._last_fall_publish >= 1.0:
  295              self._last_fall_publish = now
  296              self.cache.put(
  297                  topics.fall_down,
  298                  json.dumps({"fall_down_state": 0, "is_recovery_available": False, "rx_rate_hz": 1.0}),
  299              )
  300              # Simulated battery (labelled MOCK like every mock value): drains 1 % per 5 minutes from 86 %.
  301              percent = max(5.0, 86.0 - t / 300.0)
  302              self.cache.put(
  303                  topics.battery,
  304                  json.dumps({"percent": round(percent, 1), "voltage": round(42.0 + 8.4 * percent / 100.0, 2),
  305                              "current": round(-6.0 - 0.4 * math.sin(t / 9.0), 2), "temperature": 31.0, "charging": False,
  306                              "rx_rate_hz": 1.0}),
  307              )
  308  
  309      def _publish_chat(self, now: float) -> None:
  310          """A short scripted exchange every MOCK_CHAT_PERIOD_S (demo scenario only)."""
  311          if self._settings.mock_scenario != "demo":
  312              return
  313          if self._last_chat is not None and now - self._last_chat < MOCK_CHAT_PERIOD_S:
  314              return
  315          self._last_chat = now
  316          self._chat_round += 1
  317          for i, (user, text) in enumerate(MOCK_CHAT):
  318              self.subtitles.add(
  319                  {"text": text, "user_id": user, "language": "en", "round_id": self._chat_round, "seq": i, "definite": True}
  320              )
  321  
  322      def _publish_teleop(self) -> None:
  323          self.cache.put(self._settings.topics.teleop_status, json.dumps(self.core.decision))
  324  
  325      def _enter(self, phase: str) -> bool:
  326          """Returns True on the first tick of a new demo phase."""
  327          if self._demo_phase == phase:
  328              return False
  329          self._demo_phase = phase
  330          return True
  331  
  332      def _drive_demo(self, t: float) -> None:
  333          """Scripted fake operator cycling through every teleop state.
  334  
  335          0-3 s   idle               -> NO_COMMAND
  336          3-15 s  deadman + commands -> VALID_DRY_RUN (one limit rejection)
  337          15-18 s commands stop      -> WATCHDOG_TIMEOUT
  338          18-22 s deadman released   -> DEADMAN_NOT_HELD
  339          22-30 s execute requested  -> VALID_EXECUTION_REQUEST_DRY_RUN
  340          30-34 s status dropout     -> STALE in the UI
  341          34-40 s idle
  342          """
  343          defaults = self._settings.teleop_defaults
  344          self._teleop_dropout = False
  345          if t < 3.0:
  346              if self._enter("idle"):
  347                  self.core = MockTeleopCore(self._settings)
  348          elif t < 15.0:
  349              if self._enter("drive"):
  350                  self.core.set_deadman(True)
  351              if 14.0 <= t < 14.3:
  352                  self.core.accept(1.60, 0.0, 0.0)  # deliberately out of limits
  353              else:
  354                  self._send_wave(t, defaults)
  355          elif t < 18.0:
  356              self._enter("watchdog")
  357          elif t < 22.0:
  358              if self._enter("deadman_released"):
  359                  self.core.set_deadman(False)
  360              self._send_wave(t, defaults)
  361          elif t < 30.0:
  362              if self._enter("execute_requested"):
  363                  self.core.set_deadman(True)
  364                  self.core.set_execute_requested(True)
  365              self._send_wave(t, defaults)
  366          elif t < 34.0:
  367              if self._enter("dropout"):
  368                  self.core.set_execute_requested(False)
  369              self._teleop_dropout = True
  370          else:
  371              if self._enter("idle_tail"):
  372                  self.core.set_deadman(False)
  373  
  374      def _send_wave(self, t: float, defaults: Any) -> None:
  375          self.core.accept(
  376              round(defaults.vx * math.sin(2 * math.pi * t / 6.0), 4),
  377              round(defaults.vy * math.sin(2 * math.pi * t / 9.0), 4),
  378              round(defaults.vyaw * math.cos(2 * math.pi * t / 7.0), 4),
  379          )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Mock telemetry feed for development without ROS 2 or the robot. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The feed produces the *same raw JSON* the Section 34 bridge and Section 35 | Statement / continuation | Contributes The feed produces the *same raw JSON* the Section 34 bridge and Section 35 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | teleop node publish, and writes it into a TopicCache, so the real translation | Statement / continuation | Contributes teleop node publish, and writes it into a TopicCache, so the real translation to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | code path is exercised. Every snapshot built from it carries | Statement / continuation | Contributes code path is exercised. Every snapshot built from it carries to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ``source = MOCK`` and the UI shows a MOCK badge; nothing here can move a | Statement / continuation | Contributes ``source = MOCK`` and the UI shows a MOCK badge; nothing here can move a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | robot because nothing here is connected to one. | Statement / continuation | Contributes robot because nothing here is connected to one. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | ``MockTeleopCore`` mirrors the decision rules of | Statement / continuation | Contributes ``MockTeleopCore`` mirrors the decision rules of to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp so the UI sees | Statement / continuation | Contributes ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp so the UI sees to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | realistic state transitions. It is a simulation, not a controller. | Statement / continuation | Contributes realistic state transitions. It is a simulation, not a controller. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import asyncio | Python import | import asyncio | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import contextlib | Python import | import contextlib | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from app.models.status import DataSource, Link, LinkState | Python import | from app.models.status import DataSource, Link, LinkState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from app.robots.booster_t2.ros.topic_cache import TopicCache | Python import | from app.robots.booster_t2.ros.topic_cache import TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.robots.booster_t2.subtitle_log import ROBOT_USER_ID, SubtitleLog | Python import | from app.robots.booster_t2.subtitle_log import ROBOT_USER_ID, SubtitleLog | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.robots.booster_t2.adapter import BOOSTER_T2_ID | Python import | from app.robots.booster_t2.adapter import BOOSTER_T2_ID | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | MOCK_BACKEND_NAME = "MOCK-dashboard-feed" | Assignment / annotation | Updates MOCK_BACKEND_NAME from 'MOCK-dashboard-feed'. | Evaluated in module / file scope; state changes may affect later calls. | MOCK_BACKEND_NAME |
| 30 | MOCK_JOINTS = 29  # T2 layout in the SDK (kJointCnt7DofArm) | Assignment / annotation | Updates MOCK_JOINTS from 29. | Evaluated in module / file scope; state changes may affect later calls. | MOCK_JOINTS |
| 31 | TICK_S = 0.1 | Assignment / annotation | Updates TICK_S from 0.1. | Evaluated in module / file scope; state changes may affect later calls. | TICK_S |
| 32 | BRIDGE_PERIOD_S = 0.5 | Assignment / annotation | Updates BRIDGE_PERIOD_S from 0.5. | Evaluated in module / file scope; state changes may affect later calls. | BRIDGE_PERIOD_S |
| 33 | DEMO_CYCLE_S = 40.0 | Assignment / annotation | Updates DEMO_CYCLE_S from 40.0. | Evaluated in module / file scope; state changes may affect later calls. | DEMO_CYCLE_S |
| 34 | # After a manual API request, the demo script yields for this long. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | MANUAL_HOLD_S = 5.0 | Assignment / annotation | Updates MANUAL_HOLD_S from 5.0. | Evaluated in module / file scope; state changes may affect later calls. | MANUAL_HOLD_S |
| 36 | # Scripted AI subtitles (mock only, marked as such in the text). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | MOCK_CHAT_PERIOD_S = 30.0 | Assignment / annotation | Updates MOCK_CHAT_PERIOD_S from 30.0. | Evaluated in module / file scope; state changes may affect later calls. | MOCK_CHAT_PERIOD_S |
| 38 | MOCK_CHAT = ( | Assignment / annotation | Updates MOCK_CHAT from (('mock-user', 'Hello Booster, what can you do? (mock subtitle)'), (ROBOT_USER_ID, 'Hello! This is a simulated reply from the mock feed. (mock subtitle)')). | Evaluated in module / file scope; state changes may affect later calls. | MOCK_CHAT |
| 39 | ("mock-user", "Hello Booster, what can you do? (mock subtitle)"), | Statement / continuation | Contributes ("mock-user", "Hello Booster, what can you do? (mock subtitle)"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | (ROBOT_USER_ID, "Hello! This is a simulated reply from the mock feed. (mock subtitle)"), | Statement / continuation | Contributes (ROBOT_USER_ID, "Hello! This is a simulated reply from the mock feed. (mock subtitle)"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | class MockTeleopCore: | Class definition | Binds MockTeleopCore with bases object. | Class body is evaluated when the definition is reached. | MockTeleopCore |
| 45 | def __init__(self, settings: Settings) -&gt; None: | Function definition | Binds __init__ with arguments self, settings: Settings . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 46 | self._limits = settings.limits | Assignment / annotation | Updates self._limits from settings.limits. | Evaluated in MockTeleopCore.__init__; state changes may affect later calls. | self._limits |
| 47 | self._watchdog_s = max(1, settings.teleop_watchdog_ms) / 1000.0 | Assignment / annotation | Updates self._watchdog_s from max(1, settings.teleop_watchdog_ms) / 1000.0. | Evaluated in MockTeleopCore.__init__; state changes may affect later calls. | self._watchdog_s |
| 48 | self.deadman = False | Assignment / annotation | Updates self.deadman from False. | Evaluated in MockTeleopCore.__init__; state changes may affect later calls. | self.deadman |
| 49 | self.execute_requested = False | Assignment / annotation | Updates self.execute_requested from False. | Evaluated in MockTeleopCore.__init__; state changes may affect later calls. | self.execute_requested |
| 50 | self._last_command: Optional[float] = None | Assignment / annotation | Updates self._last_command from None. | Evaluated in MockTeleopCore.__init__; state changes may affect later calls. | self._last_command |
| 51 | self.accepted_count = 0 | Assignment / annotation | Updates self.accepted_count from 0. | Evaluated in MockTeleopCore.__init__; state changes may affect later calls. | self.accepted_count |
| 52 | self.decision = self._stop("NO_COMMAND", watchdog_ok=False) | Assignment / annotation | Updates self.decision from self._stop('NO_COMMAND', watchdog_ok=False). | Evaluated in MockTeleopCore.__init__; state changes may affect later calls. | self.decision |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def _stop(self, reason: str, watchdog_ok: bool) -&gt; dict[str, Any]: | Function definition | Binds _stop with arguments self, reason: str, watchdog_ok: bool . | Defines the callable during module or class initialization; body runs on invocation. | _stop |
| 55 | return { | Return | Exits with {'valid': False, 'deadman': self.deadman, 'execute_requested': self.execute_requested, 'watchdog_ok': watchdog_ok, 'limits_ok': True, 'finite': …. | Control and any result return to the caller. | Caller |
| 56 | "valid": False, | Statement / continuation | Contributes "valid": False, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 57 | "deadman": self.deadman, | Statement / continuation | Contributes "deadman": self.deadman, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 58 | "execute_requested": self.execute_requested, | Statement / continuation | Contributes "execute_requested": self.execute_requested, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 59 | "watchdog_ok": watchdog_ok, | Statement / continuation | Contributes "watchdog_ok": watchdog_ok, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 60 | "limits_ok": True, | Statement / continuation | Contributes "limits_ok": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 61 | "finite": True, | Statement / continuation | Contributes "finite": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 62 | "stop_required": True, | Statement / continuation | Contributes "stop_required": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 63 | "dry_run_only": True, | Statement / continuation | Contributes "dry_run_only": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 64 | "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0}, | Statement / continuation | Contributes "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0}, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 65 | "reason": reason, | Statement / continuation | Contributes "reason": reason, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore._stop; effects depend on adjacent lines. | Enclosing construct |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def set_deadman(self, held: bool) -&gt; None: | Function definition | Binds set_deadman with arguments self, held: bool . | Defines the callable during module or class initialization; body runs on invocation. | set_deadman |
| 69 | self.deadman = held | Assignment / annotation | Updates self.deadman from held. | Evaluated in MockTeleopCore.set_deadman; state changes may affect later calls. | self.deadman |
| 70 | if not held: | Conditional | Checks not held. | Only the matching branch executes in MockTeleopCore.set_deadman. | Branch body |
| 71 | self.decision = self._stop("DEADMAN_RELEASED", watchdog_ok=True) | Assignment / annotation | Updates self.decision from self._stop('DEADMAN_RELEASED', watchdog_ok=True). | Evaluated in MockTeleopCore.set_deadman; state changes may affect later calls. | self.decision |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def set_execute_requested(self, requested: bool) -&gt; None: | Function definition | Binds set_execute_requested with arguments self, requested: bool . | Defines the callable during module or class initialization; body runs on invocation. | set_execute_requested |
| 74 | self.execute_requested = requested | Assignment / annotation | Updates self.execute_requested from requested. | Evaluated in MockTeleopCore.set_execute_requested; state changes may affect later calls. | self.execute_requested |
| 75 | self.decision["execute_requested"] = requested | Assignment / annotation | Updates self.decision['execute_requested'] from requested. | Evaluated in MockTeleopCore.set_execute_requested; state changes may affect later calls. | self.decision['execute_requested'] |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def accept(self, vx: float, vy: float, vyaw: float) -&gt; None: | Function definition | Binds accept with arguments self, vx: float, vy: float, vyaw: float . | Defines the callable during module or class initialization; body runs on invocation. | accept |
| 78 | self._last_command = time.monotonic() | Assignment / annotation | Updates self._last_command from time.monotonic(). | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | self._last_command |
| 79 | finite = all(math.isfinite(v) for v in (vx, vy, vyaw)) | Assignment / annotation | Updates finite from all((math.isfinite(v) for v in (vx, vy, vyaw))). | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | finite |
| 80 | base = { | Assignment / annotation | Updates base from {'deadman': self.deadman, 'execute_requested': self.execute_requested, 'watchdog_ok': True, 'dry_run_only': True, 'finite': finite}. | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | base |
| 81 | "deadman": self.deadman, | Statement / continuation | Contributes "deadman": self.deadman, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 82 | "execute_requested": self.execute_requested, | Statement / continuation | Contributes "execute_requested": self.execute_requested, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 83 | "watchdog_ok": True, | Statement / continuation | Contributes "watchdog_ok": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 84 | "dry_run_only": True, | Statement / continuation | Contributes "dry_run_only": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 85 | "finite": finite, | Statement / continuation | Contributes "finite": finite, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | if not finite: | Conditional | Checks not finite. | Only the matching branch executes in MockTeleopCore.accept. | Branch body |
| 88 | self.decision = { | Assignment / annotation | Updates self.decision from {**base, 'valid': False, 'limits_ok': False, 'stop_required': True, 'command': {'vx': 0.0, 'vy': 0.0, 'vyaw': 0.0}, 'reason': 'NON_FINITE_COMMAND'}. | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | self.decision |
| 89 | **base, | Statement / continuation | Contributes **base, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 90 | "valid": False, | Statement / continuation | Contributes "valid": False, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 91 | "limits_ok": False, | Statement / continuation | Contributes "limits_ok": False, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 92 | "stop_required": True, | Statement / continuation | Contributes "stop_required": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 93 | "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0}, | Statement / continuation | Contributes "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0}, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 94 | "reason": "NON_FINITE_COMMAND", | Statement / continuation | Contributes "reason": "NON_FINITE_COMMAND", to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 97 | limits_ok = ( | Assignment / annotation | Updates limits_ok from abs(vx) &lt;= self._limits.vx_max and abs(vy) &lt;= self._limits.vy_max and (abs(vyaw) &lt;= self._limits.vyaw_max). | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | limits_ok |
| 98 | abs(vx) &lt;= self._limits.vx_max | Function or method call | Applies abs to vx. | Runs when MockTeleopCore.accept reaches the expression. | abs |
| 99 | and abs(vy) &lt;= self._limits.vy_max | Function or method call | Applies abs to vy. | Runs when MockTeleopCore.accept reaches the expression. | abs |
| 100 | and abs(vyaw) &lt;= self._limits.vyaw_max | Function or method call | Applies abs to vyaw. | Runs when MockTeleopCore.accept reaches the expression. | abs |
| 101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | if not limits_ok: | Conditional | Checks not limits_ok. | Only the matching branch executes in MockTeleopCore.accept. | Branch body |
| 103 | self.decision = { | Assignment / annotation | Updates self.decision from {**base, 'valid': False, 'limits_ok': False, 'stop_required': True, 'command': {'vx': 0.0, 'vy': 0.0, 'vyaw': 0.0}, 'reason': 'COMPONENT_LIMIT_REJECTED'}. | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | self.decision |
| 104 | **base, | Statement / continuation | Contributes **base, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 105 | "valid": False, | Statement / continuation | Contributes "valid": False, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 106 | "limits_ok": False, | Statement / continuation | Contributes "limits_ok": False, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 107 | "stop_required": True, | Statement / continuation | Contributes "stop_required": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 108 | "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0}, | Statement / continuation | Contributes "command": {"vx": 0.0, "vy": 0.0, "vyaw": 0.0}, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 109 | "reason": "COMPONENT_LIMIT_REJECTED", | Statement / continuation | Contributes "reason": "COMPONENT_LIMIT_REJECTED", to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 112 | if not self.deadman: | Conditional | Checks not self.deadman. | Only the matching branch executes in MockTeleopCore.accept. | Branch body |
| 113 | self.decision = self._stop("DEADMAN_NOT_HELD", watchdog_ok=True) | Assignment / annotation | Updates self.decision from self._stop('DEADMAN_NOT_HELD', watchdog_ok=True). | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | self.decision |
| 114 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 115 | self.accepted_count += 1 | Assignment / annotation | Updates self.accepted_count from 1. | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | self.accepted_count |
| 116 | self.decision = { | Assignment / annotation | Updates self.decision from {**base, 'valid': True, 'limits_ok': True, 'stop_required': False, 'command': {'vx': vx, 'vy': vy, 'vyaw': vyaw}, 'reason': 'VALID_EXECUTION_REQUEST_DRY_RUN' i…. | Evaluated in MockTeleopCore.accept; state changes may affect later calls. | self.decision |
| 117 | **base, | Statement / continuation | Contributes **base, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 118 | "valid": True, | Statement / continuation | Contributes "valid": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 119 | "limits_ok": True, | Statement / continuation | Contributes "limits_ok": True, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 120 | "stop_required": False, | Statement / continuation | Contributes "stop_required": False, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 121 | "command": {"vx": vx, "vy": vy, "vyaw": vyaw}, | Statement / continuation | Contributes "command": {"vx": vx, "vy": vy, "vyaw": vyaw}, to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 122 | "reason": ( | Statement / continuation | Contributes "reason": ( to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 123 | "VALID_EXECUTION_REQUEST_DRY_RUN" | Statement / continuation | Contributes "VALID_EXECUTION_REQUEST_DRY_RUN" to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 124 | if self.execute_requested | Statement / continuation | Contributes if self.execute_requested to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 125 | else "VALID_DRY_RUN" | Statement / continuation | Contributes else "VALID_DRY_RUN" to the surrounding expression, declaration or configuration. | Interpreted in MockTeleopCore.accept; effects depend on adjacent lines. | Enclosing construct |
| 126 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def evaluate_watchdog(self) -&gt; None: | Function definition | Binds evaluate_watchdog with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | evaluate_watchdog |
| 130 | if self._last_command is None: | Conditional | Checks self._last_command is None. | Only the matching branch executes in MockTeleopCore.evaluate_watchdog. | Branch body |
| 131 | self.decision = self._stop("NO_COMMAND", watchdog_ok=False) | Assignment / annotation | Updates self.decision from self._stop('NO_COMMAND', watchdog_ok=False). | Evaluated in MockTeleopCore.evaluate_watchdog; state changes may affect later calls. | self.decision |
| 132 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 133 | if time.monotonic() - self._last_command &gt; self._watchdog_s: | Conditional | Checks time.monotonic() - self._last_command &gt; self._watchdog_s. | Only the matching branch executes in MockTeleopCore.evaluate_watchdog. | Branch body |
| 134 | self.decision = self._stop("WATCHDOG_TIMEOUT", watchdog_ok=False) | Assignment / annotation | Updates self.decision from self._stop('WATCHDOG_TIMEOUT', watchdog_ok=False). | Evaluated in MockTeleopCore.evaluate_watchdog; state changes may affect later calls. | self.decision |
| 135 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 136 | self.decision["watchdog_ok"] = True | Assignment / annotation | Updates self.decision['watchdog_ok'] from True. | Evaluated in MockTeleopCore.evaluate_watchdog; state changes may affect later calls. | self.decision['watchdog_ok'] |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | class MockFeed: | Class definition | Binds MockFeed with bases object. | Class body is evaluated when the definition is reached. | MockFeed |
| 140 | source = DataSource.MOCK | Assignment / annotation | Updates source from DataSource.MOCK. | Evaluated in MockFeed; state changes may affect later calls. | source |
| 141 | # Simulates the Booster T2 bridge: the data is Booster-shaped. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | robot_id = BOOSTER_T2_ID | Assignment / annotation | Updates robot_id from BOOSTER_T2_ID. | Evaluated in MockFeed; state changes may affect later calls. | robot_id |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def __init__(self, settings: Settings) -&gt; None: | Function definition | Binds __init__ with arguments self, settings: Settings . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 145 | self._settings = settings | Assignment / annotation | Updates self._settings from settings. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._settings |
| 146 | self.cache = TopicCache() | Assignment / annotation | Updates self.cache from TopicCache(). | Evaluated in MockFeed.__init__; state changes may affect later calls. | self.cache |
| 147 | self.subtitles = SubtitleLog() | Assignment / annotation | Updates self.subtitles from SubtitleLog(). | Evaluated in MockFeed.__init__; state changes may affect later calls. | self.subtitles |
| 148 | self._chat_round = 0 | Assignment / annotation | Updates self._chat_round from 0. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._chat_round |
| 149 | self._last_chat: Optional[float] = None | Assignment / annotation | Updates self._last_chat from None. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._last_chat |
| 150 | self.core = MockTeleopCore(settings) | Assignment / annotation | Updates self.core from MockTeleopCore(settings). | Evaluated in MockFeed.__init__; state changes may affect later calls. | self.core |
| 151 | self._task: Optional[asyncio.Task[None]] = None | Assignment / annotation | Updates self._task from None. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._task |
| 152 | self._started = time.monotonic() | Assignment / annotation | Updates self._started from time.monotonic(). | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._started |
| 153 | self._last_bridge = 0.0 | Assignment / annotation | Updates self._last_bridge from 0.0. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._last_bridge |
| 154 | self._last_manual: Optional[float] = None | Assignment / annotation | Updates self._last_manual from None. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._last_manual |
| 155 | self._demo_phase: Optional[str] = None | Assignment / annotation | Updates self._demo_phase from None. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._demo_phase |
| 156 | self._teleop_dropout = False | Assignment / annotation | Updates self._teleop_dropout from False. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._teleop_dropout |
| 157 | self._last_fall_publish = 0.0 | Assignment / annotation | Updates self._last_fall_publish from 0.0. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._last_fall_publish |
| 158 | self._joint_temps = [38.0 + (i % 7) for i in range(MOCK_JOINTS)] | Assignment / annotation | Updates self._joint_temps from [38.0 + i % 7 for i in range(MOCK_JOINTS)]. | Evaluated in MockFeed.__init__; state changes may affect later calls. | self._joint_temps |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | # -- lifecycle --------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | async def start(self) -&gt; None: | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 163 | self._started = time.monotonic() | Assignment / annotation | Updates self._started from time.monotonic(). | Evaluated in MockFeed.start; state changes may affect later calls. | self._started |
| 164 | self._publish_bridge() | Function or method call | Applies self._publish_bridge to the configured arguments. | Runs when MockFeed.start reaches the expression. | self._publish_bridge |
| 165 | self._publish_teleop() | Function or method call | Applies self._publish_teleop to the configured arguments. | Runs when MockFeed.start reaches the expression. | self._publish_teleop |
| 166 | self._publish_robot(time.monotonic()) | Function or method call | Applies self._publish_robot to time.monotonic(). | Runs when MockFeed.start reaches the expression. | self._publish_robot |
| 167 | self._task = asyncio.create_task(self._run(), name="mock-feed") | Assignment / annotation | Updates self._task from asyncio.create_task(self._run(), name='mock-feed'). | Evaluated in MockFeed.start; state changes may affect later calls. | self._task |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | async def stop(self) -&gt; None: | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 170 | if self._task is not None: | Conditional | Checks self._task is not None. | Only the matching branch executes in MockFeed.stop. | Branch body |
| 171 | self._task.cancel() | Function or method call | Applies self._task.cancel to the configured arguments. | Runs when MockFeed.stop reaches the expression. | self._task.cancel |
| 172 | with contextlib.suppress(asyncio.CancelledError): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 173 | await self._task | Statement / continuation | Contributes await self._task to the surrounding expression, declaration or configuration. | Interpreted in MockFeed.stop; effects depend on adjacent lines. | Enclosing construct |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | async def _run(self) -&gt; None: | Asynchronous function | Binds _run with arguments self . | Body runs when called; await points may yield to the event loop. | _run |
| 176 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 177 | self.tick() | Function or method call | Applies self.tick to the configured arguments. | Runs when MockFeed._run reaches the expression. | self.tick |
| 178 | await asyncio.sleep(TICK_S) | Function or method call | Applies asyncio.sleep to TICK_S. | Runs when MockFeed._run reaches the expression. | asyncio.sleep |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def tick(self) -&gt; None: | Function definition | Binds tick with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | tick |
| 181 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in MockFeed.tick; state changes may affect later calls. | now |
| 182 | if self._settings.mock_scenario == "demo" and not self._manual_active(now): | Conditional | Checks self._settings.mock_scenario == 'demo' and (not self._manual_active(now)). | Only the matching branch executes in MockFeed.tick. | Branch body |
| 183 | self._drive_demo((now - self._started) % DEMO_CYCLE_S) | Function or method call | Applies self._drive_demo to (now - self._started) % DEMO_CYCLE_S. | Runs when MockFeed.tick reaches the expression. | self._drive_demo |
| 184 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MockFeed.tick; effects depend on adjacent lines. | Enclosing construct |
| 185 | self._teleop_dropout = False | Assignment / annotation | Updates self._teleop_dropout from False. | Evaluated in MockFeed.tick; state changes may affect later calls. | self._teleop_dropout |
| 186 | self.core.evaluate_watchdog() | Function or method call | Applies self.core.evaluate_watchdog to the configured arguments. | Runs when MockFeed.tick reaches the expression. | self.core.evaluate_watchdog |
| 187 | if not self._teleop_dropout: | Conditional | Checks not self._teleop_dropout. | Only the matching branch executes in MockFeed.tick. | Branch body |
| 188 | self._publish_teleop() | Function or method call | Applies self._publish_teleop to the configured arguments. | Runs when MockFeed.tick reaches the expression. | self._publish_teleop |
| 189 | if now - self._last_bridge &gt;= BRIDGE_PERIOD_S: | Conditional | Checks now - self._last_bridge &gt;= BRIDGE_PERIOD_S. | Only the matching branch executes in MockFeed.tick. | Branch body |
| 190 | self._last_bridge = now | Assignment / annotation | Updates self._last_bridge from now. | Evaluated in MockFeed.tick; state changes may affect later calls. | self._last_bridge |
| 191 | self._publish_bridge() | Function or method call | Applies self._publish_bridge to the configured arguments. | Runs when MockFeed.tick reaches the expression. | self._publish_bridge |
| 192 | self._publish_robot(now) | Function or method call | Applies self._publish_robot to now. | Runs when MockFeed.tick reaches the expression. | self._publish_robot |
| 193 | self._publish_chat(now) | Function or method call | Applies self._publish_chat to now. | Runs when MockFeed.tick reaches the expression. | self._publish_chat |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | # -- links ------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | def backend_ros_link(self) -&gt; Link: | Function definition | Binds backend_ros_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | backend_ros_link |
| 198 | return Link(state=LinkState.MOCK, detail="Mock feed, ROS 2 not used") | Return | Exits with Link(state=LinkState.MOCK, detail='Mock feed, ROS 2 not used'). | Control and any result return to the caller. | Caller |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | def ros_robot_link(self) -&gt; Link: | Function definition | Binds ros_robot_link with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | ros_robot_link |
| 201 | return Link(state=LinkState.MOCK, detail="No robot, simulated status only") | Return | Exits with Link(state=LinkState.MOCK, detail='No robot, simulated status only'). | Control and any result return to the caller. | Caller |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | # -- operator requests (same surface as RosManager) --------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | def publish_cmd_vel(self, vx: float, vy: float, vyaw: float) -&gt; None: | Function definition | Binds publish_cmd_vel with arguments self, vx: float, vy: float, vyaw: float . | Defines the callable during module or class initialization; body runs on invocation. | publish_cmd_vel |
| 206 | self._mark_manual() | Function or method call | Applies self._mark_manual to the configured arguments. | Runs when MockFeed.publish_cmd_vel reaches the expression. | self._mark_manual |
| 207 | self.core.accept(vx, vy, vyaw) | Function or method call | Applies self.core.accept to vx, vy, vyaw. | Runs when MockFeed.publish_cmd_vel reaches the expression. | self.core.accept |
| 208 | self._publish_teleop() | Function or method call | Applies self._publish_teleop to the configured arguments. | Runs when MockFeed.publish_cmd_vel reaches the expression. | self._publish_teleop |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | def publish_deadman(self, held: bool) -&gt; None: | Function definition | Binds publish_deadman with arguments self, held: bool . | Defines the callable during module or class initialization; body runs on invocation. | publish_deadman |
| 211 | self._mark_manual() | Function or method call | Applies self._mark_manual to the configured arguments. | Runs when MockFeed.publish_deadman reaches the expression. | self._mark_manual |
| 212 | self.core.set_deadman(held) | Function or method call | Applies self.core.set_deadman to held. | Runs when MockFeed.publish_deadman reaches the expression. | self.core.set_deadman |
| 213 | self._publish_teleop() | Function or method call | Applies self._publish_teleop to the configured arguments. | Runs when MockFeed.publish_deadman reaches the expression. | self._publish_teleop |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | def publish_execute_request(self, requested: bool) -&gt; None: | Function definition | Binds publish_execute_request with arguments self, requested: bool . | Defines the callable during module or class initialization; body runs on invocation. | publish_execute_request |
| 216 | self._mark_manual() | Function or method call | Applies self._mark_manual to the configured arguments. | Runs when MockFeed.publish_execute_request reaches the expression. | self._mark_manual |
| 217 | self.core.set_execute_requested(requested) | Function or method call | Applies self.core.set_execute_requested to requested. | Runs when MockFeed.publish_execute_request reaches the expression. | self.core.set_execute_requested |
| 218 | self._publish_teleop() | Function or method call | Applies self._publish_teleop to the configured arguments. | Runs when MockFeed.publish_execute_request reaches the expression. | self._publish_teleop |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | # -- internals --------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | def _mark_manual(self) -&gt; None: | Function definition | Binds _mark_manual with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _mark_manual |
| 223 | self._last_manual = time.monotonic() | Assignment / annotation | Updates self._last_manual from time.monotonic(). | Evaluated in MockFeed._mark_manual; state changes may affect later calls. | self._last_manual |
| 224 | self._teleop_dropout = False | Assignment / annotation | Updates self._teleop_dropout from False. | Evaluated in MockFeed._mark_manual; state changes may affect later calls. | self._teleop_dropout |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | def _manual_active(self, now: float) -&gt; bool: | Function definition | Binds _manual_active with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | _manual_active |
| 227 | return self._last_manual is not None and now - self._last_manual &lt; MANUAL_HOLD_S | Return | Exits with self._last_manual is not None and now - self._last_manual &lt; MANUAL_HOLD_S. | Control and any result return to the caller. | Caller |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | def _publish_bridge(self) -&gt; None: | Function definition | Binds _publish_bridge with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _publish_bridge |
| 230 | topics = self._settings.topics | Assignment / annotation | Updates topics from self._settings.topics. | Evaluated in MockFeed._publish_bridge; state changes may affect later calls. | topics |
| 231 | status = { | Assignment / annotation | Updates status from {'initialized': True, 'execution_enabled': False, 'application_state': 'ACTIVE', 'backend_name': MOCK_BACKEND_NAME, 'operation_count': self.core.accepted_count}. | Evaluated in MockFeed._publish_bridge; state changes may affect later calls. | status |
| 232 | "initialized": True, | Statement / continuation | Contributes "initialized": True, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 233 | "execution_enabled": False, | Statement / continuation | Contributes "execution_enabled": False, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 234 | "application_state": "ACTIVE", | Statement / continuation | Contributes "application_state": "ACTIVE", to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 235 | "backend_name": MOCK_BACKEND_NAME, | Statement / continuation | Contributes "backend_name": MOCK_BACKEND_NAME, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 236 | "operation_count": self.core.accepted_count, | Statement / continuation | Contributes "operation_count": self.core.accepted_count, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 237 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | # Mirrors the Section 34 bridge authority (read-only state only). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 239 | capabilities = { | Assignment / annotation | Updates capabilities from {'read_only_state': True, 'posture': False, 'locomotion': False, 'builtin_action': False, 'head': False, 'gripper': False, 'dexterous_hand': False}. | Evaluated in MockFeed._publish_bridge; state changes may affect later calls. | capabilities |
| 240 | "read_only_state": True, | Statement / continuation | Contributes "read_only_state": True, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 241 | "posture": False, | Statement / continuation | Contributes "posture": False, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 242 | "locomotion": False, | Statement / continuation | Contributes "locomotion": False, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 243 | "builtin_action": False, | Statement / continuation | Contributes "builtin_action": False, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 244 | "head": False, | Statement / continuation | Contributes "head": False, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 245 | "gripper": False, | Statement / continuation | Contributes "gripper": False, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 246 | "dexterous_hand": False, | Statement / continuation | Contributes "dexterous_hand": False, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_bridge; effects depend on adjacent lines. | Enclosing construct |
| 247 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | self.cache.put(topics.bridge_status, json.dumps(status)) | Function or method call | Applies self.cache.put to topics.bridge_status, json.dumps(status). | Runs when MockFeed._publish_bridge reaches the expression. | self.cache.put |
| 249 | self.cache.put(topics.bridge_capabilities, json.dumps(capabilities)) | Function or method call | Applies self.cache.put to topics.bridge_capabilities, json.dumps(capabilities). | Runs when MockFeed._publish_bridge reaches the expression. | self.cache.put |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | def _publish_robot(self, now: float) -&gt; None: | Function definition | Binds _publish_robot with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | _publish_robot |
| 252 | """Simulated robot topics in the same dict shape as robot_msg_convert. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | A standing robot in PREPARE mode. Odometry stays at zero because | Statement / continuation | Contributes A standing robot in PREPARE mode. Odometry stays at zero because to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 255 | execution is dry-run: the simulated robot never moves. | Statement / continuation | Contributes execution is dry-run: the simulated robot never moves. to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 256 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 257 | t = now - self._started | Assignment / annotation | Updates t from now - self._started. | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | t |
| 258 | topics = self._settings.robot_topics | Assignment / annotation | Updates topics from self._settings.robot_topics. | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | topics |
| 259 | for i, temp in enumerate(self._joint_temps): | Iteration | Binds (i, temp) for members of enumerate(self._joint_temps). | Repeats the enclosed operations in MockFeed._publish_robot. | Loop body |
| 260 | drift = 0.02 * math.sin(t / 7.0 + i) | Assignment / annotation | Updates drift from 0.02 * math.sin(t / 7.0 + i). | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | drift |
| 261 | self._joint_temps[i] = min(48.0, max(34.0, temp + drift)) | Assignment / annotation | Updates self._joint_temps[i] from min(48.0, max(34.0, temp + drift)). | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | self._joint_temps[i] |
| 262 | temps = [int(round(v)) for v in self._joint_temps] | Assignment / annotation | Updates temps from [int(round(v)) for v in self._joint_temps]. | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | temps |
| 263 | hottest = max(range(len(temps)), key=temps.__getitem__) | Assignment / annotation | Updates hottest from max(range(len(temps)), key=temps.__getitem__). | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | hottest |
| 264 | low_state = { | Assignment / annotation | Updates low_state from {'imu': {'rpy': [0.004 * math.sin(t * 1.3), 0.006 * math.sin(t * 0.9), 0.0], 'gyro': [0.002 * math.sin(t * 2.1), 0.0015 * math.cos(t * 1.7), 0.0], 'acc': [0.02…. | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | low_state |
| 265 | "imu": { | Statement / continuation | Contributes "imu": { to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 266 | "rpy": [0.004 * math.sin(t * 1.3), 0.006 * math.sin(t * 0.9), 0.0], | Function or method call | Applies math.sin to t * 1.3. | Runs when MockFeed._publish_robot reaches the expression. | math.sin |
| 267 | "gyro": [0.002 * math.sin(t * 2.1), 0.0015 * math.cos(t * 1.7), 0.0], | Function or method call | Applies math.sin to t * 2.1. | Runs when MockFeed._publish_robot reaches the expression. | math.sin |
| 268 | "acc": [0.02 * math.sin(t), 0.01 * math.cos(t), 9.81], | Function or method call | Applies math.sin to t. | Runs when MockFeed._publish_robot reaches the expression. | math.sin |
| 269 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | "motors": { | Statement / continuation | Contributes "motors": { to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 271 | "count": MOCK_JOINTS, | Statement / continuation | Contributes "count": MOCK_JOINTS, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 272 | "max_temp_c": max(temps), | Function or method call | Applies max to temps. | Runs when MockFeed._publish_robot reaches the expression. | max |
| 273 | "mean_temp_c": round(sum(temps) / len(temps), 1), | Function or method call | Applies round to sum(temps) / len(temps), 1. | Runs when MockFeed._publish_robot reaches the expression. | round |
| 274 | "hottest_index": hottest, | Statement / continuation | Contributes "hottest_index": hottest, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 275 | "lost_total": 0, | Statement / continuation | Contributes "lost_total": 0, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 276 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 | "joints": [ | Statement / continuation | Contributes "joints": [ to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 278 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | "q": round(0.05 * math.sin(t / 3.0 + i), 4), | Function or method call | Applies round to 0.05 * math.sin(t / 3.0 + i), 4. | Runs when MockFeed._publish_robot reaches the expression. | round |
| 280 | "dq": round(0.02 * math.cos(t / 3.0 + i), 4), | Function or method call | Applies round to 0.02 * math.cos(t / 3.0 + i), 4. | Runs when MockFeed._publish_robot reaches the expression. | round |
| 281 | "tau": round(0.4 * math.sin(t / 5.0 + 2 * i), 4), | Function or method call | Applies round to 0.4 * math.sin(t / 5.0 + 2 * i), 4. | Runs when MockFeed._publish_robot reaches the expression. | round |
| 282 | "temp": temps[i], | Statement / continuation | Contributes "temp": temps[i], to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 283 | "lost": 0, | Statement / continuation | Contributes "lost": 0, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | for i in range(MOCK_JOINTS) | Function or method call | Applies range to MOCK_JOINTS. | Runs when MockFeed._publish_robot reaches the expression. | range |
| 286 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | "rx_rate_hz": 1 / TICK_S, | Statement / continuation | Contributes "rx_rate_hz": 1 / TICK_S, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 288 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 | robot_states = {"current_mode": 1, "current_body_control": 2, "current_actions": [], "rx_rate_hz": 1 / TICK_S} | Assignment / annotation | Updates robot_states from {'current_mode': 1, 'current_body_control': 2, 'current_actions': [], 'rx_rate_hz': 1 / TICK_S}. | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | robot_states |
| 290 | odometer = {"x": 0.0, "y": 0.0, "theta": 0.0, "rx_rate_hz": 1 / TICK_S} | Assignment / annotation | Updates odometer from {'x': 0.0, 'y': 0.0, 'theta': 0.0, 'rx_rate_hz': 1 / TICK_S}. | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | odometer |
| 291 | self.cache.put(topics.low_state, json.dumps(low_state)) | Function or method call | Applies self.cache.put to topics.low_state, json.dumps(low_state). | Runs when MockFeed._publish_robot reaches the expression. | self.cache.put |
| 292 | self.cache.put(topics.robot_states, json.dumps(robot_states)) | Function or method call | Applies self.cache.put to topics.robot_states, json.dumps(robot_states). | Runs when MockFeed._publish_robot reaches the expression. | self.cache.put |
| 293 | self.cache.put(topics.odometer, json.dumps(odometer)) | Function or method call | Applies self.cache.put to topics.odometer, json.dumps(odometer). | Runs when MockFeed._publish_robot reaches the expression. | self.cache.put |
| 294 | if now - self._last_fall_publish &gt;= 1.0: | Conditional | Checks now - self._last_fall_publish &gt;= 1.0. | Only the matching branch executes in MockFeed._publish_robot. | Branch body |
| 295 | self._last_fall_publish = now | Assignment / annotation | Updates self._last_fall_publish from now. | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | self._last_fall_publish |
| 296 | self.cache.put( | Function or method call | Applies self.cache.put to topics.fall_down, json.dumps({'fall_down_state': 0, 'is_recovery_available': False, 'rx_rate_hz': 1.0}). | Runs when MockFeed._publish_robot reaches the expression. | self.cache.put |
| 297 | topics.fall_down, | Statement / continuation | Contributes topics.fall_down, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 298 | json.dumps({"fall_down_state": 0, "is_recovery_available": False, "rx_rate_hz": 1.0}), | Function or method call | Applies json.dumps to {'fall_down_state': 0, 'is_recovery_available': False, 'rx_rate_hz': 1.0}. | Runs when MockFeed._publish_robot reaches the expression. | json.dumps |
| 299 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | # Simulated battery (labelled MOCK like every mock value): drains 1 % per 5 minutes from 86 %. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 301 | percent = max(5.0, 86.0 - t / 300.0) | Assignment / annotation | Updates percent from max(5.0, 86.0 - t / 300.0). | Evaluated in MockFeed._publish_robot; state changes may affect later calls. | percent |
| 302 | self.cache.put( | Function or method call | Applies self.cache.put to topics.battery, json.dumps({'percent': round(percent, 1), 'voltage': round(42.0 + 8.4 * percent / 100.0, 2), 'current': round(-6.0 - 0.4 * math.…. | Runs when MockFeed._publish_robot reaches the expression. | self.cache.put |
| 303 | topics.battery, | Statement / continuation | Contributes topics.battery, to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 304 | json.dumps({"percent": round(percent, 1), "voltage": round(42.0 + 8.4 * percent / 100.0, 2), | Function or method call | Applies json.dumps to {'percent': round(percent, 1), 'voltage': round(42.0 + 8.4 * percent / 100.0, 2), 'current': round(-6.0 - 0.4 * math.sin(t / 9.0), 2), 'temperat…. | Runs when MockFeed._publish_robot reaches the expression. | json.dumps |
| 305 | "current": round(-6.0 - 0.4 * math.sin(t / 9.0), 2), "temperature": 31.0, "charging": False, | Function or method call | Applies round to -6.0 - 0.4 * math.sin(t / 9.0), 2. | Runs when MockFeed._publish_robot reaches the expression. | round |
| 306 | "rx_rate_hz": 1.0}), | Statement / continuation | Contributes "rx_rate_hz": 1.0}), to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_robot; effects depend on adjacent lines. | Enclosing construct |
| 307 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | def _publish_chat(self, now: float) -&gt; None: | Function definition | Binds _publish_chat with arguments self, now: float . | Defines the callable during module or class initialization; body runs on invocation. | _publish_chat |
| 310 | """A short scripted exchange every MOCK_CHAT_PERIOD_S (demo scenario only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 311 | if self._settings.mock_scenario != "demo": | Conditional | Checks self._settings.mock_scenario != 'demo'. | Only the matching branch executes in MockFeed._publish_chat. | Branch body |
| 312 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 313 | if self._last_chat is not None and now - self._last_chat &lt; MOCK_CHAT_PERIOD_S: | Conditional | Checks self._last_chat is not None and now - self._last_chat &lt; MOCK_CHAT_PERIOD_S. | Only the matching branch executes in MockFeed._publish_chat. | Branch body |
| 314 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 315 | self._last_chat = now | Assignment / annotation | Updates self._last_chat from now. | Evaluated in MockFeed._publish_chat; state changes may affect later calls. | self._last_chat |
| 316 | self._chat_round += 1 | Assignment / annotation | Updates self._chat_round from 1. | Evaluated in MockFeed._publish_chat; state changes may affect later calls. | self._chat_round |
| 317 | for i, (user, text) in enumerate(MOCK_CHAT): | Iteration | Binds (i, (user, text)) for members of enumerate(MOCK_CHAT). | Repeats the enclosed operations in MockFeed._publish_chat. | Loop body |
| 318 | self.subtitles.add( | Function or method call | Applies self.subtitles.add to {'text': text, 'user_id': user, 'language': 'en', 'round_id': self._chat_round, 'seq': i, 'definite': True}. | Runs when MockFeed._publish_chat reaches the expression. | self.subtitles.add |
| 319 | {"text": text, "user_id": user, "language": "en", "round_id": self._chat_round, "seq": i, "definite": True} | Statement / continuation | Contributes {"text": text, "user_id": user, "language": "en", "round_id": self._chat_round, "seq": i, "definite": True} to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._publish_chat; effects depend on adjacent lines. | Enclosing construct |
| 320 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | def _publish_teleop(self) -&gt; None: | Function definition | Binds _publish_teleop with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _publish_teleop |
| 323 | self.cache.put(self._settings.topics.teleop_status, json.dumps(self.core.decision)) | Function or method call | Applies self.cache.put to self._settings.topics.teleop_status, json.dumps(self.core.decision). | Runs when MockFeed._publish_teleop reaches the expression. | self.cache.put |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | def _enter(self, phase: str) -&gt; bool: | Function definition | Binds _enter with arguments self, phase: str . | Defines the callable during module or class initialization; body runs on invocation. | _enter |
| 326 | """Returns True on the first tick of a new demo phase.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 327 | if self._demo_phase == phase: | Conditional | Checks self._demo_phase == phase. | Only the matching branch executes in MockFeed._enter. | Branch body |
| 328 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 329 | self._demo_phase = phase | Assignment / annotation | Updates self._demo_phase from phase. | Evaluated in MockFeed._enter; state changes may affect later calls. | self._demo_phase |
| 330 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | def _drive_demo(self, t: float) -&gt; None: | Function definition | Binds _drive_demo with arguments self, t: float . | Defines the callable during module or class initialization; body runs on invocation. | _drive_demo |
| 333 | """Scripted fake operator cycling through every teleop state. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | 0-3 s   idle               -&gt; NO_COMMAND | Statement / continuation | Contributes 0-3 s idle -&gt; NO_COMMAND to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 336 | 3-15 s  deadman + commands -&gt; VALID_DRY_RUN (one limit rejection) | Statement / continuation | Contributes 3-15 s deadman + commands -&gt; VALID_DRY_RUN (one limit rejection) to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 337 | 15-18 s commands stop      -&gt; WATCHDOG_TIMEOUT | Statement / continuation | Contributes 15-18 s commands stop -&gt; WATCHDOG_TIMEOUT to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 338 | 18-22 s deadman released   -&gt; DEADMAN_NOT_HELD | Statement / continuation | Contributes 18-22 s deadman released -&gt; DEADMAN_NOT_HELD to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 339 | 22-30 s execute requested  -&gt; VALID_EXECUTION_REQUEST_DRY_RUN | Statement / continuation | Contributes 22-30 s execute requested -&gt; VALID_EXECUTION_REQUEST_DRY_RUN to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 340 | 30-34 s status dropout     -&gt; STALE in the UI | Statement / continuation | Contributes 30-34 s status dropout -&gt; STALE in the UI to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 341 | 34-40 s idle | Statement / continuation | Contributes 34-40 s idle to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 342 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 343 | defaults = self._settings.teleop_defaults | Assignment / annotation | Updates defaults from self._settings.teleop_defaults. | Evaluated in MockFeed._drive_demo; state changes may affect later calls. | defaults |
| 344 | self._teleop_dropout = False | Assignment / annotation | Updates self._teleop_dropout from False. | Evaluated in MockFeed._drive_demo; state changes may affect later calls. | self._teleop_dropout |
| 345 | if t &lt; 3.0: | Conditional | Checks t &lt; 3.0. | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 346 | if self._enter("idle"): | Conditional | Checks self._enter('idle'). | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 347 | self.core = MockTeleopCore(self._settings) | Assignment / annotation | Updates self.core from MockTeleopCore(self._settings). | Evaluated in MockFeed._drive_demo; state changes may affect later calls. | self.core |
| 348 | elif t &lt; 15.0: | Conditional | Checks t &lt; 15.0. | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 349 | if self._enter("drive"): | Conditional | Checks self._enter('drive'). | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 350 | self.core.set_deadman(True) | Function or method call | Applies self.core.set_deadman to True. | Runs when MockFeed._drive_demo reaches the expression. | self.core.set_deadman |
| 351 | if 14.0 &lt;= t &lt; 14.3: | Conditional | Checks 14.0 &lt;= t &lt; 14.3. | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 352 | self.core.accept(1.60, 0.0, 0.0)  # deliberately out of limits | Function or method call | Applies self.core.accept to 1.6, 0.0, 0.0. | Runs when MockFeed._drive_demo reaches the expression. | self.core.accept |
| 353 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 354 | self._send_wave(t, defaults) | Function or method call | Applies self._send_wave to t, defaults. | Runs when MockFeed._drive_demo reaches the expression. | self._send_wave |
| 355 | elif t &lt; 18.0: | Conditional | Checks t &lt; 18.0. | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 356 | self._enter("watchdog") | Function or method call | Applies self._enter to 'watchdog'. | Runs when MockFeed._drive_demo reaches the expression. | self._enter |
| 357 | elif t &lt; 22.0: | Conditional | Checks t &lt; 22.0. | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 358 | if self._enter("deadman_released"): | Conditional | Checks self._enter('deadman_released'). | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 359 | self.core.set_deadman(False) | Function or method call | Applies self.core.set_deadman to False. | Runs when MockFeed._drive_demo reaches the expression. | self.core.set_deadman |
| 360 | self._send_wave(t, defaults) | Function or method call | Applies self._send_wave to t, defaults. | Runs when MockFeed._drive_demo reaches the expression. | self._send_wave |
| 361 | elif t &lt; 30.0: | Conditional | Checks t &lt; 30.0. | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 362 | if self._enter("execute_requested"): | Conditional | Checks self._enter('execute_requested'). | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 363 | self.core.set_deadman(True) | Function or method call | Applies self.core.set_deadman to True. | Runs when MockFeed._drive_demo reaches the expression. | self.core.set_deadman |
| 364 | self.core.set_execute_requested(True) | Function or method call | Applies self.core.set_execute_requested to True. | Runs when MockFeed._drive_demo reaches the expression. | self.core.set_execute_requested |
| 365 | self._send_wave(t, defaults) | Function or method call | Applies self._send_wave to t, defaults. | Runs when MockFeed._drive_demo reaches the expression. | self._send_wave |
| 366 | elif t &lt; 34.0: | Conditional | Checks t &lt; 34.0. | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 367 | if self._enter("dropout"): | Conditional | Checks self._enter('dropout'). | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 368 | self.core.set_execute_requested(False) | Function or method call | Applies self.core.set_execute_requested to False. | Runs when MockFeed._drive_demo reaches the expression. | self.core.set_execute_requested |
| 369 | self._teleop_dropout = True | Assignment / annotation | Updates self._teleop_dropout from True. | Evaluated in MockFeed._drive_demo; state changes may affect later calls. | self._teleop_dropout |
| 370 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MockFeed._drive_demo; effects depend on adjacent lines. | Enclosing construct |
| 371 | if self._enter("idle_tail"): | Conditional | Checks self._enter('idle_tail'). | Only the matching branch executes in MockFeed._drive_demo. | Branch body |
| 372 | self.core.set_deadman(False) | Function or method call | Applies self.core.set_deadman to False. | Runs when MockFeed._drive_demo reaches the expression. | self.core.set_deadman |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | def _send_wave(self, t: float, defaults: Any) -&gt; None: | Function definition | Binds _send_wave with arguments self, t: float, defaults: Any . | Defines the callable during module or class initialization; body runs on invocation. | _send_wave |
| 375 | self.core.accept( | Function or method call | Applies self.core.accept to round(defaults.vx * math.sin(2 * math.pi * t / 6.0), 4), round(defaults.vy * math.sin(2 * math.pi * t / 9.0), 4), round(defaults.vyaw * math.cos…. | Runs when MockFeed._send_wave reaches the expression. | self.core.accept |
| 376 | round(defaults.vx * math.sin(2 * math.pi * t / 6.0), 4), | Function or method call | Applies round to defaults.vx * math.sin(2 * math.pi * t / 6.0), 4. | Runs when MockFeed._send_wave reaches the expression. | round |
| 377 | round(defaults.vy * math.sin(2 * math.pi * t / 9.0), 4), | Function or method call | Applies round to defaults.vy * math.sin(2 * math.pi * t / 9.0), 4. | Runs when MockFeed._send_wave reaches the expression. | round |
| 378 | round(defaults.vyaw * math.cos(2 * math.pi * t / 7.0), 4), | Function or method call | Applies round to defaults.vyaw * math.cos(2 * math.pi * t / 7.0), 4. | Runs when MockFeed._send_wave reaches the expression. | round |
| 379 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-4983490160a7bd"></a>

#### 10.297 Booster_T2/dashboard/backend/app/robots/booster_t2/motion_catalog.py

- Package and format — · python · dashboard Python service. 216 lines.
- Role Booster T2 motion catalog for the Motions page..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/tests/test_booster_action_interface.py](part_045.md#f-e2e7fd69426624), [Booster_T2/dashboard/backend/tests/test_booster_sdk_motion_wiring.py](part_045.md#f-1eac67a6508c79), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions.py](part_047.md#f-f87a2d2cf9b2d7).
- Definitions T2Support L23, MotionAction L38.

**Original source with line numbers**

```python
    1  """Booster T2 motion catalog for the Motions page.
    2  
    3  Every entry is a real Booster Robotics SDK 1.7.3 call (B1LocoClient) as
    4  classified by this project: the Section 24 extended action catalog
    5  (`build/booster_extended_action_catalog --json`), the posture (Section 12),
    6  built-in action (Section 20), head (Section 18), end-effector capability
    7  (Section 21), gripper (Section 22), dexterous hand (Section 23) and trained
    8  trajectory (Section 27) modules. Nothing here is invented: actions the T2
    9  does not support are listed as such, and tests/test_motions.py checks the
   10  support states against the C++ catalog when it is built.
   11  
   12  Supported entries can execute through the configured Booster action port.
   13  Unsupported entries and actions missing required artifacts remain blocked.
   14  """
   15  
   16  from __future__ import annotations
   17  
   18  from dataclasses import dataclass
   19  from enum import Enum
   20  from typing import Optional
   21  
   22  
   23  class T2Support(str, Enum):
   24      """T2 support class of a catalog action. Booster-specific: reported to the
   25      dashboard only as the action's ``extensions["t2_support"]`` (Stage 16)."""
   26  
   27      SUPPORTED = "SUPPORTED"
   28      NOT_T2_SUPPORTED = "NOT_T2_SUPPORTED"
   29      CONFIGURATION_DEPENDENT = "CONFIGURATION_DEPENDENT"
   30      REQUIRES_ARTIFACT = "REQUIRES_ARTIFACT"
   31      EXCLUDED_BY_POLICY = "EXCLUDED_BY_POLICY"
   32  
   33  # The robot this catalog describes; its records and dry runs belong to it.
   34  CATALOG_ROBOT_ID = "booster_t2"
   35  
   36  
   37  @dataclass(frozen=True)
   38  class MotionAction:
   39      id: str
   40      label: str
   41      category: str
   42      group: str
   43      description: str
   44      sdk_call: str
   45      support: T2Support
   46      section: str
   47      # Key in the C++ Section 24 catalog, used by the drift test.
   48      catalog_key: Optional[str] = None
   49      requirement: Optional[str] = None
   50      hazard: Optional[str] = None
   51      # Name of the one numeric request parameter this action needs, if any.
   52      param: Optional[str] = None
   53  
   54  
   55  CATEGORIES: tuple[tuple[str, str], ...] = (
   56      ("posture", "Posture"),
   57      ("builtin", "Built-in Actions"),
   58      ("head", "Head"),
   59      ("arms", "Arms"),
   60      ("gripper", "Gripper"),
   61      ("dexterous_hand", "Dexterous Hand"),
   62      ("trajectory", "Custom Trajectory"),
   63  )
   64  
   65  S = T2Support
   66  GRIPPER_REQ = "Gripper end effector installed (JZ / YS gripper variant)"
   67  HAND_REQ = "Dexterous hand installed and hand type verified (Section 23)"
   68  ARTIFACT_REQ = "Trained trajectory artifact (model + parameters) required"
   69  
   70  MOTION_CATALOG: tuple[MotionAction, ...] = (
   71      # -- posture ------------------------------------------------------------
   72      MotionAction("mode_prepare", "Prepare (Stand)", "posture", "Robot Modes",
   73                   "Two-foot standing posture before walking",
   74                   "ChangeMode(RobotMode::kPrepare)", S.SUPPORTED, "Section 12"),
   75      MotionAction("mode_walking", "Walking Mode", "posture", "Robot Modes",
   76                   "Enable locomotion and walking-mode actions",
   77                   "ChangeMode(RobotMode::kWalking)", S.SUPPORTED, "Sections 13-17"),
   78      MotionAction("mode_damping", "Damping", "posture", "Robot Modes",
   79                   "All motors enter damping mode",
   80                   "ChangeMode(RobotMode::kDamping)", S.SUPPORTED, "SDK",
   81                   hazard="Motors go limp: the robot may fall unless supported"),
   82      MotionAction("get_up", "Get Up", "posture", "Transitions",
   83                   "Recover to standing from lying (V1)",
   84                   "GetUp()", S.SUPPORTED, "Section 12", catalog_key="GET_UP_V1"),
   85      MotionAction("get_up_walking", "Get Up → Walking", "posture", "Transitions",
   86                   "Get up and enter walking mode (V1)",
   87                   "GetUpWithMode(RobotMode::kWalking)", S.SUPPORTED, "Section 24",
   88                   catalog_key="GET_UP_WITH_MODE_WALKING_V1"),
   89      MotionAction("lie_down", "Lie Down", "posture", "Transitions",
   90                   "Lower the robot to a lying posture",
   91                   "LieDown()", S.SUPPORTED, "Section 24", catalog_key="LIE_DOWN"),
   92      MotionAction("get_up_soccer", "Get Up → Soccer", "posture", "Transitions",
   93                   "Get up into soccer mode",
   94                   "GetUpWithMode(RobotMode::kSoccer)", S.NOT_T2_SUPPORTED, "Section 24",
   95                   catalog_key="GET_UP_WITH_MODE_SOCCER"),
   96      # -- built-in actions --------------------------------------------------------
   97      MotionAction("wave_hand", "Wave Hand", "builtin", "Gestures",
   98                   "Built-in hand-waving gesture", "WaveHand()", S.SUPPORTED, "Section 20",
   99                   catalog_key="WAVE_HAND"),
  100      MotionAction("handshake", "Handshake", "builtin", "Gestures",
  101                   "Built-in handshake gesture", "Handshake()", S.SUPPORTED, "Section 20",
  102                   catalog_key="HANDSHAKE"),
  103      MotionAction("hand_on_chest", "Hand on Chest Greeting", "builtin", "Gestures",
  104                   "Built-in greeting gesture", "HandOnChestGreeting()", S.SUPPORTED, "Section 20",
  105                   catalog_key="HAND_ON_CHEST_GREETING"),
  106      MotionAction("dance_bow_and_arrow", "Bow and Arrow", "builtin", "Whole-Body Dances",
  107                   "Whole-body dance", "WholeBodyDance(WholeBodyDanceId::kBowAndArrow)",
  108                   S.SUPPORTED, "Section 20", catalog_key="WHOLE_BODY_DANCE",
  109                   hazard="Whole-body motion: clear space around the robot"),
  110      MotionAction("dance_charleston", "Charleston", "builtin", "Whole-Body Dances",
  111                   "Whole-body dance", "WholeBodyDance(WholeBodyDanceId::kCharlestonDance)",
  112                   S.SUPPORTED, "Section 20", catalog_key="WHOLE_BODY_DANCE",
  113                   hazard="Whole-body motion: clear space around the robot"),
  114      MotionAction("dance", "Dance (gesture set)", "builtin", "Whole-Body Dances",
  115                   "SDK Dance() family", "Dance(...)", S.NOT_T2_SUPPORTED, "Section 24",
  116                   catalog_key="DANCE"),
  117      MotionAction("lion_dance", "Lion Dance", "builtin", "Whole-Body Dances",
  118                   "Lion dance prepare / start / move", "LionDancePrepare/Start/Move()",
  119                   S.NOT_T2_SUPPORTED, "Section 24", catalog_key="LION_DANCE_PREPARE"),
  120      MotionAction("shoot", "Shoot", "builtin", "Soccer & Gait",
  121                   "Powerful soccer shot", "Shoot()", S.CONFIGURATION_DEPENDENT, "Section 24",
  122                   catalog_key="SHOOT"),
  123      MotionAction("visual_kick", "Visual Kick", "builtin", "Soccer & Gait",
  124                   "Vision-guided kick", "VisualKick()", S.CONFIGURATION_DEPENDENT, "Section 24",
  125                   catalog_key="VISUAL_KICK"),
  126      MotionAction("wbc_gait_enter", "Enter WBC Gait", "builtin", "Soccer & Gait",
  127                   "Whole-body-control gait", "EnterWBCGait()", S.CONFIGURATION_DEPENDENT,
  128                   "Section 24", catalog_key="ENTER_WBC_GAIT"),
  129      MotionAction("wbc_gait_exit", "Exit WBC Gait", "builtin", "Soccer & Gait",
  130                   "Leave whole-body-control gait", "ExitWBCGait()", S.CONFIGURATION_DEPENDENT,
  131                   "Section 24", catalog_key="EXIT_WBC_GAIT"),
  132      # -- head (RotateHead within the project's ±0.30 rad limits) ----------------
  133      MotionAction("head_center", "Center", "head", "Head Presets",
  134                   "pitch 0.00, yaw 0.00 rad", "RotateHead(0.0, 0.0)", S.SUPPORTED, "Section 18"),
  135      MotionAction("head_yaw_pos", "Yaw +0.30", "head", "Head Presets",
  136                   "yaw +0.30 rad (limit)", "RotateHead(0.0, +0.30)", S.SUPPORTED, "Section 18"),
  137      MotionAction("head_yaw_neg", "Yaw −0.30", "head", "Head Presets",
  138                   "yaw −0.30 rad (limit)", "RotateHead(0.0, -0.30)", S.SUPPORTED, "Section 18"),
  139      MotionAction("head_pitch_pos", "Pitch +0.30", "head", "Head Presets",
  140                   "pitch +0.30 rad (limit)", "RotateHead(+0.30, 0.0)", S.SUPPORTED, "Section 18"),
  141      MotionAction("head_pitch_neg", "Pitch −0.30", "head", "Head Presets",
  142                   "pitch −0.30 rad (limit)", "RotateHead(-0.30, 0.0)", S.SUPPORTED, "Section 18"),
  143      # -- arms (SDK 1.7.3 documents Cartesian hand motion for K1/T1, not T2) -----
  144      MotionAction("hand_ee_move", "Hand End-Effector Move", "arms", "Cartesian Control",
  145                   "Cartesian single-hand motion", "MoveHandEndEffector / V2",
  146                   S.NOT_T2_SUPPORTED, "Section 21"),
  147      MotionAction("dual_hand_ee_move", "Dual-Hand End-Effector Move", "arms", "Cartesian Control",
  148                   "Cartesian dual-hand motion", "MoveDualHandEndEffector",
  149                   S.NOT_T2_SUPPORTED, "Section 21"),
  150      MotionAction("hand_ee_stop", "Stop Hand End-Effector", "arms", "Cartesian Control",
  151                   "Stop the K1/T1 Cartesian planner", "StopHandEndEffector",
  152                   S.NOT_T2_SUPPORTED, "Section 21"),
  153      MotionAction("upper_body_custom", "Upper-Body Custom Control", "arms", "Custom Control",
  154                   "Direct upper-body control", "UpperBodyCustomControl",
  155                   S.EXCLUDED_BY_POLICY, "Section 24", catalog_key="UPPER_BODY_CUSTOM_CONTROL"),
  156      # -- gripper ----------------------------------------------------------------
  157      *(
  158          MotionAction(f"gripper_{verb}_{side}", f"{label} {side.capitalize()}", "gripper",
  159                       "Gripper", f"{label} the {side} gripper (position mode)",
  160                       f"ControlGripper({side.upper()}, POSITION)", S.SUPPORTED, "Section 22",
  161                       requirement=GRIPPER_REQ)
  162          for side in ("left", "right")
  163          for verb, label in (("open", "Open"), ("close", "Close"))
  164      ),
  165      # -- dexterous hand ------------------------------------------------------------
  166      *(
  167          MotionAction(f"hand_{verb}_{side}", f"{label} {side.capitalize()} Hand", "dexterous_hand",
  168                       "Dexterous Hand", f"{label} the {side} hand (all axes)",
  169                       f"ControlDexterousHand({side.upper()}, ...)", S.SUPPORTED, "Section 23",
  170                       requirement=HAND_REQ)
  171          for side in ("left", "right")
  172          for verb, label in (("open", "Open"), ("close", "Close"))
  173      ),
  174      # Same SDK call with every finger at one closure (0 = open, 1 = closed).
  175      *(
  176          MotionAction(f"hand_grasp_{side}", f"Custom Grasp {side.capitalize()} Hand", "dexterous_hand",
  177                       "Dexterous Hand", f"Close all axes of the {side} hand to a set closure (0 open, 1 closed)",
  178                       f"ControlDexterousHand({side.upper()}, finger angles)", S.SUPPORTED, "Section 23",
  179                       requirement=HAND_REQ, param="closure")
  180          for side in ("left", "right")
  181      ),
  182      # -- custom trained trajectory --------------------------------------------------
  183      MotionAction("traj_load", "Load Trajectory", "trajectory", "Lifecycle",
  184                   "Load a custom trained trajectory", "LoadCustomTrainedTraj",
  185                   S.REQUIRES_ARTIFACT, "Section 27", catalog_key="LOAD_CUSTOM_TRAINED_TRAJ",
  186                   requirement=ARTIFACT_REQ),
  187      MotionAction("traj_activate", "Activate Trajectory", "trajectory", "Lifecycle",
  188                   "Run the loaded trajectory", "ActivateCustomTrainedTraj",
  189                   S.REQUIRES_ARTIFACT, "Section 27", catalog_key="ACTIVATE_CUSTOM_TRAINED_TRAJ",
  190                   requirement=ARTIFACT_REQ),
  191      MotionAction("traj_unload", "Unload Trajectory", "trajectory", "Lifecycle",
  192                   "Unload the trajectory", "UnloadCustomTrainedTraj",
  193                   S.REQUIRES_ARTIFACT, "Section 27", catalog_key="UNLOAD_CUSTOM_TRAINED_TRAJ",
  194                   requirement=ARTIFACT_REQ),
  195      MotionAction("traj_status", "Trajectory Status", "trajectory", "Lifecycle",
  196                   "Query trained trajectory status (read-only)", "GetTrainedTrajStatus",
  197                   S.SUPPORTED, "Section 27", catalog_key="GET_TRAINED_TRAJ_STATUS"),
  198      MotionAction("traj_record", "Record Trajectory", "trajectory", "Record & Replay",
  199                   "Record a demonstration", "RecordTrajectory",
  200                   S.NOT_T2_SUPPORTED, "Section 24", catalog_key="RECORD_TRAJECTORY"),
  201      MotionAction("traj_replay", "Replay Trajectory", "trajectory", "Record & Replay",
  202                   "Replay a recorded demonstration", "ReplayTrajectory",
  203                   S.NOT_T2_SUPPORTED, "Section 24", catalog_key="REPLAY_TRAJECTORY"),
  204  )
  205  
  206  BY_ID: dict[str, MotionAction] = {a.id: a for a in MOTION_CATALOG}
  207  
  208  # Section 24 C++ catalog state -> dashboard support class.
  209  CPP_STATE_TO_SUPPORT: dict[str, T2Support] = {
  210      "ALREADY_IMPLEMENTED": S.SUPPORTED,
  211      "T2_SUPPORTED": S.SUPPORTED,
  212      "T2_SUPPORTED_REQUIRES_ARTIFACT": S.REQUIRES_ARTIFACT,
  213      "NOT_T2_SUPPORTED": S.NOT_T2_SUPPORTED,
  214      "CONFIGURATION_DEPENDENT": S.CONFIGURATION_DEPENDENT,
  215      "EXCLUDED_BY_POLICY": S.EXCLUDED_BY_POLICY,
  216  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 motion catalog for the Motions page. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Every entry is a real Booster Robotics SDK 1.7.3 call (B1LocoClient) as | Statement / continuation | Contributes Every entry is a real Booster Robotics SDK 1.7.3 call (B1LocoClient) as to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | classified by this project: the Section 24 extended action catalog | Statement / continuation | Contributes classified by this project: the Section 24 extended action catalog to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | (`build/booster_extended_action_catalog --json`), the posture (Section 12), | Statement / continuation | Contributes (`build/booster_extended_action_catalog --json`), the posture (Section 12), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | built-in action (Section 20), head (Section 18), end-effector capability | Statement / continuation | Contributes built-in action (Section 20), head (Section 18), end-effector capability to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | (Section 21), gripper (Section 22), dexterous hand (Section 23) and trained | Statement / continuation | Contributes (Section 21), gripper (Section 22), dexterous hand (Section 23) and trained to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | trajectory (Section 27) modules. Nothing here is invented: actions the T2 | Statement / continuation | Contributes trajectory (Section 27) modules. Nothing here is invented: actions the T2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | does not support are listed as such, and tests/test_motions.py checks the | Statement / continuation | Contributes does not support are listed as such, and tests/test_motions.py checks the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | support states against the C++ catalog when it is built. | Statement / continuation | Contributes support states against the C++ catalog when it is built. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | Supported entries can execute through the configured Booster action port. | Statement / continuation | Contributes Supported entries can execute through the configured Booster action port. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | Unsupported entries and actions missing required artifacts remain blocked. | Statement / continuation | Contributes Unsupported entries and actions missing required artifacts remain blocked. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from enum import Enum | Python import | from enum import Enum | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | class T2Support(str, Enum): | Class definition | Binds T2Support with bases str, Enum. | Class body is evaluated when the definition is reached. | T2Support |
| 24 | """T2 support class of a catalog action. Booster-specific: reported to the | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 25 | dashboard only as the action's ``extensions["t2_support"]`` (Stage 16).""" | Statement / continuation | Contributes dashboard only as the action's ``extensions["t2_support"]`` (Stage 16).""" to the surrounding expression, declaration or configuration. | Interpreted in T2Support; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | SUPPORTED = "SUPPORTED" | Assignment / annotation | Updates SUPPORTED from 'SUPPORTED'. | Evaluated in T2Support; state changes may affect later calls. | SUPPORTED |
| 28 | NOT_T2_SUPPORTED = "NOT_T2_SUPPORTED" | Assignment / annotation | Updates NOT_T2_SUPPORTED from 'NOT_T2_SUPPORTED'. | Evaluated in T2Support; state changes may affect later calls. | NOT_T2_SUPPORTED |
| 29 | CONFIGURATION_DEPENDENT = "CONFIGURATION_DEPENDENT" | Assignment / annotation | Updates CONFIGURATION_DEPENDENT from 'CONFIGURATION_DEPENDENT'. | Evaluated in T2Support; state changes may affect later calls. | CONFIGURATION_DEPENDENT |
| 30 | REQUIRES_ARTIFACT = "REQUIRES_ARTIFACT" | Assignment / annotation | Updates REQUIRES_ARTIFACT from 'REQUIRES_ARTIFACT'. | Evaluated in T2Support; state changes may affect later calls. | REQUIRES_ARTIFACT |
| 31 | EXCLUDED_BY_POLICY = "EXCLUDED_BY_POLICY" | Assignment / annotation | Updates EXCLUDED_BY_POLICY from 'EXCLUDED_BY_POLICY'. | Evaluated in T2Support; state changes may affect later calls. | EXCLUDED_BY_POLICY |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | # The robot this catalog describes; its records and dry runs belong to it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | CATALOG_ROBOT_ID = "booster_t2" | Assignment / annotation | Updates CATALOG_ROBOT_ID from 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | CATALOG_ROBOT_ID |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 38 | class MotionAction: | Class definition | Binds MotionAction with bases object. | Class body is evaluated when the definition is reached. | MotionAction |
| 39 | id: str | Assignment / annotation | Updates id from (annotation only). | Evaluated in MotionAction; state changes may affect later calls. | id |
| 40 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in MotionAction; state changes may affect later calls. | label |
| 41 | category: str | Assignment / annotation | Updates category from (annotation only). | Evaluated in MotionAction; state changes may affect later calls. | category |
| 42 | group: str | Assignment / annotation | Updates group from (annotation only). | Evaluated in MotionAction; state changes may affect later calls. | group |
| 43 | description: str | Assignment / annotation | Updates description from (annotation only). | Evaluated in MotionAction; state changes may affect later calls. | description |
| 44 | sdk_call: str | Assignment / annotation | Updates sdk_call from (annotation only). | Evaluated in MotionAction; state changes may affect later calls. | sdk_call |
| 45 | support: T2Support | Assignment / annotation | Updates support from (annotation only). | Evaluated in MotionAction; state changes may affect later calls. | support |
| 46 | section: str | Assignment / annotation | Updates section from (annotation only). | Evaluated in MotionAction; state changes may affect later calls. | section |
| 47 | # Key in the C++ Section 24 catalog, used by the drift test. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | catalog_key: Optional[str] = None | Assignment / annotation | Updates catalog_key from None. | Evaluated in MotionAction; state changes may affect later calls. | catalog_key |
| 49 | requirement: Optional[str] = None | Assignment / annotation | Updates requirement from None. | Evaluated in MotionAction; state changes may affect later calls. | requirement |
| 50 | hazard: Optional[str] = None | Assignment / annotation | Updates hazard from None. | Evaluated in MotionAction; state changes may affect later calls. | hazard |
| 51 | # Name of the one numeric request parameter this action needs, if any. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | param: Optional[str] = None | Assignment / annotation | Updates param from None. | Evaluated in MotionAction; state changes may affect later calls. | param |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | CATEGORIES: tuple[tuple[str, str], ...] = ( | Assignment / annotation | Updates CATEGORIES from (('posture', 'Posture'), ('builtin', 'Built-in Actions'), ('head', 'Head'), ('arms', 'Arms'), ('gripper', 'Gripper'), ('dexterous_hand', 'Dexterous Hand'), ('t…. | Evaluated in module / file scope; state changes may affect later calls. | CATEGORIES |
| 56 | ("posture", "Posture"), | Statement / continuation | Contributes ("posture", "Posture"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | ("builtin", "Built-in Actions"), | Statement / continuation | Contributes ("builtin", "Built-in Actions"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | ("head", "Head"), | Statement / continuation | Contributes ("head", "Head"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ("arms", "Arms"), | Statement / continuation | Contributes ("arms", "Arms"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ("gripper", "Gripper"), | Statement / continuation | Contributes ("gripper", "Gripper"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ("dexterous_hand", "Dexterous Hand"), | Statement / continuation | Contributes ("dexterous_hand", "Dexterous Hand"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ("trajectory", "Custom Trajectory"), | Statement / continuation | Contributes ("trajectory", "Custom Trajectory"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | S = T2Support | Assignment / annotation | Updates S from T2Support. | Evaluated in module / file scope; state changes may affect later calls. | S |
| 66 | GRIPPER_REQ = "Gripper end effector installed (JZ / YS gripper variant)" | Assignment / annotation | Updates GRIPPER_REQ from 'Gripper end effector installed (JZ / YS gripper variant)'. | Evaluated in module / file scope; state changes may affect later calls. | GRIPPER_REQ |
| 67 | HAND_REQ = "Dexterous hand installed and hand type verified (Section 23)" | Assignment / annotation | Updates HAND_REQ from 'Dexterous hand installed and hand type verified (Section 23)'. | Evaluated in module / file scope; state changes may affect later calls. | HAND_REQ |
| 68 | ARTIFACT_REQ = "Trained trajectory artifact (model + parameters) required" | Assignment / annotation | Updates ARTIFACT_REQ from 'Trained trajectory artifact (model + parameters) required'. | Evaluated in module / file scope; state changes may affect later calls. | ARTIFACT_REQ |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | MOTION_CATALOG: tuple[MotionAction, ...] = ( | Assignment / annotation | Updates MOTION_CATALOG from (MotionAction('mode_prepare', 'Prepare (Stand)', 'posture', 'Robot Modes', 'Two-foot standing posture before walking', 'ChangeMode(RobotMode::kPrepare)', S.SUP…. | Evaluated in module / file scope; state changes may affect later calls. | MOTION_CATALOG |
| 71 | # -- posture ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | MotionAction("mode_prepare", "Prepare (Stand)", "posture", "Robot Modes", | Function or method call | Applies MotionAction to 'mode_prepare', 'Prepare (Stand)', 'posture', 'Robot Modes', 'Two-foot standing posture before walking', 'ChangeMode(RobotMode::kPrepare)', S.SU…. | Runs when module / file scope reaches the expression. | MotionAction |
| 73 | "Two-foot standing posture before walking", | Statement / continuation | Contributes "Two-foot standing posture before walking", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "ChangeMode(RobotMode::kPrepare)", S.SUPPORTED, "Section 12"), | Statement / continuation | Contributes "ChangeMode(RobotMode::kPrepare)", S.SUPPORTED, "Section 12"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | MotionAction("mode_walking", "Walking Mode", "posture", "Robot Modes", | Function or method call | Applies MotionAction to 'mode_walking', 'Walking Mode', 'posture', 'Robot Modes', 'Enable locomotion and walking-mode actions', 'ChangeMode(RobotMode::kWalking)', S.SUP…. | Runs when module / file scope reaches the expression. | MotionAction |
| 76 | "Enable locomotion and walking-mode actions", | Statement / continuation | Contributes "Enable locomotion and walking-mode actions", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | "ChangeMode(RobotMode::kWalking)", S.SUPPORTED, "Sections 13-17"), | Statement / continuation | Contributes "ChangeMode(RobotMode::kWalking)", S.SUPPORTED, "Sections 13-17"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | MotionAction("mode_damping", "Damping", "posture", "Robot Modes", | Function or method call | Applies MotionAction to 'mode_damping', 'Damping', 'posture', 'Robot Modes', 'All motors enter damping mode', 'ChangeMode(RobotMode::kDamping)', S.SUPPORTED, 'SDK'. | Runs when module / file scope reaches the expression. | MotionAction |
| 79 | "All motors enter damping mode", | Statement / continuation | Contributes "All motors enter damping mode", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | "ChangeMode(RobotMode::kDamping)", S.SUPPORTED, "SDK", | Statement / continuation | Contributes "ChangeMode(RobotMode::kDamping)", S.SUPPORTED, "SDK", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | hazard="Motors go limp: the robot may fall unless supported"), | Statement / continuation | Contributes hazard="Motors go limp: the robot may fall unless supported"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | MotionAction("get_up", "Get Up", "posture", "Transitions", | Function or method call | Applies MotionAction to 'get_up', 'Get Up', 'posture', 'Transitions', 'Recover to standing from lying (V1)', 'GetUp()', S.SUPPORTED, 'Section 12'. | Runs when module / file scope reaches the expression. | MotionAction |
| 83 | "Recover to standing from lying (V1)", | Statement / continuation | Contributes "Recover to standing from lying (V1)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | "GetUp()", S.SUPPORTED, "Section 12", catalog_key="GET_UP_V1"), | Statement / continuation | Contributes "GetUp()", S.SUPPORTED, "Section 12", catalog_key="GET_UP_V1"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | MotionAction("get_up_walking", "Get Up → Walking", "posture", "Transitions", | Function or method call | Applies MotionAction to 'get_up_walking', 'Get Up → Walking', 'posture', 'Transitions', 'Get up and enter walking mode (V1)', 'GetUpWithMode(RobotMode::kWalking)', S.SU…. | Runs when module / file scope reaches the expression. | MotionAction |
| 86 | "Get up and enter walking mode (V1)", | Statement / continuation | Contributes "Get up and enter walking mode (V1)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | "GetUpWithMode(RobotMode::kWalking)", S.SUPPORTED, "Section 24", | Statement / continuation | Contributes "GetUpWithMode(RobotMode::kWalking)", S.SUPPORTED, "Section 24", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | catalog_key="GET_UP_WITH_MODE_WALKING_V1"), | Statement / continuation | Contributes catalog_key="GET_UP_WITH_MODE_WALKING_V1"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | MotionAction("lie_down", "Lie Down", "posture", "Transitions", | Function or method call | Applies MotionAction to 'lie_down', 'Lie Down', 'posture', 'Transitions', 'Lower the robot to a lying posture', 'LieDown()', S.SUPPORTED, 'Section 24'. | Runs when module / file scope reaches the expression. | MotionAction |
| 90 | "Lower the robot to a lying posture", | Statement / continuation | Contributes "Lower the robot to a lying posture", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | "LieDown()", S.SUPPORTED, "Section 24", catalog_key="LIE_DOWN"), | Statement / continuation | Contributes "LieDown()", S.SUPPORTED, "Section 24", catalog_key="LIE_DOWN"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | MotionAction("get_up_soccer", "Get Up → Soccer", "posture", "Transitions", | Function or method call | Applies MotionAction to 'get_up_soccer', 'Get Up → Soccer', 'posture', 'Transitions', 'Get up into soccer mode', 'GetUpWithMode(RobotMode::kSoccer)', S.NOT_T2_SUPPORTED…. | Runs when module / file scope reaches the expression. | MotionAction |
| 93 | "Get up into soccer mode", | Statement / continuation | Contributes "Get up into soccer mode", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | "GetUpWithMode(RobotMode::kSoccer)", S.NOT_T2_SUPPORTED, "Section 24", | Statement / continuation | Contributes "GetUpWithMode(RobotMode::kSoccer)", S.NOT_T2_SUPPORTED, "Section 24", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | catalog_key="GET_UP_WITH_MODE_SOCCER"), | Statement / continuation | Contributes catalog_key="GET_UP_WITH_MODE_SOCCER"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | # -- built-in actions -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | MotionAction("wave_hand", "Wave Hand", "builtin", "Gestures", | Function or method call | Applies MotionAction to 'wave_hand', 'Wave Hand', 'builtin', 'Gestures', 'Built-in hand-waving gesture', 'WaveHand()', S.SUPPORTED, 'Section 20'. | Runs when module / file scope reaches the expression. | MotionAction |
| 98 | "Built-in hand-waving gesture", "WaveHand()", S.SUPPORTED, "Section 20", | Statement / continuation | Contributes "Built-in hand-waving gesture", "WaveHand()", S.SUPPORTED, "Section 20", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | catalog_key="WAVE_HAND"), | Statement / continuation | Contributes catalog_key="WAVE_HAND"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | MotionAction("handshake", "Handshake", "builtin", "Gestures", | Function or method call | Applies MotionAction to 'handshake', 'Handshake', 'builtin', 'Gestures', 'Built-in handshake gesture', 'Handshake()', S.SUPPORTED, 'Section 20'. | Runs when module / file scope reaches the expression. | MotionAction |
| 101 | "Built-in handshake gesture", "Handshake()", S.SUPPORTED, "Section 20", | Statement / continuation | Contributes "Built-in handshake gesture", "Handshake()", S.SUPPORTED, "Section 20", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | catalog_key="HANDSHAKE"), | Statement / continuation | Contributes catalog_key="HANDSHAKE"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | MotionAction("hand_on_chest", "Hand on Chest Greeting", "builtin", "Gestures", | Function or method call | Applies MotionAction to 'hand_on_chest', 'Hand on Chest Greeting', 'builtin', 'Gestures', 'Built-in greeting gesture', 'HandOnChestGreeting()', S.SUPPORTED, 'Section 20'. | Runs when module / file scope reaches the expression. | MotionAction |
| 104 | "Built-in greeting gesture", "HandOnChestGreeting()", S.SUPPORTED, "Section 20", | Statement / continuation | Contributes "Built-in greeting gesture", "HandOnChestGreeting()", S.SUPPORTED, "Section 20", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | catalog_key="HAND_ON_CHEST_GREETING"), | Statement / continuation | Contributes catalog_key="HAND_ON_CHEST_GREETING"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | MotionAction("dance_bow_and_arrow", "Bow and Arrow", "builtin", "Whole-Body Dances", | Function or method call | Applies MotionAction to 'dance_bow_and_arrow', 'Bow and Arrow', 'builtin', 'Whole-Body Dances', 'Whole-body dance', 'WholeBodyDance(WholeBodyDanceId::kBowAndArrow)', S.…. | Runs when module / file scope reaches the expression. | MotionAction |
| 107 | "Whole-body dance", "WholeBodyDance(WholeBodyDanceId::kBowAndArrow)", | Statement / continuation | Contributes "Whole-body dance", "WholeBodyDance(WholeBodyDanceId::kBowAndArrow)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | S.SUPPORTED, "Section 20", catalog_key="WHOLE_BODY_DANCE", | Statement / continuation | Contributes S.SUPPORTED, "Section 20", catalog_key="WHOLE_BODY_DANCE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | hazard="Whole-body motion: clear space around the robot"), | Statement / continuation | Contributes hazard="Whole-body motion: clear space around the robot"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | MotionAction("dance_charleston", "Charleston", "builtin", "Whole-Body Dances", | Function or method call | Applies MotionAction to 'dance_charleston', 'Charleston', 'builtin', 'Whole-Body Dances', 'Whole-body dance', 'WholeBodyDance(WholeBodyDanceId::kCharlestonDance)', S.SU…. | Runs when module / file scope reaches the expression. | MotionAction |
| 111 | "Whole-body dance", "WholeBodyDance(WholeBodyDanceId::kCharlestonDance)", | Statement / continuation | Contributes "Whole-body dance", "WholeBodyDance(WholeBodyDanceId::kCharlestonDance)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | S.SUPPORTED, "Section 20", catalog_key="WHOLE_BODY_DANCE", | Statement / continuation | Contributes S.SUPPORTED, "Section 20", catalog_key="WHOLE_BODY_DANCE", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | hazard="Whole-body motion: clear space around the robot"), | Statement / continuation | Contributes hazard="Whole-body motion: clear space around the robot"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | MotionAction("dance", "Dance (gesture set)", "builtin", "Whole-Body Dances", | Function or method call | Applies MotionAction to 'dance', 'Dance (gesture set)', 'builtin', 'Whole-Body Dances', 'SDK Dance() family', 'Dance(...)', S.NOT_T2_SUPPORTED, 'Section 24'. | Runs when module / file scope reaches the expression. | MotionAction |
| 115 | "SDK Dance() family", "Dance(...)", S.NOT_T2_SUPPORTED, "Section 24", | Statement / continuation | Contributes "SDK Dance() family", "Dance(...)", S.NOT_T2_SUPPORTED, "Section 24", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | catalog_key="DANCE"), | Statement / continuation | Contributes catalog_key="DANCE"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | MotionAction("lion_dance", "Lion Dance", "builtin", "Whole-Body Dances", | Function or method call | Applies MotionAction to 'lion_dance', 'Lion Dance', 'builtin', 'Whole-Body Dances', 'Lion dance prepare / start / move', 'LionDancePrepare/Start/Move()', S.NOT_T2_SUPPO…. | Runs when module / file scope reaches the expression. | MotionAction |
| 118 | "Lion dance prepare / start / move", "LionDancePrepare/Start/Move()", | Statement / continuation | Contributes "Lion dance prepare / start / move", "LionDancePrepare/Start/Move()", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | S.NOT_T2_SUPPORTED, "Section 24", catalog_key="LION_DANCE_PREPARE"), | Statement / continuation | Contributes S.NOT_T2_SUPPORTED, "Section 24", catalog_key="LION_DANCE_PREPARE"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | MotionAction("shoot", "Shoot", "builtin", "Soccer & Gait", | Function or method call | Applies MotionAction to 'shoot', 'Shoot', 'builtin', 'Soccer & Gait', 'Powerful soccer shot', 'Shoot()', S.CONFIGURATION_DEPENDENT, 'Section 24'. | Runs when module / file scope reaches the expression. | MotionAction |
| 121 | "Powerful soccer shot", "Shoot()", S.CONFIGURATION_DEPENDENT, "Section 24", | Statement / continuation | Contributes "Powerful soccer shot", "Shoot()", S.CONFIGURATION_DEPENDENT, "Section 24", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | catalog_key="SHOOT"), | Statement / continuation | Contributes catalog_key="SHOOT"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | MotionAction("visual_kick", "Visual Kick", "builtin", "Soccer & Gait", | Function or method call | Applies MotionAction to 'visual_kick', 'Visual Kick', 'builtin', 'Soccer & Gait', 'Vision-guided kick', 'VisualKick()', S.CONFIGURATION_DEPENDENT, 'Section 24'. | Runs when module / file scope reaches the expression. | MotionAction |
| 124 | "Vision-guided kick", "VisualKick()", S.CONFIGURATION_DEPENDENT, "Section 24", | Statement / continuation | Contributes "Vision-guided kick", "VisualKick()", S.CONFIGURATION_DEPENDENT, "Section 24", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | catalog_key="VISUAL_KICK"), | Statement / continuation | Contributes catalog_key="VISUAL_KICK"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | MotionAction("wbc_gait_enter", "Enter WBC Gait", "builtin", "Soccer & Gait", | Function or method call | Applies MotionAction to 'wbc_gait_enter', 'Enter WBC Gait', 'builtin', 'Soccer & Gait', 'Whole-body-control gait', 'EnterWBCGait()', S.CONFIGURATION_DEPENDENT, 'Section…. | Runs when module / file scope reaches the expression. | MotionAction |
| 127 | "Whole-body-control gait", "EnterWBCGait()", S.CONFIGURATION_DEPENDENT, | Statement / continuation | Contributes "Whole-body-control gait", "EnterWBCGait()", S.CONFIGURATION_DEPENDENT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | "Section 24", catalog_key="ENTER_WBC_GAIT"), | Statement / continuation | Contributes "Section 24", catalog_key="ENTER_WBC_GAIT"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | MotionAction("wbc_gait_exit", "Exit WBC Gait", "builtin", "Soccer & Gait", | Function or method call | Applies MotionAction to 'wbc_gait_exit', 'Exit WBC Gait', 'builtin', 'Soccer & Gait', 'Leave whole-body-control gait', 'ExitWBCGait()', S.CONFIGURATION_DEPENDENT, 'Sect…. | Runs when module / file scope reaches the expression. | MotionAction |
| 130 | "Leave whole-body-control gait", "ExitWBCGait()", S.CONFIGURATION_DEPENDENT, | Statement / continuation | Contributes "Leave whole-body-control gait", "ExitWBCGait()", S.CONFIGURATION_DEPENDENT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | "Section 24", catalog_key="EXIT_WBC_GAIT"), | Statement / continuation | Contributes "Section 24", catalog_key="EXIT_WBC_GAIT"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | # -- head (RotateHead within the project's ±0.30 rad limits) ---------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | MotionAction("head_center", "Center", "head", "Head Presets", | Function or method call | Applies MotionAction to 'head_center', 'Center', 'head', 'Head Presets', 'pitch 0.00, yaw 0.00 rad', 'RotateHead(0.0, 0.0)', S.SUPPORTED, 'Section 18'. | Runs when module / file scope reaches the expression. | MotionAction |
| 134 | "pitch 0.00, yaw 0.00 rad", "RotateHead(0.0, 0.0)", S.SUPPORTED, "Section 18"), | Statement / continuation | Contributes "pitch 0.00, yaw 0.00 rad", "RotateHead(0.0, 0.0)", S.SUPPORTED, "Section 18"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | MotionAction("head_yaw_pos", "Yaw +0.30", "head", "Head Presets", | Function or method call | Applies MotionAction to 'head_yaw_pos', 'Yaw +0.30', 'head', 'Head Presets', 'yaw +0.30 rad (limit)', 'RotateHead(0.0, +0.30)', S.SUPPORTED, 'Section 18'. | Runs when module / file scope reaches the expression. | MotionAction |
| 136 | "yaw +0.30 rad (limit)", "RotateHead(0.0, +0.30)", S.SUPPORTED, "Section 18"), | Statement / continuation | Contributes "yaw +0.30 rad (limit)", "RotateHead(0.0, +0.30)", S.SUPPORTED, "Section 18"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | MotionAction("head_yaw_neg", "Yaw −0.30", "head", "Head Presets", | Function or method call | Applies MotionAction to 'head_yaw_neg', 'Yaw −0.30', 'head', 'Head Presets', 'yaw −0.30 rad (limit)', 'RotateHead(0.0, -0.30)', S.SUPPORTED, 'Section 18'. | Runs when module / file scope reaches the expression. | MotionAction |
| 138 | "yaw −0.30 rad (limit)", "RotateHead(0.0, -0.30)", S.SUPPORTED, "Section 18"), | Statement / continuation | Contributes "yaw −0.30 rad (limit)", "RotateHead(0.0, -0.30)", S.SUPPORTED, "Section 18"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | MotionAction("head_pitch_pos", "Pitch +0.30", "head", "Head Presets", | Function or method call | Applies MotionAction to 'head_pitch_pos', 'Pitch +0.30', 'head', 'Head Presets', 'pitch +0.30 rad (limit)', 'RotateHead(+0.30, 0.0)', S.SUPPORTED, 'Section 18'. | Runs when module / file scope reaches the expression. | MotionAction |
| 140 | "pitch +0.30 rad (limit)", "RotateHead(+0.30, 0.0)", S.SUPPORTED, "Section 18"), | Statement / continuation | Contributes "pitch +0.30 rad (limit)", "RotateHead(+0.30, 0.0)", S.SUPPORTED, "Section 18"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | MotionAction("head_pitch_neg", "Pitch −0.30", "head", "Head Presets", | Function or method call | Applies MotionAction to 'head_pitch_neg', 'Pitch −0.30', 'head', 'Head Presets', 'pitch −0.30 rad (limit)', 'RotateHead(-0.30, 0.0)', S.SUPPORTED, 'Section 18'. | Runs when module / file scope reaches the expression. | MotionAction |
| 142 | "pitch −0.30 rad (limit)", "RotateHead(-0.30, 0.0)", S.SUPPORTED, "Section 18"), | Statement / continuation | Contributes "pitch −0.30 rad (limit)", "RotateHead(-0.30, 0.0)", S.SUPPORTED, "Section 18"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | # -- arms (SDK 1.7.3 documents Cartesian hand motion for K1/T1, not T2) ----- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | MotionAction("hand_ee_move", "Hand End-Effector Move", "arms", "Cartesian Control", | Function or method call | Applies MotionAction to 'hand_ee_move', 'Hand End-Effector Move', 'arms', 'Cartesian Control', 'Cartesian single-hand motion', 'MoveHandEndEffector / V2', S.NOT_T2_SUPP…. | Runs when module / file scope reaches the expression. | MotionAction |
| 145 | "Cartesian single-hand motion", "MoveHandEndEffector / V2", | Statement / continuation | Contributes "Cartesian single-hand motion", "MoveHandEndEffector / V2", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | S.NOT_T2_SUPPORTED, "Section 21"), | Statement / continuation | Contributes S.NOT_T2_SUPPORTED, "Section 21"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | MotionAction("dual_hand_ee_move", "Dual-Hand End-Effector Move", "arms", "Cartesian Control", | Function or method call | Applies MotionAction to 'dual_hand_ee_move', 'Dual-Hand End-Effector Move', 'arms', 'Cartesian Control', 'Cartesian dual-hand motion', 'MoveDualHandEndEffector', S.NOT_…. | Runs when module / file scope reaches the expression. | MotionAction |
| 148 | "Cartesian dual-hand motion", "MoveDualHandEndEffector", | Statement / continuation | Contributes "Cartesian dual-hand motion", "MoveDualHandEndEffector", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | S.NOT_T2_SUPPORTED, "Section 21"), | Statement / continuation | Contributes S.NOT_T2_SUPPORTED, "Section 21"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | MotionAction("hand_ee_stop", "Stop Hand End-Effector", "arms", "Cartesian Control", | Function or method call | Applies MotionAction to 'hand_ee_stop', 'Stop Hand End-Effector', 'arms', 'Cartesian Control', 'Stop the K1/T1 Cartesian planner', 'StopHandEndEffector', S.NOT_T2_SUPPO…. | Runs when module / file scope reaches the expression. | MotionAction |
| 151 | "Stop the K1/T1 Cartesian planner", "StopHandEndEffector", | Statement / continuation | Contributes "Stop the K1/T1 Cartesian planner", "StopHandEndEffector", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | S.NOT_T2_SUPPORTED, "Section 21"), | Statement / continuation | Contributes S.NOT_T2_SUPPORTED, "Section 21"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | MotionAction("upper_body_custom", "Upper-Body Custom Control", "arms", "Custom Control", | Function or method call | Applies MotionAction to 'upper_body_custom', 'Upper-Body Custom Control', 'arms', 'Custom Control', 'Direct upper-body control', 'UpperBodyCustomControl', S.EXCLUDED_BY…. | Runs when module / file scope reaches the expression. | MotionAction |
| 154 | "Direct upper-body control", "UpperBodyCustomControl", | Statement / continuation | Contributes "Direct upper-body control", "UpperBodyCustomControl", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | S.EXCLUDED_BY_POLICY, "Section 24", catalog_key="UPPER_BODY_CUSTOM_CONTROL"), | Statement / continuation | Contributes S.EXCLUDED_BY_POLICY, "Section 24", catalog_key="UPPER_BODY_CUSTOM_CONTROL"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | # -- gripper ---------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 157 | *( | Statement / continuation | Contributes *( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | MotionAction(f"gripper_{verb}_{side}", f"{label} {side.capitalize()}", "gripper", | Function or method call | Applies MotionAction to f'gripper_{verb}_{side}', f'{label} {side.capitalize()}', 'gripper', 'Gripper', f'{label} the {side} gripper (position mode)', f'ControlGripper(…. | Runs when module / file scope reaches the expression. | MotionAction |
| 159 | "Gripper", f"{label} the {side} gripper (position mode)", | Statement / continuation | Contributes "Gripper", f"{label} the {side} gripper (position mode)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | f"ControlGripper({side.upper()}, POSITION)", S.SUPPORTED, "Section 22", | Function or method call | Applies side.upper to the configured arguments. | Runs when module / file scope reaches the expression. | side.upper |
| 161 | requirement=GRIPPER_REQ) | Statement / continuation | Contributes requirement=GRIPPER_REQ) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | for side in ("left", "right") | Statement / continuation | Contributes for side in ("left", "right") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | for verb, label in (("open", "Open"), ("close", "Close")) | Statement / continuation | Contributes for verb, label in (("open", "Open"), ("close", "Close")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | # -- dexterous hand ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | *( | Statement / continuation | Contributes *( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | MotionAction(f"hand_{verb}_{side}", f"{label} {side.capitalize()} Hand", "dexterous_hand", | Function or method call | Applies MotionAction to f'hand_{verb}_{side}', f'{label} {side.capitalize()} Hand', 'dexterous_hand', 'Dexterous Hand', f'{label} the {side} hand (all axes)', f'Control…. | Runs when module / file scope reaches the expression. | MotionAction |
| 168 | "Dexterous Hand", f"{label} the {side} hand (all axes)", | Statement / continuation | Contributes "Dexterous Hand", f"{label} the {side} hand (all axes)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | f"ControlDexterousHand({side.upper()}, ...)", S.SUPPORTED, "Section 23", | Function or method call | Applies side.upper to the configured arguments. | Runs when module / file scope reaches the expression. | side.upper |
| 170 | requirement=HAND_REQ) | Statement / continuation | Contributes requirement=HAND_REQ) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | for side in ("left", "right") | Statement / continuation | Contributes for side in ("left", "right") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | for verb, label in (("open", "Open"), ("close", "Close")) | Statement / continuation | Contributes for verb, label in (("open", "Open"), ("close", "Close")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | # Same SDK call with every finger at one closure (0 = open, 1 = closed). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | *( | Statement / continuation | Contributes *( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | MotionAction(f"hand_grasp_{side}", f"Custom Grasp {side.capitalize()} Hand", "dexterous_hand", | Function or method call | Applies MotionAction to f'hand_grasp_{side}', f'Custom Grasp {side.capitalize()} Hand', 'dexterous_hand', 'Dexterous Hand', f'Close all axes of the {side} hand to a set…. | Runs when module / file scope reaches the expression. | MotionAction |
| 177 | "Dexterous Hand", f"Close all axes of the {side} hand to a set closure (0 open, 1 closed)", | Statement / continuation | Contributes "Dexterous Hand", f"Close all axes of the {side} hand to a set closure (0 open, 1 closed)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | f"ControlDexterousHand({side.upper()}, finger angles)", S.SUPPORTED, "Section 23", | Function or method call | Applies side.upper to the configured arguments. | Runs when module / file scope reaches the expression. | side.upper |
| 179 | requirement=HAND_REQ, param="closure") | Statement / continuation | Contributes requirement=HAND_REQ, param="closure") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | for side in ("left", "right") | Statement / continuation | Contributes for side in ("left", "right") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | # -- custom trained trajectory -------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | MotionAction("traj_load", "Load Trajectory", "trajectory", "Lifecycle", | Function or method call | Applies MotionAction to 'traj_load', 'Load Trajectory', 'trajectory', 'Lifecycle', 'Load a custom trained trajectory', 'LoadCustomTrainedTraj', S.REQUIRES_ARTIFACT, 'Se…. | Runs when module / file scope reaches the expression. | MotionAction |
| 184 | "Load a custom trained trajectory", "LoadCustomTrainedTraj", | Statement / continuation | Contributes "Load a custom trained trajectory", "LoadCustomTrainedTraj", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | S.REQUIRES_ARTIFACT, "Section 27", catalog_key="LOAD_CUSTOM_TRAINED_TRAJ", | Statement / continuation | Contributes S.REQUIRES_ARTIFACT, "Section 27", catalog_key="LOAD_CUSTOM_TRAINED_TRAJ", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | requirement=ARTIFACT_REQ), | Statement / continuation | Contributes requirement=ARTIFACT_REQ), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | MotionAction("traj_activate", "Activate Trajectory", "trajectory", "Lifecycle", | Function or method call | Applies MotionAction to 'traj_activate', 'Activate Trajectory', 'trajectory', 'Lifecycle', 'Run the loaded trajectory', 'ActivateCustomTrainedTraj', S.REQUIRES_ARTIFACT…. | Runs when module / file scope reaches the expression. | MotionAction |
| 188 | "Run the loaded trajectory", "ActivateCustomTrainedTraj", | Statement / continuation | Contributes "Run the loaded trajectory", "ActivateCustomTrainedTraj", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | S.REQUIRES_ARTIFACT, "Section 27", catalog_key="ACTIVATE_CUSTOM_TRAINED_TRAJ", | Statement / continuation | Contributes S.REQUIRES_ARTIFACT, "Section 27", catalog_key="ACTIVATE_CUSTOM_TRAINED_TRAJ", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | requirement=ARTIFACT_REQ), | Statement / continuation | Contributes requirement=ARTIFACT_REQ), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | MotionAction("traj_unload", "Unload Trajectory", "trajectory", "Lifecycle", | Function or method call | Applies MotionAction to 'traj_unload', 'Unload Trajectory', 'trajectory', 'Lifecycle', 'Unload the trajectory', 'UnloadCustomTrainedTraj', S.REQUIRES_ARTIFACT, 'Section…. | Runs when module / file scope reaches the expression. | MotionAction |
| 192 | "Unload the trajectory", "UnloadCustomTrainedTraj", | Statement / continuation | Contributes "Unload the trajectory", "UnloadCustomTrainedTraj", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | S.REQUIRES_ARTIFACT, "Section 27", catalog_key="UNLOAD_CUSTOM_TRAINED_TRAJ", | Statement / continuation | Contributes S.REQUIRES_ARTIFACT, "Section 27", catalog_key="UNLOAD_CUSTOM_TRAINED_TRAJ", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | requirement=ARTIFACT_REQ), | Statement / continuation | Contributes requirement=ARTIFACT_REQ), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | MotionAction("traj_status", "Trajectory Status", "trajectory", "Lifecycle", | Function or method call | Applies MotionAction to 'traj_status', 'Trajectory Status', 'trajectory', 'Lifecycle', 'Query trained trajectory status (read-only)', 'GetTrainedTrajStatus', S.SUPPORTE…. | Runs when module / file scope reaches the expression. | MotionAction |
| 196 | "Query trained trajectory status (read-only)", "GetTrainedTrajStatus", | Statement / continuation | Contributes "Query trained trajectory status (read-only)", "GetTrainedTrajStatus", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | S.SUPPORTED, "Section 27", catalog_key="GET_TRAINED_TRAJ_STATUS"), | Statement / continuation | Contributes S.SUPPORTED, "Section 27", catalog_key="GET_TRAINED_TRAJ_STATUS"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | MotionAction("traj_record", "Record Trajectory", "trajectory", "Record & Replay", | Function or method call | Applies MotionAction to 'traj_record', 'Record Trajectory', 'trajectory', 'Record & Replay', 'Record a demonstration', 'RecordTrajectory', S.NOT_T2_SUPPORTED, 'Section …. | Runs when module / file scope reaches the expression. | MotionAction |
| 199 | "Record a demonstration", "RecordTrajectory", | Statement / continuation | Contributes "Record a demonstration", "RecordTrajectory", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | S.NOT_T2_SUPPORTED, "Section 24", catalog_key="RECORD_TRAJECTORY"), | Statement / continuation | Contributes S.NOT_T2_SUPPORTED, "Section 24", catalog_key="RECORD_TRAJECTORY"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | MotionAction("traj_replay", "Replay Trajectory", "trajectory", "Record & Replay", | Function or method call | Applies MotionAction to 'traj_replay', 'Replay Trajectory', 'trajectory', 'Record & Replay', 'Replay a recorded demonstration', 'ReplayTrajectory', S.NOT_T2_SUPPORTED, …. | Runs when module / file scope reaches the expression. | MotionAction |
| 202 | "Replay a recorded demonstration", "ReplayTrajectory", | Statement / continuation | Contributes "Replay a recorded demonstration", "ReplayTrajectory", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | S.NOT_T2_SUPPORTED, "Section 24", catalog_key="REPLAY_TRAJECTORY"), | Statement / continuation | Contributes S.NOT_T2_SUPPORTED, "Section 24", catalog_key="REPLAY_TRAJECTORY"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | BY_ID: dict[str, MotionAction] = {a.id: a for a in MOTION_CATALOG} | Assignment / annotation | Updates BY_ID from {a.id: a for a in MOTION_CATALOG}. | Evaluated in module / file scope; state changes may affect later calls. | BY_ID |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | # Section 24 C++ catalog state -&gt; dashboard support class. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | CPP_STATE_TO_SUPPORT: dict[str, T2Support] = { | Assignment / annotation | Updates CPP_STATE_TO_SUPPORT from {'ALREADY_IMPLEMENTED': S.SUPPORTED, 'T2_SUPPORTED': S.SUPPORTED, 'T2_SUPPORTED_REQUIRES_ARTIFACT': S.REQUIRES_ARTIFACT, 'NOT_T2_SUPPORTED': S.NOT_T2_SUPPORTED…. | Evaluated in module / file scope; state changes may affect later calls. | CPP_STATE_TO_SUPPORT |
| 210 | "ALREADY_IMPLEMENTED": S.SUPPORTED, | Statement / continuation | Contributes "ALREADY_IMPLEMENTED": S.SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | "T2_SUPPORTED": S.SUPPORTED, | Statement / continuation | Contributes "T2_SUPPORTED": S.SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | "T2_SUPPORTED_REQUIRES_ARTIFACT": S.REQUIRES_ARTIFACT, | Statement / continuation | Contributes "T2_SUPPORTED_REQUIRES_ARTIFACT": S.REQUIRES_ARTIFACT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | "NOT_T2_SUPPORTED": S.NOT_T2_SUPPORTED, | Statement / continuation | Contributes "NOT_T2_SUPPORTED": S.NOT_T2_SUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | "CONFIGURATION_DEPENDENT": S.CONFIGURATION_DEPENDENT, | Statement / continuation | Contributes "CONFIGURATION_DEPENDENT": S.CONFIGURATION_DEPENDENT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | "EXCLUDED_BY_POLICY": S.EXCLUDED_BY_POLICY, | Statement / continuation | Contributes "EXCLUDED_BY_POLICY": S.EXCLUDED_BY_POLICY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-7eab64a7f8a71c"></a>

#### 10.298 Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py

- Package and format — · python · dashboard Python service. 457 lines.
- Role Booster T2 motion catalog, validation and action dispatch..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_catalog.py](#f-4983490160a7bd), [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/app/robots/identity.py](part_039.md#f-89fd41027f1ac1), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](part_040.md#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7).
- Definitions UnknownMotion L56, MotionRefused L68, to_model L72, MotionService L121, __init__ L59, __str__ L64, __init__ L122, execution L154, catalog L179, _execution_path_check L198, request L207, physical_facts L321, _simulate L339, _merge L371, _record L386, _audit L398, _refresh L414, get L429, reported_actions L434, prerequisites L450, log L454.

**Original source with line numbers**

```python
    1  """Booster T2 motion catalog, validation and action dispatch.
    2  
    3  Dry runs validate only; simulation uses the action port's mock backend.
    4  In ROS mode physical requests pass target/runtime policy, catalog support and
    5  parameter validation, then reach the official SDK through the action port.
    6  SDK acknowledgement and errors are recorded without claiming completion.
    7  """
    8  
    9  from __future__ import annotations
   10  
   11  import math
   12  import threading
   13  import time
   14  from collections import OrderedDict
   15  from typing import Any, Optional
   16  
   17  from app.robots.booster_t2.motion_catalog import BY_ID, CATALOG_ROBOT_ID, CATEGORIES, MOTION_CATALOG, MotionAction, T2Support
   18  from app.models.motions import (
   19      MotionActionModel,
   20      MotionCatalogResponse,
   21      MotionCategory,
   22      MotionCheck,
   23      MotionEvent,
   24      MotionExecution,
   25      MotionMode,
   26      MotionPrerequisite,
   27      MotionRequestRecord,
   28      MotionState,
   29      ReportedActions,
   30  )
   31  from app.models.common import ErrorCode, ExecutionMode, execution_mode_for
   32  from app.models.status import CapabilityState, LinkState, Severity
   33  from app.robots.identity import RobotIdentityError
   34  from app.services.command_guard import ActiveRobotSource, ensure_command_target
   35  from app.services.command_policy import command_kind
   36  from app.services.errors import ApiProblem
   37  from app.services.log_service import LogService
   38  from app.services.physical_policy import PhysicalFacts, deny_all
   39  from app.models.motions import PhysicalPrerequisite
   40  from app.robots.booster_t2.status_service import StatusService
   41  
   42  NO_PORT_DETAIL = "The Booster action interface is not loaded in this backend; requests are validated only."
   43  PHYSICAL_DETAIL = "Physical execution is disabled by policy: no request reaches the robot."
   44  PROTECTED_DETAIL = "Protected: may drop the robot. Dry run only until operator protection exists."
   45  NOT_APPROVED_DETAIL = "Not an approved Booster action: dry run only."
   46  
   47  _AVAILABILITY = {
   48      T2Support.SUPPORTED: (CapabilityState.DRY_RUN, "T2-supported SDK action"),
   49      T2Support.CONFIGURATION_DEPENDENT: (CapabilityState.TEST_LATER, "Depends on robot configuration: test later"),
   50      T2Support.REQUIRES_ARTIFACT: (CapabilityState.NOT_CONFIGURED, "Needs a trained trajectory artifact"),
   51      T2Support.NOT_T2_SUPPORTED: (CapabilityState.UNAVAILABLE, "Not supported on T2 (SDK 1.7.3)"),
   52      T2Support.EXCLUDED_BY_POLICY: (CapabilityState.UNAVAILABLE, "Excluded by project policy"),
   53  }
   54  
   55  
   56  class UnknownMotion(ApiProblem, KeyError):
   57      """HTTP 404 ``NOT_FOUND``: the action is not in this robot's catalog."""
   58  
   59      def __init__(self, action_id: str, robot_id: str) -> None:
   60          super().__init__(
   61              ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=robot_id, details={"action_id": action_id}
   62          )
   63  
   64      def __str__(self) -> str:  # KeyError would quote the message
   65          return self.message
   66  
   67  
   68  class MotionRefused(ApiProblem, RuntimeError):
   69      """A motion request refused by policy or by the action interface (nothing dispatched)."""
   70  
   71  
   72  def to_model(action: MotionAction, port: Any, simulation: bool = False, physical: bool = False) -> MotionActionModel:
   73      availability, detail = _AVAILABILITY[action.support]
   74      modes = [MotionMode.DRY_RUN]
   75      mode_detail: Optional[str] = None
   76      spec = port.spec(action.id) if port is not None else None
   77      protected = spec is not None and spec.hazard.value == "protected"
   78      if action.support == T2Support.SUPPORTED:
   79          if port is None:
   80              mode_detail = NO_PORT_DETAIL
   81          elif spec is None:
   82              mode_detail = NOT_APPROVED_DETAIL
   83          elif spec.hazard.value == "protected" and not physical:
   84              mode_detail = PROTECTED_DETAIL
   85          else:
   86              if simulation and not protected:
   87                  modes.append(MotionMode.SIMULATE)
   88              if physical:
   89                  modes.append(MotionMode.PHYSICAL)
   90      return MotionActionModel(
   91          id=action.id,
   92          label=action.label,
   93          category=action.category,
   94          group=action.group,
   95          description=action.description,
   96          availability=availability,
   97          availability_detail=detail,
   98          requirement=action.requirement,
   99          hazard=action.hazard,
  100          param=action.param,
  101          modes=modes,
  102          mode_detail=mode_detail,
  103          protected=protected,
  104          extensions={"t2_support": action.support.value, "sdk_call": action.sdk_call, "section": action.section},
  105      )
  106  
  107  
  108  # Action-port refusals (by class name: the port package is loaded lazily) -> common errors.
  109  _PORT_ERRORS: dict[str, tuple[ErrorCode, str]] = {
  110      "ActionBusy": (ErrorCode.MOTION_CONFLICT, "busy"),
  111      "RequestIdConflict": (ErrorCode.REQUEST_ID_CONFLICT, "request_id_conflict"),
  112      "ActionNotApproved": (ErrorCode.COMMAND_DISABLED, "not_approved"),
  113      "ActionProtected": (ErrorCode.COMMAND_DISABLED, "protected"),
  114      "PhysicalExecutionDisabled": (ErrorCode.COMMAND_DISABLED, "physical_execution_disabled"),
  115      "ActionInterfaceUnavailable": (ErrorCode.RUNTIME_UNAVAILABLE, "action_interface_unavailable"),
  116  }
  117  
  118  _MS = 1000.0
  119  
  120  
  121  class MotionService:
  122      def __init__(
  123          self,
  124          status: StatusService,
  125          logs: LogService,
  126          registry: ActiveRobotSource,
  127          actions: Any = None,
  128          physical: Any = None,
  129          history: int = 200,
  130      ) -> None:
  131          # The catalog belongs to one robot and is checked against that robot's
  132          # live state: refuse to pair it with another robot's feed.
  133          if status.robot_id != CATALOG_ROBOT_ID:
  134              raise RobotIdentityError(
  135                  f"motion catalog is for {CATALOG_ROBOT_ID}, but the telemetry feed serves {status.robot_id}"
  136              )
  137          self.robot_id = CATALOG_ROBOT_ID
  138          self._status = status
  139          self._logs = logs
  140          self._registry = registry
  141          # The Booster action port (Stage 17), None = not loaded (validation only).
  142          self._actions = actions
  143          # The physical execution policy gate (Stage 22); None = deny all.
  144          self._physical = physical if physical is not None else deny_all()
  145          self._lock = threading.Lock()
  146          self._history = history
  147          self._records: "OrderedDict[str, MotionRequestRecord]" = OrderedDict()
  148          self._seq = 0
  149          # (request id, state) pairs already written to the log.
  150          self._audited: set[tuple[str, MotionState]] = set()
  151  
  152      # ---- facts ----------------------------------------------------------------
  153  
  154      def execution(self) -> MotionExecution:
  155          if self._actions is None:
  156              return MotionExecution(
  157                  dry_run=True, software_execution=False, simulation=False, real_adapter=False,
  158                  physical_execution=False, cancel=False, detail=NO_PORT_DETAIL,
  159              )
  160          facts = self._actions.facts()
  161          parts = [
  162              "Requests go to the Booster action interface."
  163              + (" Simulation runs the action lifecycle without the robot." if facts.simulation else f" Simulation unavailable: {facts.simulation_reason}."),
  164              f"Hardware adapter: {facts.hardware_reason}." if facts.hardware_reason else "Hardware adapter configured.",
  165              "Physical execution is disabled by policy." if not facts.physical_enabled else "Physical execution is enabled.",
  166              "No cancel: the Booster SDK has none.",
  167          ]
  168          return MotionExecution(
  169              dry_run=True,
  170              software_execution=facts.action_interface,
  171              simulation=facts.simulation,
  172              real_adapter=facts.real_adapter,
  173              # Both gates: the physical execution policy (Stage 22) and the port's own physical switch.
  174              physical_execution=facts.physical_enabled and self._physical.evaluate(self.robot_id, self.physical_facts()).physical_execution_allowed,
  175              cancel=facts.cancel,
  176              detail=" ".join(parts),
  177          )
  178  
  179      def catalog(self) -> MotionCatalogResponse:
  180          execution = self.execution()
  181          # Catalog modes describe configured paths; live runtime refusal is
  182          # evaluated again for each request. Discovery must not leave a card
  183          # permanently disabled after the ROS connection recovers.
  184          facts = self._actions.facts() if self._actions is not None else None
  185          physical_path = bool(facts and facts.physical_enabled and facts.hardware_reason is None)
  186          actions = [to_model(a, self._actions, execution.simulation, physical_path) for a in MOTION_CATALOG]
  187          categories = [
  188              MotionCategory(
  189                  key=key,
  190                  label=label,
  191                  total=sum(1 for a in actions if a.category == key),
  192                  available=sum(1 for a in actions if a.category == key and a.availability == CapabilityState.DRY_RUN),
  193              )
  194              for key, label in CATEGORIES
  195          ]
  196          return MotionCatalogResponse(robot_id=self.robot_id, categories=categories, actions=actions, execution=execution)
  197  
  198      def _execution_path_check(self, mode: MotionMode, action_id: str) -> str:
  199          if mode == MotionMode.PHYSICAL:
  200              return "Official Booster SDK RPC via /booster_t2/actions/rpc; robot acknowledgement is reported"
  201          if mode == MotionMode.SIMULATE:
  202              return "Simulation through the Booster action interface: nothing reaches the robot"
  203          return "Dry run: validated only. " + PHYSICAL_DETAIL
  204  
  205      # ---- requests ---------------------------------------------------------------
  206  
  207      def request(
  208          self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None
  209      ) -> MotionRequestRecord:
  210          try:
  211              ensure_command_target(self._registry, self.robot_id, f"motion request {action_id}", command_kind(mode))
  212          except Exception as exc:
  213              self._logs.add(Severity.WARN, "motions", f"Motion request refused: {exc}", robot_id=self.robot_id, category="motion",
  214                             code="command_refused", request_id=request_id, execution_mode=mode.value, details={"action_id": action_id})
  215              raise
  216          action = BY_ID.get(action_id)
  217          if action is None:
  218              raise UnknownMotion(action_id, self.robot_id)
  219          if mode == MotionMode.PHYSICAL:
  220              try:
  221                  self._physical.require(self.robot_id, self.physical_facts())
  222              except ApiProblem as exc:
  223                  self._logs.add(Severity.WARN, "motions", f"Physical request refused for {action.label}: {exc.message}",
  224                                 robot_id=self.robot_id, category="motion", code="physical_refused", request_id=request_id,
  225                                 execution_mode=mode.value, details={"action_id": action_id})
  226                  raise
  227  
  228          snap = self._status.snapshot()
  229          model = to_model(action, None)
  230          supported = action.support == T2Support.SUPPORTED
  231          checks = [
  232              MotionCheck(
  233                  name="T2 support",
  234                  ok=supported,
  235                  detail=f"{model.availability_detail} ({action.section}, {action.sdk_call})",
  236                  blocking=True,
  237              )
  238          ]
  239          param_ok = True
  240          if action.param == "closure":
  241              param_ok = closure is not None and math.isfinite(closure) and 0.0 <= closure <= 1.0
  242              checks.append(
  243                  MotionCheck(
  244                      name="Closure",
  245                      ok=param_ok,
  246                      detail=(
  247                          f"{closure:.2f} (0 open, 1 closed)"
  248                          if param_ok
  249                          else "A closure between 0.0 (open) and 1.0 (closed) is required"
  250                      ),
  251                      blocking=True,
  252                  )
  253              )
  254          else:
  255              closure = None
  256          if action.requirement:
  257              checks.append(MotionCheck(name="Requirement", ok=None, detail=f"{action.requirement}; not verified by the dashboard"))
  258          if action.hazard:
  259              checks.append(MotionCheck(name="Hazard", ok=None, detail=action.hazard))
  260  
  261          link = snap.robot_state.link
  262          checks.append(
  263              MotionCheck(
  264                  name="Robot link",
  265                  ok=link.state in (LinkState.CONNECTED, LinkState.MOCK),
  266                  detail=f"{link.state.value}: {link.detail}",
  267              )
  268          )
  269          mode_topic = next(t for t in snap.robot_state.topics if t.key == "robot_states")
  270          mode_live = mode_topic.freshness.received and not mode_topic.freshness.stale
  271          checks.append(
  272              MotionCheck(
  273                  name="Robot mode",
  274                  ok=None,
  275                  detail=(
  276                      f"{snap.robot_state.mode} (body control {snap.robot_state.body_control}); "
  277                      "mode acceptability is decided by the core action validator"
  278                      if mode_live
  279                      else "Unknown: no fresh /robot_states"
  280                  ),
  281              )
  282          )
  283          checks.append(MotionCheck(name="Execution path", ok=None, detail=self._execution_path_check(mode, action.id)))
  284  
  285          valid = supported and param_ok
  286          if not supported:
  287              message = f"Rejected: {model.availability_detail}."
  288          elif not param_ok:
  289              message = "Rejected: closure must be between 0.0 and 1.0."
  290          elif mode == MotionMode.DRY_RUN:
  291              message = "Validated only. Nothing was sent to the robot."
  292          else:
  293              message = f"Validated; sent to the Booster action interface ({mode.value})."
  294          label = f"{action.label} ({closure:.2f})" if param_ok and closure is not None else action.label
  295          now = time.time() * _MS
  296          state = MotionState.VALIDATED if valid else MotionState.REJECTED
  297          base = dict(
  298              robot_id=self.robot_id,
  299              command="motion_request",
  300              execution_mode=ExecutionMode.PHYSICAL if mode == MotionMode.PHYSICAL else execution_mode_for(snap.source),
  301              request_id=request_id,
  302              requested_at=now,
  303              action_id=action.id,
  304              label=label,
  305              category=action.category,
  306              mode=mode,
  307              checks=checks,
  308              source=snap.source,
  309              closure=closure if param_ok else None,
  310          )
  311          if mode == MotionMode.DRY_RUN or not valid:  # physical was refused above unless the policy allowed it
  312              # Validation is synchronous: the request is terminal when recorded.
  313              record = self._record(dict(
  314                  base, accepted=valid, state=state, message=message, updated_at=now, finished_at=now,
  315                  events=[MotionEvent(state=state, at=now, reason=message)],
  316              ))
  317              self._audit(record)
  318              return record
  319          return self._simulate(action, base, request_id, "physical" if mode == MotionMode.PHYSICAL else "simulate")
  320  
  321      def physical_facts(self) -> PhysicalFacts:
  322          """Booster's physical side: the action port's hardware adapter and its own physical switch."""
  323          if self._actions is None:
  324              return PhysicalFacts(False, False, NO_PORT_DETAIL, (
  325                  PhysicalPrerequisite(key="action_interface", name="Booster action interface loaded", ok=False, detail=NO_PORT_DETAIL),
  326              ))
  327          facts = self._actions.facts()
  328          return PhysicalFacts(
  329              supports_physical=facts.real_adapter,
  330              backend_configured=facts.hardware_reason is None,
  331              backend_detail=facts.hardware_reason or "Booster RPC service configured",
  332              robot_prerequisites=(
  333                  PhysicalPrerequisite(key="action_interface", name="Booster action interface loaded", ok=True),
  334                  PhysicalPrerequisite(key="port_physical_gate", name="Booster action port physical switch", ok=facts.physical_enabled,
  335                                       detail="The port is built with physical execution off"),
  336              ),
  337          )
  338  
  339      def _simulate(self, action: MotionAction, base: dict[str, Any], request_id: Optional[str], port_mode: str = "simulate") -> MotionRequestRecord:
  340          if self._actions is None:
  341              raise MotionRefused(ErrorCode.COMMAND_DISABLED, NO_PORT_DETAIL, robot_id=self.robot_id, details={"reason": "no_action_interface"})
  342          if request_id is None:
  343              raise ValueError("simulate needs a request id")  # MotionRequests always gives one
  344          try:
  345              if action.param == "closure":
  346                  port_record = self._actions.submit(request_id, action.id, port_mode, closure=base.get("closure"))
  347              else:
  348                  port_record = self._actions.submit(request_id, action.id, port_mode)
  349          except Exception as exc:
  350              mapped = _PORT_ERRORS.get(type(exc).__name__)
  351              if mapped is None:
  352                  raise MotionRefused(
  353                      ErrorCode.RUNTIME_UNAVAILABLE, f"Booster action interface error ({type(exc).__name__})",
  354                      robot_id=self.robot_id, details={"reason": "action_interface_error"},
  355                  ) from exc
  356              code, reason = mapped
  357              details: dict[str, Any] = {"reason": reason}
  358              if getattr(exc, "active_request_id", None):
  359                  details["active_request_id"] = exc.active_request_id
  360              self._logs.add(Severity.WARN, "motions", f"Simulation of {action.label} refused: {exc}", robot_id=self.robot_id,
  361                             category="motion", code="command_refused", request_id=request_id, execution_mode=port_mode,
  362                             details={"action_id": action.id, "reason": reason})
  363              raise MotionRefused(code, str(exc), robot_id=self.robot_id, details=details) from exc
  364          backend = "hardware" if port_mode == "physical" else "simulation"
  365          record = self._record(self._merge(dict(base, accepted=True, message="", state=MotionState.ACCEPTED, backend=backend,
  366                                                 physical=port_mode == "physical"), port_record))
  367          self._audit(record)
  368          return record
  369  
  370      @staticmethod
  371      def _merge(fields: dict[str, Any], port_record: Any) -> dict[str, Any]:
  372          state = MotionState(port_record.state.value)
  373          return dict(
  374              fields,
  375              state=state,
  376              accepted=state != MotionState.REJECTED,
  377              message=port_record.reason,
  378              # One clock per record: the action port's, for every time of a dispatched request.
  379              requested_at=port_record.requested_at * _MS,
  380              started_at=port_record.started_at * _MS if port_record.started_at is not None else None,
  381              updated_at=port_record.updated_at * _MS,
  382              finished_at=port_record.finished_at * _MS if port_record.finished_at is not None else None,
  383              events=[MotionEvent(state=MotionState(e.state.value), at=e.at * _MS, reason=e.reason) for e in port_record.events],
  384          )
  385  
  386      def _record(self, fields: dict[str, Any]) -> MotionRequestRecord:
  387          with self._lock:
  388              self._seq += 1
  389              record = MotionRequestRecord(seq=self._seq, **fields)
  390              if record.request_id is not None:
  391                  self._records[record.request_id] = record
  392              else:
  393                  self._records[f"#{record.seq}"] = record
  394              while len(self._records) > self._history:
  395                  self._records.popitem(last=False)
  396              return record
  397  
  398      def _audit(self, record: MotionRequestRecord) -> None:
  399          """One log line per lifecycle state reached (request, then its terminal state once)."""
  400          key = (record.request_id or f"#{record.seq}", record.state)
  401          with self._lock:
  402              if key in self._audited:
  403                  return
  404              self._audited.add(key)
  405          ok = record.state in (MotionState.VALIDATED, MotionState.ACCEPTED, MotionState.RUNNING, MotionState.COMPLETED)
  406          self._logs.add(
  407              Severity.INFO if ok else Severity.WARN,
  408              "motions",
  409              f"{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.value}",
  410              robot_id=self.robot_id, category="motion", code=f"motion_{record.state.value.lower()}", request_id=record.request_id,
  411              execution_mode=record.mode.value, details={"action_id": record.action_id, "backend": record.backend, "physical": record.physical},
  412          )
  413  
  414      def _refresh(self, record: MotionRequestRecord) -> MotionRequestRecord:
  415          """A dispatched request's current state, from the action port (validation records are final)."""
  416          if record.backend == "validation" or self._actions is None or record.request_id is None:
  417              return record
  418          port_record = self._actions.get(record.request_id)
  419          if port_record is None:
  420              return record
  421          kept = record.model_dump(exclude={"state", "accepted", "message", "requested_at", "started_at", "updated_at", "finished_at", "events"})
  422          current = MotionRequestRecord(**self._merge(kept, port_record))
  423          if current.finished_at is not None:
  424              self._audit(current)
  425          return current
  426  
  427      # ---- reads -------------------------------------------------------------------
  428  
  429      def get(self, request_id: str) -> Optional[MotionRequestRecord]:
  430          with self._lock:
  431              record = self._records.get(request_id)
  432          return self._refresh(record) if record is not None else None
  433  
  434      def reported_actions(self) -> Optional[ReportedActions]:
  435          """What the robot reports doing (/robot_states current_actions); read-only."""
  436          snap = self._status.snapshot()
  437          topic = next((t for t in snap.robot_state.topics if t.key == "robot_states"), None)
  438          if topic is None:
  439              return None
  440          received, stale = topic.freshness.received, topic.freshness.stale
  441          detail = (
  442              f"{topic.topic}: actions the robot reports running (not requested by the dashboard)"
  443              if received
  444              else f"No {topic.topic} received yet"
  445          )
  446          return ReportedActions(
  447              actions=list(snap.robot_state.actions) if received else [], received=received, stale=stale, detail=detail
  448          )
  449  
  450      def prerequisites(self) -> list[MotionPrerequisite]:
  451          """The Booster action port reports no session prerequisites."""
  452          return []
  453  
  454      def log(self, limit: int = 50) -> list[MotionRequestRecord]:
  455          with self._lock:
  456              records = list(self._records.values())[-limit:][::-1]
  457          return [self._refresh(r) for r in records]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 motion catalog, validation and action dispatch. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Dry runs validate only; simulation uses the action port's mock backend. | Statement / continuation | Contributes Dry runs validate only; simulation uses the action port's mock backend. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | In ROS mode physical requests pass target/runtime policy, catalog support and | Statement / continuation | Contributes In ROS mode physical requests pass target/runtime policy, catalog support and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | parameter validation, then reach the official SDK through the action port. | Statement / continuation | Contributes parameter validation, then reach the official SDK through the action port. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | SDK acknowledgement and errors are recorded without claiming completion. | Statement / continuation | Contributes SDK acknowledgement and errors are recorded without claiming completion. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from collections import OrderedDict | Python import | from collections import OrderedDict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from app.robots.booster_t2.motion_catalog import BY_ID, CATALOG_ROBOT_ID, CATEGORIES, MOTION_CATALOG, MotionAction, T2Support | Python import | from app.robots.booster_t2.motion_catalog import BY_ID, CATALOG_ROBOT_ID, CATEGORIES, MOTION_CATALOG, MotionAction, T2Support | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.motions import ( | Python import | from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionCategory, MotionCheck, MotionEvent, MotionExecution, MotionMode, MotionPrerequisite, MotionRequ… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | MotionActionModel, | Statement / continuation | Contributes MotionActionModel, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | MotionCatalogResponse, | Statement / continuation | Contributes MotionCatalogResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | MotionCategory, | Statement / continuation | Contributes MotionCategory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | MotionCheck, | Statement / continuation | Contributes MotionCheck, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | MotionEvent, | Statement / continuation | Contributes MotionEvent, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | MotionExecution, | Statement / continuation | Contributes MotionExecution, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | MotionMode, | Statement / continuation | Contributes MotionMode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | MotionPrerequisite, | Statement / continuation | Contributes MotionPrerequisite, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | MotionRequestRecord, | Statement / continuation | Contributes MotionRequestRecord, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | MotionState, | Statement / continuation | Contributes MotionState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ReportedActions, | Statement / continuation | Contributes ReportedActions, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | from app.models.common import ErrorCode, ExecutionMode, execution_mode_for | Python import | from app.models.common import ErrorCode, ExecutionMode, execution_mode_for | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.models.status import CapabilityState, LinkState, Severity | Python import | from app.models.status import CapabilityState, LinkState, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.robots.identity import RobotIdentityError | Python import | from app.robots.identity import RobotIdentityError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.services.command_guard import ActiveRobotSource, ensure_command_target | Python import | from app.services.command_guard import ActiveRobotSource, ensure_command_target | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from app.services.command_policy import command_kind | Python import | from app.services.command_policy import command_kind | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from app.services.physical_policy import PhysicalFacts, deny_all | Python import | from app.services.physical_policy import PhysicalFacts, deny_all | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 | from app.models.motions import PhysicalPrerequisite | Python import | from app.models.motions import PhysicalPrerequisite | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 40 | from app.robots.booster_t2.status_service import StatusService | Python import | from app.robots.booster_t2.status_service import StatusService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | NO_PORT_DETAIL = "The Booster action interface is not loaded in this backend; requests are validated only." | Assignment / annotation | Updates NO_PORT_DETAIL from 'The Booster action interface is not loaded in this backend; requests are validated only.'. | Evaluated in module / file scope; state changes may affect later calls. | NO_PORT_DETAIL |
| 43 | PHYSICAL_DETAIL = "Physical execution is disabled by policy: no request reaches the robot." | Assignment / annotation | Updates PHYSICAL_DETAIL from 'Physical execution is disabled by policy: no request reaches the robot.'. | Evaluated in module / file scope; state changes may affect later calls. | PHYSICAL_DETAIL |
| 44 | PROTECTED_DETAIL = "Protected: may drop the robot. Dry run only until operator protection exists." | Assignment / annotation | Updates PROTECTED_DETAIL from 'Protected: may drop the robot. Dry run only until operator protection exists.'. | Evaluated in module / file scope; state changes may affect later calls. | PROTECTED_DETAIL |
| 45 | NOT_APPROVED_DETAIL = "Not an approved Booster action: dry run only." | Assignment / annotation | Updates NOT_APPROVED_DETAIL from 'Not an approved Booster action: dry run only.'. | Evaluated in module / file scope; state changes may affect later calls. | NOT_APPROVED_DETAIL |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | _AVAILABILITY = { | Assignment / annotation | Updates _AVAILABILITY from {T2Support.SUPPORTED: (CapabilityState.DRY_RUN, 'T2-supported SDK action'), T2Support.CONFIGURATION_DEPENDENT: (CapabilityState.TEST_LATER, 'Depends on robot c…. | Evaluated in module / file scope; state changes may affect later calls. | _AVAILABILITY |
| 48 | T2Support.SUPPORTED: (CapabilityState.DRY_RUN, "T2-supported SDK action"), | Statement / continuation | Contributes T2Support.SUPPORTED: (CapabilityState.DRY_RUN, "T2-supported SDK action"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | T2Support.CONFIGURATION_DEPENDENT: (CapabilityState.TEST_LATER, "Depends on robot configuration: test later"), | Statement / continuation | Contributes T2Support.CONFIGURATION_DEPENDENT: (CapabilityState.TEST_LATER, "Depends on robot configuration: test later"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | T2Support.REQUIRES_ARTIFACT: (CapabilityState.NOT_CONFIGURED, "Needs a trained trajectory artifact"), | Statement / continuation | Contributes T2Support.REQUIRES_ARTIFACT: (CapabilityState.NOT_CONFIGURED, "Needs a trained trajectory artifact"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | T2Support.NOT_T2_SUPPORTED: (CapabilityState.UNAVAILABLE, "Not supported on T2 (SDK 1.7.3)"), | Statement / continuation | Contributes T2Support.NOT_T2_SUPPORTED: (CapabilityState.UNAVAILABLE, "Not supported on T2 (SDK 1.7.3)"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | T2Support.EXCLUDED_BY_POLICY: (CapabilityState.UNAVAILABLE, "Excluded by project policy"), | Statement / continuation | Contributes T2Support.EXCLUDED_BY_POLICY: (CapabilityState.UNAVAILABLE, "Excluded by project policy"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | class UnknownMotion(ApiProblem, KeyError): | Class definition | Binds UnknownMotion with bases ApiProblem, KeyError. | Class body is evaluated when the definition is reached. | UnknownMotion |
| 57 | """HTTP 404 ``NOT_FOUND``: the action is not in this robot's catalog.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def __init__(self, action_id: str, robot_id: str) -&gt; None: | Function definition | Binds __init__ with arguments self, action_id: str, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 60 | super().__init__( | Function or method call | Applies super().__init__ to ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'". | Runs when UnknownMotion.__init__ reaches the expression. | super().__init__ |
| 61 | ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=robot_id, details={"action_id": action_id} | Statement / continuation | Contributes ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=robot_id, details={"action_id": action_id} to the surrounding expression, declaration or configuration. | Interpreted in UnknownMotion.__init__; effects depend on adjacent lines. | Enclosing construct |
| 62 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def __str__(self) -&gt; str:  # KeyError would quote the message | Function definition | Binds __str__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __str__ |
| 65 | return self.message | Return | Exits with self.message. | Control and any result return to the caller. | Caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | class MotionRefused(ApiProblem, RuntimeError): | Class definition | Binds MotionRefused with bases ApiProblem, RuntimeError. | Class body is evaluated when the definition is reached. | MotionRefused |
| 69 | """A motion request refused by policy or by the action interface (nothing dispatched).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def to_model(action: MotionAction, port: Any, simulation: bool = False, physical: bool = False) -&gt; MotionActionModel: | Function definition | Binds to_model with arguments action: MotionAction, port: Any, simulation: bool=False, physical: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | to_model |
| 73 | availability, detail = _AVAILABILITY[action.support] | Assignment / annotation | Updates (availability, detail) from _AVAILABILITY[action.support]. | Evaluated in to_model; state changes may affect later calls. | (availability, detail) |
| 74 | modes = [MotionMode.DRY_RUN] | Assignment / annotation | Updates modes from [MotionMode.DRY_RUN]. | Evaluated in to_model; state changes may affect later calls. | modes |
| 75 | mode_detail: Optional[str] = None | Assignment / annotation | Updates mode_detail from None. | Evaluated in to_model; state changes may affect later calls. | mode_detail |
| 76 | spec = port.spec(action.id) if port is not None else None | Assignment / annotation | Updates spec from port.spec(action.id) if port is not None else None. | Evaluated in to_model; state changes may affect later calls. | spec |
| 77 | protected = spec is not None and spec.hazard.value == "protected" | Assignment / annotation | Updates protected from spec is not None and spec.hazard.value == 'protected'. | Evaluated in to_model; state changes may affect later calls. | protected |
| 78 | if action.support == T2Support.SUPPORTED: | Conditional | Checks action.support == T2Support.SUPPORTED. | Only the matching branch executes in to_model. | Branch body |
| 79 | if port is None: | Conditional | Checks port is None. | Only the matching branch executes in to_model. | Branch body |
| 80 | mode_detail = NO_PORT_DETAIL | Assignment / annotation | Updates mode_detail from NO_PORT_DETAIL. | Evaluated in to_model; state changes may affect later calls. | mode_detail |
| 81 | elif spec is None: | Conditional | Checks spec is None. | Only the matching branch executes in to_model. | Branch body |
| 82 | mode_detail = NOT_APPROVED_DETAIL | Assignment / annotation | Updates mode_detail from NOT_APPROVED_DETAIL. | Evaluated in to_model; state changes may affect later calls. | mode_detail |
| 83 | elif spec.hazard.value == "protected" and not physical: | Conditional | Checks spec.hazard.value == 'protected' and (not physical). | Only the matching branch executes in to_model. | Branch body |
| 84 | mode_detail = PROTECTED_DETAIL | Assignment / annotation | Updates mode_detail from PROTECTED_DETAIL. | Evaluated in to_model; state changes may affect later calls. | mode_detail |
| 85 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 86 | if simulation and not protected: | Conditional | Checks simulation and (not protected). | Only the matching branch executes in to_model. | Branch body |
| 87 | modes.append(MotionMode.SIMULATE) | Function or method call | Applies modes.append to MotionMode.SIMULATE. | Runs when to_model reaches the expression. | modes.append |
| 88 | if physical: | Conditional | Checks physical. | Only the matching branch executes in to_model. | Branch body |
| 89 | modes.append(MotionMode.PHYSICAL) | Function or method call | Applies modes.append to MotionMode.PHYSICAL. | Runs when to_model reaches the expression. | modes.append |
| 90 | return MotionActionModel( | Return | Exits with MotionActionModel(id=action.id, label=action.label, category=action.category, group=action.group, description=action.description, availability=a…. | Control and any result return to the caller. | Caller |
| 91 | id=action.id, | Statement / continuation | Contributes id=action.id, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 92 | label=action.label, | Statement / continuation | Contributes label=action.label, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 93 | category=action.category, | Statement / continuation | Contributes category=action.category, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 94 | group=action.group, | Statement / continuation | Contributes group=action.group, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 95 | description=action.description, | Statement / continuation | Contributes description=action.description, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 96 | availability=availability, | Statement / continuation | Contributes availability=availability, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 97 | availability_detail=detail, | Statement / continuation | Contributes availability_detail=detail, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 98 | requirement=action.requirement, | Statement / continuation | Contributes requirement=action.requirement, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 99 | hazard=action.hazard, | Statement / continuation | Contributes hazard=action.hazard, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 100 | param=action.param, | Statement / continuation | Contributes param=action.param, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 101 | modes=modes, | Statement / continuation | Contributes modes=modes, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 102 | mode_detail=mode_detail, | Statement / continuation | Contributes mode_detail=mode_detail, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 103 | protected=protected, | Statement / continuation | Contributes protected=protected, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 104 | extensions={"t2_support": action.support.value, "sdk_call": action.sdk_call, "section": action.section}, | Statement / continuation | Contributes extensions={"t2_support": action.support.value, "sdk_call": action.sdk_call, "section": action.section}, to the surrounding expression, declaration or configuration. | Interpreted in to_model; effects depend on adjacent lines. | Enclosing construct |
| 105 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | # Action-port refusals (by class name: the port package is loaded lazily) -&gt; common errors. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | _PORT_ERRORS: dict[str, tuple[ErrorCode, str]] = { | Assignment / annotation | Updates _PORT_ERRORS from {'ActionBusy': (ErrorCode.MOTION_CONFLICT, 'busy'), 'RequestIdConflict': (ErrorCode.REQUEST_ID_CONFLICT, 'request_id_conflict'), 'ActionNotApproved': (ErrorCod…. | Evaluated in module / file scope; state changes may affect later calls. | _PORT_ERRORS |
| 110 | "ActionBusy": (ErrorCode.MOTION_CONFLICT, "busy"), | Statement / continuation | Contributes "ActionBusy": (ErrorCode.MOTION_CONFLICT, "busy"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | "RequestIdConflict": (ErrorCode.REQUEST_ID_CONFLICT, "request_id_conflict"), | Statement / continuation | Contributes "RequestIdConflict": (ErrorCode.REQUEST_ID_CONFLICT, "request_id_conflict"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | "ActionNotApproved": (ErrorCode.COMMAND_DISABLED, "not_approved"), | Statement / continuation | Contributes "ActionNotApproved": (ErrorCode.COMMAND_DISABLED, "not_approved"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | "ActionProtected": (ErrorCode.COMMAND_DISABLED, "protected"), | Statement / continuation | Contributes "ActionProtected": (ErrorCode.COMMAND_DISABLED, "protected"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | "PhysicalExecutionDisabled": (ErrorCode.COMMAND_DISABLED, "physical_execution_disabled"), | Statement / continuation | Contributes "PhysicalExecutionDisabled": (ErrorCode.COMMAND_DISABLED, "physical_execution_disabled"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | "ActionInterfaceUnavailable": (ErrorCode.RUNTIME_UNAVAILABLE, "action_interface_unavailable"), | Statement / continuation | Contributes "ActionInterfaceUnavailable": (ErrorCode.RUNTIME_UNAVAILABLE, "action_interface_unavailable"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | _MS = 1000.0 | Assignment / annotation | Updates _MS from 1000.0. | Evaluated in module / file scope; state changes may affect later calls. | _MS |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | class MotionService: | Class definition | Binds MotionService with bases object. | Class body is evaluated when the definition is reached. | MotionService |
| 122 | def __init__( | Function definition | Binds __init__ with arguments self, status: StatusService, logs: LogService, registry: ActiveRobotSource, actions: Any=None, physical: Any=None, history: int=2… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 123 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 124 | status: StatusService, | Statement / continuation | Contributes status: StatusService, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 125 | logs: LogService, | Statement / continuation | Contributes logs: LogService, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 126 | registry: ActiveRobotSource, | Statement / continuation | Contributes registry: ActiveRobotSource, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 127 | actions: Any = None, | Statement / continuation | Contributes actions: Any = None, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 128 | physical: Any = None, | Statement / continuation | Contributes physical: Any = None, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 129 | history: int = 200, | Statement / continuation | Contributes history: int = 200, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 130 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 131 | # The catalog belongs to one robot and is checked against that robot's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | # live state: refuse to pair it with another robot's feed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | if status.robot_id != CATALOG_ROBOT_ID: | Conditional | Checks status.robot_id != CATALOG_ROBOT_ID. | Only the matching branch executes in MotionService.__init__. | Branch body |
| 134 | raise RobotIdentityError( | Exception | Raises RobotIdentityError(f'motion catalog is for {CATALOG_ROBOT_ID}, but the telemetry feed serves {status.robot_id}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 135 | f"motion catalog is for {CATALOG_ROBOT_ID}, but the telemetry feed serves {status.robot_id}" | Statement / continuation | Contributes f"motion catalog is for {CATALOG_ROBOT_ID}, but the telemetry feed serves {status.robot_id}" to the surrounding expression, declaration or configuration. | Interpreted in MotionService.__init__; effects depend on adjacent lines. | Enclosing construct |
| 136 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | self.robot_id = CATALOG_ROBOT_ID | Assignment / annotation | Updates self.robot_id from CATALOG_ROBOT_ID. | Evaluated in MotionService.__init__; state changes may affect later calls. | self.robot_id |
| 138 | self._status = status | Assignment / annotation | Updates self._status from status. | Evaluated in MotionService.__init__; state changes may affect later calls. | self._status |
| 139 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in MotionService.__init__; state changes may affect later calls. | self._logs |
| 140 | self._registry = registry | Assignment / annotation | Updates self._registry from registry. | Evaluated in MotionService.__init__; state changes may affect later calls. | self._registry |
| 141 | # The Booster action port (Stage 17), None = not loaded (validation only). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | self._actions = actions | Assignment / annotation | Updates self._actions from actions. | Evaluated in MotionService.__init__; state changes may affect later calls. | self._actions |
| 143 | # The physical execution policy gate (Stage 22); None = deny all. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | self._physical = physical if physical is not None else deny_all() | Assignment / annotation | Updates self._physical from physical if physical is not None else deny_all(). | Evaluated in MotionService.__init__; state changes may affect later calls. | self._physical |
| 145 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in MotionService.__init__; state changes may affect later calls. | self._lock |
| 146 | self._history = history | Assignment / annotation | Updates self._history from history. | Evaluated in MotionService.__init__; state changes may affect later calls. | self._history |
| 147 | self._records: "OrderedDict[str, MotionRequestRecord]" = OrderedDict() | Assignment / annotation | Updates self._records from OrderedDict(). | Evaluated in MotionService.__init__; state changes may affect later calls. | self._records |
| 148 | self._seq = 0 | Assignment / annotation | Updates self._seq from 0. | Evaluated in MotionService.__init__; state changes may affect later calls. | self._seq |
| 149 | # (request id, state) pairs already written to the log. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | self._audited: set[tuple[str, MotionState]] = set() | Assignment / annotation | Updates self._audited from set(). | Evaluated in MotionService.__init__; state changes may affect later calls. | self._audited |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | # ---- facts ---------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | def execution(self) -&gt; MotionExecution: | Function definition | Binds execution with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | execution |
| 155 | if self._actions is None: | Conditional | Checks self._actions is None. | Only the matching branch executes in MotionService.execution. | Branch body |
| 156 | return MotionExecution( | Return | Exits with MotionExecution(dry_run=True, software_execution=False, simulation=False, real_adapter=False, physical_execution=False, cancel=False, detail=NO_…. | Control and any result return to the caller. | Caller |
| 157 | dry_run=True, software_execution=False, simulation=False, real_adapter=False, | Statement / continuation | Contributes dry_run=True, software_execution=False, simulation=False, real_adapter=False, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 158 | physical_execution=False, cancel=False, detail=NO_PORT_DETAIL, | Statement / continuation | Contributes physical_execution=False, cancel=False, detail=NO_PORT_DETAIL, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 159 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | facts = self._actions.facts() | Assignment / annotation | Updates facts from self._actions.facts(). | Evaluated in MotionService.execution; state changes may affect later calls. | facts |
| 161 | parts = [ | Assignment / annotation | Updates parts from ['Requests go to the Booster action interface.' + (' Simulation runs the action lifecycle without the robot.' if facts.simulation else f' Simulation unavailabl…. | Evaluated in MotionService.execution; state changes may affect later calls. | parts |
| 162 | "Requests go to the Booster action interface." | Statement / continuation | Contributes "Requests go to the Booster action interface." to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 163 | + (" Simulation runs the action lifecycle without the robot." if facts.simulation else f" Simulation unavailable: {facts.simulation_reason}."), | Statement / continuation | Contributes + (" Simulation runs the action lifecycle without the robot." if facts.simulation else f" Simulation unavailable: {facts.simulation_reason}."), to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 164 | f"Hardware adapter: {facts.hardware_reason}." if facts.hardware_reason else "Hardware adapter configured.", | Statement / continuation | Contributes f"Hardware adapter: {facts.hardware_reason}." if facts.hardware_reason else "Hardware adapter configured.", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 165 | "Physical execution is disabled by policy." if not facts.physical_enabled else "Physical execution is enabled.", | Statement / continuation | Contributes "Physical execution is disabled by policy." if not facts.physical_enabled else "Physical execution is enabled.", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 166 | "No cancel: the Booster SDK has none.", | Statement / continuation | Contributes "No cancel: the Booster SDK has none.", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 167 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | return MotionExecution( | Return | Exits with MotionExecution(dry_run=True, software_execution=facts.action_interface, simulation=facts.simulation, real_adapter=facts.real_adapter, physical_…. | Control and any result return to the caller. | Caller |
| 169 | dry_run=True, | Statement / continuation | Contributes dry_run=True, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 170 | software_execution=facts.action_interface, | Statement / continuation | Contributes software_execution=facts.action_interface, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 171 | simulation=facts.simulation, | Statement / continuation | Contributes simulation=facts.simulation, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 172 | real_adapter=facts.real_adapter, | Statement / continuation | Contributes real_adapter=facts.real_adapter, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 173 | # Both gates: the physical execution policy (Stage 22) and the port's own physical switch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | physical_execution=facts.physical_enabled and self._physical.evaluate(self.robot_id, self.physical_facts()).physical_execution_allowed, | Function or method call | Applies self._physical.evaluate to self.robot_id, self.physical_facts(). | Runs when MotionService.execution reaches the expression. | self._physical.evaluate |
| 175 | cancel=facts.cancel, | Statement / continuation | Contributes cancel=facts.cancel, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.execution; effects depend on adjacent lines. | Enclosing construct |
| 176 | detail=" ".join(parts), | Function or method call | Applies ' '.join to parts. | Runs when MotionService.execution reaches the expression. | ' '.join |
| 177 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | def catalog(self) -&gt; MotionCatalogResponse: | Function definition | Binds catalog with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | catalog |
| 180 | execution = self.execution() | Assignment / annotation | Updates execution from self.execution(). | Evaluated in MotionService.catalog; state changes may affect later calls. | execution |
| 181 | # Catalog modes describe configured paths; live runtime refusal is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | # evaluated again for each request. Discovery must not leave a card | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | # permanently disabled after the ROS connection recovers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | facts = self._actions.facts() if self._actions is not None else None | Assignment / annotation | Updates facts from self._actions.facts() if self._actions is not None else None. | Evaluated in MotionService.catalog; state changes may affect later calls. | facts |
| 185 | physical_path = bool(facts and facts.physical_enabled and facts.hardware_reason is None) | Assignment / annotation | Updates physical_path from bool(facts and facts.physical_enabled and (facts.hardware_reason is None)). | Evaluated in MotionService.catalog; state changes may affect later calls. | physical_path |
| 186 | actions = [to_model(a, self._actions, execution.simulation, physical_path) for a in MOTION_CATALOG] | Assignment / annotation | Updates actions from [to_model(a, self._actions, execution.simulation, physical_path) for a in MOTION_CATALOG]. | Evaluated in MotionService.catalog; state changes may affect later calls. | actions |
| 187 | categories = [ | Assignment / annotation | Updates categories from [MotionCategory(key=key, label=label, total=sum((1 for a in actions if a.category == key)), available=sum((1 for a in actions if a.category == key and a.availa…. | Evaluated in MotionService.catalog; state changes may affect later calls. | categories |
| 188 | MotionCategory( | Function or method call | Applies MotionCategory to the configured arguments. | Runs when MotionService.catalog reaches the expression. | MotionCategory |
| 189 | key=key, | Statement / continuation | Contributes key=key, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.catalog; effects depend on adjacent lines. | Enclosing construct |
| 190 | label=label, | Statement / continuation | Contributes label=label, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.catalog; effects depend on adjacent lines. | Enclosing construct |
| 191 | total=sum(1 for a in actions if a.category == key), | Function or method call | Applies sum to (1 for a in actions if a.category == key). | Runs when MotionService.catalog reaches the expression. | sum |
| 192 | available=sum(1 for a in actions if a.category == key and a.availability == CapabilityState.DRY_RUN), | Function or method call | Applies sum to (1 for a in actions if a.category == key and a.availability == CapabilityState.DRY_RUN). | Runs when MotionService.catalog reaches the expression. | sum |
| 193 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | for key, label in CATEGORIES | Statement / continuation | Contributes for key, label in CATEGORIES to the surrounding expression, declaration or configuration. | Interpreted in MotionService.catalog; effects depend on adjacent lines. | Enclosing construct |
| 195 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | return MotionCatalogResponse(robot_id=self.robot_id, categories=categories, actions=actions, execution=execution) | Return | Exits with MotionCatalogResponse(robot_id=self.robot_id, categories=categories, actions=actions, execution=execution). | Control and any result return to the caller. | Caller |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | def _execution_path_check(self, mode: MotionMode, action_id: str) -&gt; str: | Function definition | Binds _execution_path_check with arguments self, mode: MotionMode, action_id: str . | Defines the callable during module or class initialization; body runs on invocation. | _execution_path_check |
| 199 | if mode == MotionMode.PHYSICAL: | Conditional | Checks mode == MotionMode.PHYSICAL. | Only the matching branch executes in MotionService._execution_path_check. | Branch body |
| 200 | return "Official Booster SDK RPC via /booster_t2/actions/rpc; robot acknowledgement is reported" | Return | Exits with 'Official Booster SDK RPC via /booster_t2/actions/rpc; robot acknowledgement is reported'. | Control and any result return to the caller. | Caller |
| 201 | if mode == MotionMode.SIMULATE: | Conditional | Checks mode == MotionMode.SIMULATE. | Only the matching branch executes in MotionService._execution_path_check. | Branch body |
| 202 | return "Simulation through the Booster action interface: nothing reaches the robot" | Return | Exits with 'Simulation through the Booster action interface: nothing reaches the robot'. | Control and any result return to the caller. | Caller |
| 203 | return "Dry run: validated only. " + PHYSICAL_DETAIL | Return | Exits with 'Dry run: validated only. ' + PHYSICAL_DETAIL. | Control and any result return to the caller. | Caller |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | # ---- requests --------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | def request( | Function definition | Binds request with arguments self, action_id: str, mode: MotionMode, closure: Optional[float]=None, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 208 | self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None | Statement / continuation | Contributes self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 209 | ) -&gt; MotionRequestRecord: | Statement / continuation | Contributes ) -&gt; MotionRequestRecord: to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 210 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 211 | ensure_command_target(self._registry, self.robot_id, f"motion request {action_id}", command_kind(mode)) | Function or method call | Applies ensure_command_target to self._registry, self.robot_id, f'motion request {action_id}', command_kind(mode). | Runs when MotionService.request reaches the expression. | ensure_command_target |
| 212 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 213 | self._logs.add(Severity.WARN, "motions", f"Motion request refused: {exc}", robot_id=self.robot_id, category="motion", | Function or method call | Applies self._logs.add to Severity.WARN, 'motions', f'Motion request refused: {exc}'. | Runs when MotionService.request reaches the expression. | self._logs.add |
| 214 | code="command_refused", request_id=request_id, execution_mode=mode.value, details={"action_id": action_id}) | Statement / continuation | Contributes code="command_refused", request_id=request_id, execution_mode=mode.value, details={"action_id": action_id}) to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 215 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 216 | action = BY_ID.get(action_id) | Assignment / annotation | Updates action from BY_ID.get(action_id). | Evaluated in MotionService.request; state changes may affect later calls. | action |
| 217 | if action is None: | Conditional | Checks action is None. | Only the matching branch executes in MotionService.request. | Branch body |
| 218 | raise UnknownMotion(action_id, self.robot_id) | Exception | Raises UnknownMotion(action_id, self.robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 219 | if mode == MotionMode.PHYSICAL: | Conditional | Checks mode == MotionMode.PHYSICAL. | Only the matching branch executes in MotionService.request. | Branch body |
| 220 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 221 | self._physical.require(self.robot_id, self.physical_facts()) | Function or method call | Applies self._physical.require to self.robot_id, self.physical_facts(). | Runs when MotionService.request reaches the expression. | self._physical.require |
| 222 | except ApiProblem as exc: | Statement / continuation | Contributes except ApiProblem as exc: to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 223 | self._logs.add(Severity.WARN, "motions", f"Physical request refused for {action.label}: {exc.message}", | Function or method call | Applies self._logs.add to Severity.WARN, 'motions', f'Physical request refused for {action.label}: {exc.message}'. | Runs when MotionService.request reaches the expression. | self._logs.add |
| 224 | robot_id=self.robot_id, category="motion", code="physical_refused", request_id=request_id, | Statement / continuation | Contributes robot_id=self.robot_id, category="motion", code="physical_refused", request_id=request_id, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 225 | execution_mode=mode.value, details={"action_id": action_id}) | Statement / continuation | Contributes execution_mode=mode.value, details={"action_id": action_id}) to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 226 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | snap = self._status.snapshot() | Assignment / annotation | Updates snap from self._status.snapshot(). | Evaluated in MotionService.request; state changes may affect later calls. | snap |
| 229 | model = to_model(action, None) | Assignment / annotation | Updates model from to_model(action, None). | Evaluated in MotionService.request; state changes may affect later calls. | model |
| 230 | supported = action.support == T2Support.SUPPORTED | Assignment / annotation | Updates supported from action.support == T2Support.SUPPORTED. | Evaluated in MotionService.request; state changes may affect later calls. | supported |
| 231 | checks = [ | Assignment / annotation | Updates checks from [MotionCheck(name='T2 support', ok=supported, detail=f'{model.availability_detail} ({action.section}, {action.sdk_call})', blocking=True)]. | Evaluated in MotionService.request; state changes may affect later calls. | checks |
| 232 | MotionCheck( | Function or method call | Applies MotionCheck to the configured arguments. | Runs when MotionService.request reaches the expression. | MotionCheck |
| 233 | name="T2 support", | Statement / continuation | Contributes name="T2 support", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 234 | ok=supported, | Statement / continuation | Contributes ok=supported, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 235 | detail=f"{model.availability_detail} ({action.section}, {action.sdk_call})", | Statement / continuation | Contributes detail=f"{model.availability_detail} ({action.section}, {action.sdk_call})", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 236 | blocking=True, | Statement / continuation | Contributes blocking=True, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 237 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | param_ok = True | Assignment / annotation | Updates param_ok from True. | Evaluated in MotionService.request; state changes may affect later calls. | param_ok |
| 240 | if action.param == "closure": | Conditional | Checks action.param == 'closure'. | Only the matching branch executes in MotionService.request. | Branch body |
| 241 | param_ok = closure is not None and math.isfinite(closure) and 0.0 &lt;= closure &lt;= 1.0 | Assignment / annotation | Updates param_ok from closure is not None and math.isfinite(closure) and (0.0 &lt;= closure &lt;= 1.0). | Evaluated in MotionService.request; state changes may affect later calls. | param_ok |
| 242 | checks.append( | Function or method call | Applies checks.append to MotionCheck(name='Closure', ok=param_ok, detail=f'{closure:.2f} (0 open, 1 closed)' if param_ok else 'A closure between 0.0 (open) and 1.0 (clos…. | Runs when MotionService.request reaches the expression. | checks.append |
| 243 | MotionCheck( | Function or method call | Applies MotionCheck to the configured arguments. | Runs when MotionService.request reaches the expression. | MotionCheck |
| 244 | name="Closure", | Statement / continuation | Contributes name="Closure", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 245 | ok=param_ok, | Statement / continuation | Contributes ok=param_ok, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 246 | detail=( | Statement / continuation | Contributes detail=( to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 247 | f"{closure:.2f} (0 open, 1 closed)" | Statement / continuation | Contributes f"{closure:.2f} (0 open, 1 closed)" to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 248 | if param_ok | Statement / continuation | Contributes if param_ok to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 249 | else "A closure between 0.0 (open) and 1.0 (closed) is required" | Statement / continuation | Contributes else "A closure between 0.0 (open) and 1.0 (closed) is required" to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 250 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | blocking=True, | Statement / continuation | Contributes blocking=True, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 252 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 255 | closure = None | Assignment / annotation | Updates closure from None. | Evaluated in MotionService.request; state changes may affect later calls. | closure |
| 256 | if action.requirement: | Conditional | Checks action.requirement. | Only the matching branch executes in MotionService.request. | Branch body |
| 257 | checks.append(MotionCheck(name="Requirement", ok=None, detail=f"{action.requirement}; not verified by the dashboard")) | Function or method call | Applies checks.append to MotionCheck(name='Requirement', ok=None, detail=f'{action.requirement}; not verified by the dashboard'). | Runs when MotionService.request reaches the expression. | checks.append |
| 258 | if action.hazard: | Conditional | Checks action.hazard. | Only the matching branch executes in MotionService.request. | Branch body |
| 259 | checks.append(MotionCheck(name="Hazard", ok=None, detail=action.hazard)) | Function or method call | Applies checks.append to MotionCheck(name='Hazard', ok=None, detail=action.hazard). | Runs when MotionService.request reaches the expression. | checks.append |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | link = snap.robot_state.link | Assignment / annotation | Updates link from snap.robot_state.link. | Evaluated in MotionService.request; state changes may affect later calls. | link |
| 262 | checks.append( | Function or method call | Applies checks.append to MotionCheck(name='Robot link', ok=link.state in (LinkState.CONNECTED, LinkState.MOCK), detail=f'{link.state.value}: {link.detail}'). | Runs when MotionService.request reaches the expression. | checks.append |
| 263 | MotionCheck( | Function or method call | Applies MotionCheck to the configured arguments. | Runs when MotionService.request reaches the expression. | MotionCheck |
| 264 | name="Robot link", | Statement / continuation | Contributes name="Robot link", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 265 | ok=link.state in (LinkState.CONNECTED, LinkState.MOCK), | Statement / continuation | Contributes ok=link.state in (LinkState.CONNECTED, LinkState.MOCK), to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 266 | detail=f"{link.state.value}: {link.detail}", | Statement / continuation | Contributes detail=f"{link.state.value}: {link.detail}", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 267 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 | mode_topic = next(t for t in snap.robot_state.topics if t.key == "robot_states") | Assignment / annotation | Updates mode_topic from next((t for t in snap.robot_state.topics if t.key == 'robot_states')). | Evaluated in MotionService.request; state changes may affect later calls. | mode_topic |
| 270 | mode_live = mode_topic.freshness.received and not mode_topic.freshness.stale | Assignment / annotation | Updates mode_live from mode_topic.freshness.received and (not mode_topic.freshness.stale). | Evaluated in MotionService.request; state changes may affect later calls. | mode_live |
| 271 | checks.append( | Function or method call | Applies checks.append to MotionCheck(name='Robot mode', ok=None, detail=f'{snap.robot_state.mode} (body control {snap.robot_state.body_control}); mode acceptability is d…. | Runs when MotionService.request reaches the expression. | checks.append |
| 272 | MotionCheck( | Function or method call | Applies MotionCheck to the configured arguments. | Runs when MotionService.request reaches the expression. | MotionCheck |
| 273 | name="Robot mode", | Statement / continuation | Contributes name="Robot mode", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 274 | ok=None, | Statement / continuation | Contributes ok=None, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 275 | detail=( | Statement / continuation | Contributes detail=( to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 276 | f"{snap.robot_state.mode} (body control {snap.robot_state.body_control}); " | Statement / continuation | Contributes f"{snap.robot_state.mode} (body control {snap.robot_state.body_control}); " to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 277 | "mode acceptability is decided by the core action validator" | Statement / continuation | Contributes "mode acceptability is decided by the core action validator" to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 278 | if mode_live | Statement / continuation | Contributes if mode_live to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 279 | else "Unknown: no fresh /robot_states" | Statement / continuation | Contributes else "Unknown: no fresh /robot_states" to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 280 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 282 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 | checks.append(MotionCheck(name="Execution path", ok=None, detail=self._execution_path_check(mode, action.id))) | Function or method call | Applies checks.append to MotionCheck(name='Execution path', ok=None, detail=self._execution_path_check(mode, action.id)). | Runs when MotionService.request reaches the expression. | checks.append |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | valid = supported and param_ok | Assignment / annotation | Updates valid from supported and param_ok. | Evaluated in MotionService.request; state changes may affect later calls. | valid |
| 286 | if not supported: | Conditional | Checks not supported. | Only the matching branch executes in MotionService.request. | Branch body |
| 287 | message = f"Rejected: {model.availability_detail}." | Assignment / annotation | Updates message from f'Rejected: {model.availability_detail}.'. | Evaluated in MotionService.request; state changes may affect later calls. | message |
| 288 | elif not param_ok: | Conditional | Checks not param_ok. | Only the matching branch executes in MotionService.request. | Branch body |
| 289 | message = "Rejected: closure must be between 0.0 and 1.0." | Assignment / annotation | Updates message from 'Rejected: closure must be between 0.0 and 1.0.'. | Evaluated in MotionService.request; state changes may affect later calls. | message |
| 290 | elif mode == MotionMode.DRY_RUN: | Conditional | Checks mode == MotionMode.DRY_RUN. | Only the matching branch executes in MotionService.request. | Branch body |
| 291 | message = "Validated only. Nothing was sent to the robot." | Assignment / annotation | Updates message from 'Validated only. Nothing was sent to the robot.'. | Evaluated in MotionService.request; state changes may affect later calls. | message |
| 292 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 293 | message = f"Validated; sent to the Booster action interface ({mode.value})." | Assignment / annotation | Updates message from f'Validated; sent to the Booster action interface ({mode.value}).'. | Evaluated in MotionService.request; state changes may affect later calls. | message |
| 294 | label = f"{action.label} ({closure:.2f})" if param_ok and closure is not None else action.label | Assignment / annotation | Updates label from f'{action.label} ({closure:.2f})' if param_ok and closure is not None else action.label. | Evaluated in MotionService.request; state changes may affect later calls. | label |
| 295 | now = time.time() * _MS | Assignment / annotation | Updates now from time.time() * _MS. | Evaluated in MotionService.request; state changes may affect later calls. | now |
| 296 | state = MotionState.VALIDATED if valid else MotionState.REJECTED | Assignment / annotation | Updates state from MotionState.VALIDATED if valid else MotionState.REJECTED. | Evaluated in MotionService.request; state changes may affect later calls. | state |
| 297 | base = dict( | Assignment / annotation | Updates base from dict(robot_id=self.robot_id, command='motion_request', execution_mode=ExecutionMode.PHYSICAL if mode == MotionMode.PHYSICAL else execution_mode_for(snap.source…. | Evaluated in MotionService.request; state changes may affect later calls. | base |
| 298 | robot_id=self.robot_id, | Statement / continuation | Contributes robot_id=self.robot_id, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 299 | command="motion_request", | Statement / continuation | Contributes command="motion_request", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 300 | execution_mode=ExecutionMode.PHYSICAL if mode == MotionMode.PHYSICAL else execution_mode_for(snap.source), | Function or method call | Applies execution_mode_for to snap.source. | Runs when MotionService.request reaches the expression. | execution_mode_for |
| 301 | request_id=request_id, | Statement / continuation | Contributes request_id=request_id, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 302 | requested_at=now, | Statement / continuation | Contributes requested_at=now, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 303 | action_id=action.id, | Statement / continuation | Contributes action_id=action.id, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 304 | label=label, | Statement / continuation | Contributes label=label, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 305 | category=action.category, | Statement / continuation | Contributes category=action.category, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 306 | mode=mode, | Statement / continuation | Contributes mode=mode, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 307 | checks=checks, | Statement / continuation | Contributes checks=checks, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 308 | source=snap.source, | Statement / continuation | Contributes source=snap.source, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 309 | closure=closure if param_ok else None, | Statement / continuation | Contributes closure=closure if param_ok else None, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 310 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 311 | if mode == MotionMode.DRY_RUN or not valid:  # physical was refused above unless the policy allowed it | Conditional | Checks mode == MotionMode.DRY_RUN or not valid. | Only the matching branch executes in MotionService.request. | Branch body |
| 312 | # Validation is synchronous: the request is terminal when recorded. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 313 | record = self._record(dict( | Assignment / annotation | Updates record from self._record(dict(base, accepted=valid, state=state, message=message, updated_at=now, finished_at=now, events=[MotionEvent(state=state, at=now, reason=message)…. | Evaluated in MotionService.request; state changes may affect later calls. | record |
| 314 | base, accepted=valid, state=state, message=message, updated_at=now, finished_at=now, | Statement / continuation | Contributes base, accepted=valid, state=state, message=message, updated_at=now, finished_at=now, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 315 | events=[MotionEvent(state=state, at=now, reason=message)], | Function or method call | Applies MotionEvent to the configured arguments. | Runs when MotionService.request reaches the expression. | MotionEvent |
| 316 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in MotionService.request; effects depend on adjacent lines. | Enclosing construct |
| 317 | self._audit(record) | Function or method call | Applies self._audit to record. | Runs when MotionService.request reaches the expression. | self._audit |
| 318 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 319 | return self._simulate(action, base, request_id, "physical" if mode == MotionMode.PHYSICAL else "simulate") | Return | Exits with self._simulate(action, base, request_id, 'physical' if mode == MotionMode.PHYSICAL else 'simulate'). | Control and any result return to the caller. | Caller |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | def physical_facts(self) -&gt; PhysicalFacts: | Function definition | Binds physical_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | physical_facts |
| 322 | """Booster's physical side: the action port's hardware adapter and its own physical switch.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 323 | if self._actions is None: | Conditional | Checks self._actions is None. | Only the matching branch executes in MotionService.physical_facts. | Branch body |
| 324 | return PhysicalFacts(False, False, NO_PORT_DETAIL, ( | Return | Exits with PhysicalFacts(False, False, NO_PORT_DETAIL, (PhysicalPrerequisite(key='action_interface', name='Booster action interface loaded', ok=False, deta…. | Control and any result return to the caller. | Caller |
| 325 | PhysicalPrerequisite(key="action_interface", name="Booster action interface loaded", ok=False, detail=NO_PORT_DETAIL), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when MotionService.physical_facts reaches the expression. | PhysicalPrerequisite |
| 326 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in MotionService.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 327 | facts = self._actions.facts() | Assignment / annotation | Updates facts from self._actions.facts(). | Evaluated in MotionService.physical_facts; state changes may affect later calls. | facts |
| 328 | return PhysicalFacts( | Return | Exits with PhysicalFacts(supports_physical=facts.real_adapter, backend_configured=facts.hardware_reason is None, backend_detail=facts.hardware_reason or 'B…. | Control and any result return to the caller. | Caller |
| 329 | supports_physical=facts.real_adapter, | Statement / continuation | Contributes supports_physical=facts.real_adapter, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 330 | backend_configured=facts.hardware_reason is None, | Statement / continuation | Contributes backend_configured=facts.hardware_reason is None, to the surrounding expression, declaration or configuration. | Interpreted in MotionService.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 331 | backend_detail=facts.hardware_reason or "Booster RPC service configured", | Statement / continuation | Contributes backend_detail=facts.hardware_reason or "Booster RPC service configured", to the surrounding expression, declaration or configuration. | Interpreted in MotionService.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 332 | robot_prerequisites=( | Statement / continuation | Contributes robot_prerequisites=( to the surrounding expression, declaration or configuration. | Interpreted in MotionService.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 333 | PhysicalPrerequisite(key="action_interface", name="Booster action interface loaded", ok=True), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when MotionService.physical_facts reaches the expression. | PhysicalPrerequisite |
| 334 | PhysicalPrerequisite(key="port_physical_gate", name="Booster action port physical switch", ok=facts.physical_enabled, | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when MotionService.physical_facts reaches the expression. | PhysicalPrerequisite |
| 335 | detail="The port is built with physical execution off"), | Statement / continuation | Contributes detail="The port is built with physical execution off"), to the surrounding expression, declaration or configuration. | Interpreted in MotionService.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 336 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 339 | def _simulate(self, action: MotionAction, base: dict[str, Any], request_id: Optional[str], port_mode: str = "simulate") -&gt; MotionRequestRecord: | Function definition | Binds _simulate with arguments self, action: MotionAction, base: dict[str, Any], request_id: Optional[str], port_mode: str='simulate' . | Defines the callable during module or class initialization; body runs on invocation. | _simulate |
| 340 | if self._actions is None: | Conditional | Checks self._actions is None. | Only the matching branch executes in MotionService._simulate. | Branch body |
| 341 | raise MotionRefused(ErrorCode.COMMAND_DISABLED, NO_PORT_DETAIL, robot_id=self.robot_id, details={"reason": "no_action_interface"}) | Exception | Raises MotionRefused(ErrorCode.COMMAND_DISABLED, NO_PORT_DETAIL, robot_id=self.robot_id, details={'reason': 'no_action_interface'}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 342 | if request_id is None: | Conditional | Checks request_id is None. | Only the matching branch executes in MotionService._simulate. | Branch body |
| 343 | raise ValueError("simulate needs a request id")  # MotionRequests always gives one | Exception | Raises ValueError('simulate needs a request id'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 344 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MotionService._simulate; effects depend on adjacent lines. | Enclosing construct |
| 345 | if action.param == "closure": | Conditional | Checks action.param == 'closure'. | Only the matching branch executes in MotionService._simulate. | Branch body |
| 346 | port_record = self._actions.submit(request_id, action.id, port_mode, closure=base.get("closure")) | Assignment / annotation | Updates port_record from self._actions.submit(request_id, action.id, port_mode, closure=base.get('closure')). | Evaluated in MotionService._simulate; state changes may affect later calls. | port_record |
| 347 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MotionService._simulate; effects depend on adjacent lines. | Enclosing construct |
| 348 | port_record = self._actions.submit(request_id, action.id, port_mode) | Assignment / annotation | Updates port_record from self._actions.submit(request_id, action.id, port_mode). | Evaluated in MotionService._simulate; state changes may affect later calls. | port_record |
| 349 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in MotionService._simulate; effects depend on adjacent lines. | Enclosing construct |
| 350 | mapped = _PORT_ERRORS.get(type(exc).__name__) | Assignment / annotation | Updates mapped from _PORT_ERRORS.get(type(exc).__name__). | Evaluated in MotionService._simulate; state changes may affect later calls. | mapped |
| 351 | if mapped is None: | Conditional | Checks mapped is None. | Only the matching branch executes in MotionService._simulate. | Branch body |
| 352 | raise MotionRefused( | Exception | Raises MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, f'Booster action interface error ({type(exc).__name__})', robot_id=self.robot_id, details={'reason'…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 353 | ErrorCode.RUNTIME_UNAVAILABLE, f"Booster action interface error ({type(exc).__name__})", | Function or method call | Applies type to exc. | Runs when MotionService._simulate reaches the expression. | type |
| 354 | robot_id=self.robot_id, details={"reason": "action_interface_error"}, | Statement / continuation | Contributes robot_id=self.robot_id, details={"reason": "action_interface_error"}, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._simulate; effects depend on adjacent lines. | Enclosing construct |
| 355 | ) from exc | Statement / continuation | Contributes ) from exc to the surrounding expression, declaration or configuration. | Interpreted in MotionService._simulate; effects depend on adjacent lines. | Enclosing construct |
| 356 | code, reason = mapped | Assignment / annotation | Updates (code, reason) from mapped. | Evaluated in MotionService._simulate; state changes may affect later calls. | (code, reason) |
| 357 | details: dict[str, Any] = {"reason": reason} | Assignment / annotation | Updates details from {'reason': reason}. | Evaluated in MotionService._simulate; state changes may affect later calls. | details |
| 358 | if getattr(exc, "active_request_id", None): | Conditional | Checks getattr(exc, 'active_request_id', None). | Only the matching branch executes in MotionService._simulate. | Branch body |
| 359 | details["active_request_id"] = exc.active_request_id | Assignment / annotation | Updates details['active_request_id'] from exc.active_request_id. | Evaluated in MotionService._simulate; state changes may affect later calls. | details['active_request_id'] |
| 360 | self._logs.add(Severity.WARN, "motions", f"Simulation of {action.label} refused: {exc}", robot_id=self.robot_id, | Function or method call | Applies self._logs.add to Severity.WARN, 'motions', f'Simulation of {action.label} refused: {exc}'. | Runs when MotionService._simulate reaches the expression. | self._logs.add |
| 361 | category="motion", code="command_refused", request_id=request_id, execution_mode=port_mode, | Statement / continuation | Contributes category="motion", code="command_refused", request_id=request_id, execution_mode=port_mode, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._simulate; effects depend on adjacent lines. | Enclosing construct |
| 362 | details={"action_id": action.id, "reason": reason}) | Statement / continuation | Contributes details={"action_id": action.id, "reason": reason}) to the surrounding expression, declaration or configuration. | Interpreted in MotionService._simulate; effects depend on adjacent lines. | Enclosing construct |
| 363 | raise MotionRefused(code, str(exc), robot_id=self.robot_id, details=details) from exc | Exception | Raises MotionRefused(code, str(exc), robot_id=self.robot_id, details=details). | Unwinds until a compatible handler catches it. | Exception handlers |
| 364 | backend = "hardware" if port_mode == "physical" else "simulation" | Assignment / annotation | Updates backend from 'hardware' if port_mode == 'physical' else 'simulation'. | Evaluated in MotionService._simulate; state changes may affect later calls. | backend |
| 365 | record = self._record(self._merge(dict(base, accepted=True, message="", state=MotionState.ACCEPTED, backend=backend, | Assignment / annotation | Updates record from self._record(self._merge(dict(base, accepted=True, message='', state=MotionState.ACCEPTED, backend=backend, physical=port_mode == 'physical'), port_record)). | Evaluated in MotionService._simulate; state changes may affect later calls. | record |
| 366 | physical=port_mode == "physical"), port_record)) | Statement / continuation | Contributes physical=port_mode == "physical"), port_record)) to the surrounding expression, declaration or configuration. | Interpreted in MotionService._simulate; effects depend on adjacent lines. | Enclosing construct |
| 367 | self._audit(record) | Function or method call | Applies self._audit to record. | Runs when MotionService._simulate reaches the expression. | self._audit |
| 368 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in MotionService; effects depend on adjacent lines. | Enclosing construct |
| 371 | def _merge(fields: dict[str, Any], port_record: Any) -&gt; dict[str, Any]: | Function definition | Binds _merge with arguments fields: dict[str, Any], port_record: Any . | Defines the callable during module or class initialization; body runs on invocation. | _merge |
| 372 | state = MotionState(port_record.state.value) | Assignment / annotation | Updates state from MotionState(port_record.state.value). | Evaluated in MotionService._merge; state changes may affect later calls. | state |
| 373 | return dict( | Return | Exits with dict(fields, state=state, accepted=state != MotionState.REJECTED, message=port_record.reason, requested_at=port_record.requested_at * _MS, start…. | Control and any result return to the caller. | Caller |
| 374 | fields, | Statement / continuation | Contributes fields, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._merge; effects depend on adjacent lines. | Enclosing construct |
| 375 | state=state, | Statement / continuation | Contributes state=state, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._merge; effects depend on adjacent lines. | Enclosing construct |
| 376 | accepted=state != MotionState.REJECTED, | Statement / continuation | Contributes accepted=state != MotionState.REJECTED, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._merge; effects depend on adjacent lines. | Enclosing construct |
| 377 | message=port_record.reason, | Statement / continuation | Contributes message=port_record.reason, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._merge; effects depend on adjacent lines. | Enclosing construct |
| 378 | # One clock per record: the action port's, for every time of a dispatched request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 379 | requested_at=port_record.requested_at * _MS, | Statement / continuation | Contributes requested_at=port_record.requested_at * _MS, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._merge; effects depend on adjacent lines. | Enclosing construct |
| 380 | started_at=port_record.started_at * _MS if port_record.started_at is not None else None, | Statement / continuation | Contributes started_at=port_record.started_at * _MS if port_record.started_at is not None else None, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._merge; effects depend on adjacent lines. | Enclosing construct |
| 381 | updated_at=port_record.updated_at * _MS, | Statement / continuation | Contributes updated_at=port_record.updated_at * _MS, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._merge; effects depend on adjacent lines. | Enclosing construct |
| 382 | finished_at=port_record.finished_at * _MS if port_record.finished_at is not None else None, | Statement / continuation | Contributes finished_at=port_record.finished_at * _MS if port_record.finished_at is not None else None, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._merge; effects depend on adjacent lines. | Enclosing construct |
| 383 | events=[MotionEvent(state=MotionState(e.state.value), at=e.at * _MS, reason=e.reason) for e in port_record.events], | Function or method call | Applies MotionEvent to the configured arguments. | Runs when MotionService._merge reaches the expression. | MotionEvent |
| 384 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 | def _record(self, fields: dict[str, Any]) -&gt; MotionRequestRecord: | Function definition | Binds _record with arguments self, fields: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _record |
| 387 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 388 | self._seq += 1 | Assignment / annotation | Updates self._seq from 1. | Evaluated in MotionService._record; state changes may affect later calls. | self._seq |
| 389 | record = MotionRequestRecord(seq=self._seq, **fields) | Assignment / annotation | Updates record from MotionRequestRecord(seq=self._seq, **fields). | Evaluated in MotionService._record; state changes may affect later calls. | record |
| 390 | if record.request_id is not None: | Conditional | Checks record.request_id is not None. | Only the matching branch executes in MotionService._record. | Branch body |
| 391 | self._records[record.request_id] = record | Assignment / annotation | Updates self._records[record.request_id] from record. | Evaluated in MotionService._record; state changes may affect later calls. | self._records[record.request_id] |
| 392 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in MotionService._record; effects depend on adjacent lines. | Enclosing construct |
| 393 | self._records[f"#{record.seq}"] = record | Assignment / annotation | Updates self._records[f'#{record.seq}'] from record. | Evaluated in MotionService._record; state changes may affect later calls. | self._records[f'#{record.seq}'] |
| 394 | while len(self._records) &gt; self._history: | Conditional loop | Repeats while len(self._records) &gt; self._history is true. | Runs until the guard changes or control exits. | Loop body |
| 395 | self._records.popitem(last=False) | Function or method call | Applies self._records.popitem to the configured arguments. | Runs when MotionService._record reaches the expression. | self._records.popitem |
| 396 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 397 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 398 | def _audit(self, record: MotionRequestRecord) -&gt; None: | Function definition | Binds _audit with arguments self, record: MotionRequestRecord . | Defines the callable during module or class initialization; body runs on invocation. | _audit |
| 399 | """One log line per lifecycle state reached (request, then its terminal state once).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 400 | key = (record.request_id or f"#{record.seq}", record.state) | Assignment / annotation | Updates key from (record.request_id or f'#{record.seq}', record.state). | Evaluated in MotionService._audit; state changes may affect later calls. | key |
| 401 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 402 | if key in self._audited: | Conditional | Checks key in self._audited. | Only the matching branch executes in MotionService._audit. | Branch body |
| 403 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 404 | self._audited.add(key) | Function or method call | Applies self._audited.add to key. | Runs when MotionService._audit reaches the expression. | self._audited.add |
| 405 | ok = record.state in (MotionState.VALIDATED, MotionState.ACCEPTED, MotionState.RUNNING, MotionState.COMPLETED) | Assignment / annotation | Updates ok from record.state in (MotionState.VALIDATED, MotionState.ACCEPTED, MotionState.RUNNING, MotionState.COMPLETED). | Evaluated in MotionService._audit; state changes may affect later calls. | ok |
| 406 | self._logs.add( | Function or method call | Applies self._logs.add to Severity.INFO if ok else Severity.WARN, 'motions', f'{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.val…. | Runs when MotionService._audit reaches the expression. | self._logs.add |
| 407 | Severity.INFO if ok else Severity.WARN, | Statement / continuation | Contributes Severity.INFO if ok else Severity.WARN, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._audit; effects depend on adjacent lines. | Enclosing construct |
| 408 | "motions", | Statement / continuation | Contributes "motions", to the surrounding expression, declaration or configuration. | Interpreted in MotionService._audit; effects depend on adjacent lines. | Enclosing construct |
| 409 | f"{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.value}", | Statement / continuation | Contributes f"{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.value}", to the surrounding expression, declaration or configuration. | Interpreted in MotionService._audit; effects depend on adjacent lines. | Enclosing construct |
| 410 | robot_id=self.robot_id, category="motion", code=f"motion_{record.state.value.lower()}", request_id=record.request_id, | Function or method call | Applies record.state.value.lower to the configured arguments. | Runs when MotionService._audit reaches the expression. | record.state.value.lower |
| 411 | execution_mode=record.mode.value, details={"action_id": record.action_id, "backend": record.backend, "physical": record.physical}, | Statement / continuation | Contributes execution_mode=record.mode.value, details={"action_id": record.action_id, "backend": record.backend, "physical": record.physical}, to the surrounding expression, declaration or configuration. | Interpreted in MotionService._audit; effects depend on adjacent lines. | Enclosing construct |
| 412 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 | def _refresh(self, record: MotionRequestRecord) -&gt; MotionRequestRecord: | Function definition | Binds _refresh with arguments self, record: MotionRequestRecord . | Defines the callable during module or class initialization; body runs on invocation. | _refresh |
| 415 | """A dispatched request's current state, from the action port (validation records are final).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 416 | if record.backend == "validation" or self._actions is None or record.request_id is None: | Conditional | Checks record.backend == 'validation' or self._actions is None or record.request_id is None. | Only the matching branch executes in MotionService._refresh. | Branch body |
| 417 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 418 | port_record = self._actions.get(record.request_id) | Assignment / annotation | Updates port_record from self._actions.get(record.request_id). | Evaluated in MotionService._refresh; state changes may affect later calls. | port_record |
| 419 | if port_record is None: | Conditional | Checks port_record is None. | Only the matching branch executes in MotionService._refresh. | Branch body |
| 420 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 421 | kept = record.model_dump(exclude={"state", "accepted", "message", "requested_at", "started_at", "updated_at", "finished_at", "events"}) | Assignment / annotation | Updates kept from record.model_dump(exclude={'state', 'accepted', 'message', 'requested_at', 'started_at', 'updated_at', 'finished_at', 'events'}). | Evaluated in MotionService._refresh; state changes may affect later calls. | kept |
| 422 | current = MotionRequestRecord(**self._merge(kept, port_record)) | Assignment / annotation | Updates current from MotionRequestRecord(**self._merge(kept, port_record)). | Evaluated in MotionService._refresh; state changes may affect later calls. | current |
| 423 | if current.finished_at is not None: | Conditional | Checks current.finished_at is not None. | Only the matching branch executes in MotionService._refresh. | Branch body |
| 424 | self._audit(current) | Function or method call | Applies self._audit to current. | Runs when MotionService._refresh reaches the expression. | self._audit |
| 425 | return current | Return | Exits with current. | Control and any result return to the caller. | Caller |
| 426 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 427 | # ---- reads ------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 428 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 429 | def get(self, request_id: str) -&gt; Optional[MotionRequestRecord]: | Function definition | Binds get with arguments self, request_id: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 430 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 431 | record = self._records.get(request_id) | Assignment / annotation | Updates record from self._records.get(request_id). | Evaluated in MotionService.get; state changes may affect later calls. | record |
| 432 | return self._refresh(record) if record is not None else None | Return | Exits with self._refresh(record) if record is not None else None. | Control and any result return to the caller. | Caller |
| 433 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 434 | def reported_actions(self) -&gt; Optional[ReportedActions]: | Function definition | Binds reported_actions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | reported_actions |
| 435 | """What the robot reports doing (/robot_states current_actions); read-only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 436 | snap = self._status.snapshot() | Assignment / annotation | Updates snap from self._status.snapshot(). | Evaluated in MotionService.reported_actions; state changes may affect later calls. | snap |
| 437 | topic = next((t for t in snap.robot_state.topics if t.key == "robot_states"), None) | Assignment / annotation | Updates topic from next((t for t in snap.robot_state.topics if t.key == 'robot_states'), None). | Evaluated in MotionService.reported_actions; state changes may affect later calls. | topic |
| 438 | if topic is None: | Conditional | Checks topic is None. | Only the matching branch executes in MotionService.reported_actions. | Branch body |
| 439 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 440 | received, stale = topic.freshness.received, topic.freshness.stale | Assignment / annotation | Updates (received, stale) from (topic.freshness.received, topic.freshness.stale). | Evaluated in MotionService.reported_actions; state changes may affect later calls. | (received, stale) |
| 441 | detail = ( | Assignment / annotation | Updates detail from f'{topic.topic}: actions the robot reports running (not requested by the dashboard)' if received else f'No {topic.topic} received yet'. | Evaluated in MotionService.reported_actions; state changes may affect later calls. | detail |
| 442 | f"{topic.topic}: actions the robot reports running (not requested by the dashboard)" | Statement / continuation | Contributes f"{topic.topic}: actions the robot reports running (not requested by the dashboard)" to the surrounding expression, declaration or configuration. | Interpreted in MotionService.reported_actions; effects depend on adjacent lines. | Enclosing construct |
| 443 | if received | Statement / continuation | Contributes if received to the surrounding expression, declaration or configuration. | Interpreted in MotionService.reported_actions; effects depend on adjacent lines. | Enclosing construct |
| 444 | else f"No {topic.topic} received yet" | Statement / continuation | Contributes else f"No {topic.topic} received yet" to the surrounding expression, declaration or configuration. | Interpreted in MotionService.reported_actions; effects depend on adjacent lines. | Enclosing construct |
| 445 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 446 | return ReportedActions( | Return | Exits with ReportedActions(actions=list(snap.robot_state.actions) if received else [], received=received, stale=stale, detail=detail). | Control and any result return to the caller. | Caller |
| 447 | actions=list(snap.robot_state.actions) if received else [], received=received, stale=stale, detail=detail | Function or method call | Applies list to snap.robot_state.actions. | Runs when MotionService.reported_actions reaches the expression. | list |
| 448 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 450 | def prerequisites(self) -&gt; list[MotionPrerequisite]: | Function definition | Binds prerequisites with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | prerequisites |
| 451 | """The Booster action port reports no session prerequisites.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 452 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 453 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 454 | def log(self, limit: int = 50) -&gt; list[MotionRequestRecord]: | Function definition | Binds log with arguments self, limit: int=50 . | Defines the callable during module or class initialization; body runs on invocation. | log |
| 455 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 456 | records = list(self._records.values())[-limit:][::-1] | Assignment / annotation | Updates records from list(self._records.values())[-limit:][::-1]. | Evaluated in MotionService.log; state changes may affect later calls. | records |
| 457 | return [self._refresh(r) for r in records] | Return | Exits with [self._refresh(r) for r in records]. | Control and any result return to the caller. | Caller |

<a id="f-e93decfa4ce562"></a>

#### 10.299 Booster_T2/dashboard/backend/app/robots/booster_t2/navigation.py

- Package and format — · python · dashboard Python service. 47 lines.
- Role Booster T2 navigation in the common model (Stage 26)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/navigation.py](part_036.md#f-2e5efa3e558c27), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c).
- Definitions booster_navigation_snapshot L28.

**Original source with line numbers**

```python
    1  """Booster T2 navigation in the common model (Stage 26).
    2  
    3  This project has no Booster navigation interface: no SLAM / map server, no
    4  localization, no planner and no goal or cancel interface (no navigation ROS
    5  action or topic in the Booster application). Navigation is unsupported and
    6  every navigation command is refused; the teleop STOP is not a navigation stop.
    7  
    8  The one navigation-relevant read that exists is the robot's odometry pose
    9  (``/odometer_state`` via ``StatusService``, frame ``odom``, Stage 11
   10  freshness). It is shown as a pose, never as localization.
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  from typing import Optional
   16  
   17  from app.models.navigation import Pose, NavigationSnapshot
   18  from app.models.robots import CapabilitySupport
   19  from app.models.sensors import SensorOrigin, SensorSource, SensorState
   20  from app.models.status import DashboardSnapshot, DataSource
   21  from app.robots.navigation import nav_section, no_navigation_snapshot
   22  from app.robots.sensors import number, state_from
   23  
   24  BOOSTER_T2_ID = "booster_t2"
   25  NO_NAVIGATION = "Booster T2 has no navigation interface in this project (no map server, localization, planner or goal interface)"
   26  
   27  
   28  def booster_navigation_snapshot(snap: Optional[DashboardSnapshot], capability: CapabilitySupport) -> NavigationSnapshot:
   29      if snap is None:
   30          pose = nav_section("pose", SensorState.UNAVAILABLE, reason="Booster T2 feed not attached in this backend")
   31          return no_navigation_snapshot(BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={"pose": pose})
   32      origin = SensorOrigin.MOCK if snap.source == DataSource.MOCK else SensorOrigin.ROBOT
   33      topic = next(t for t in snap.robot_state.topics if t.key == "odometer")
   34      o = snap.robot_state.odometry
   35      x, y = (number(o.x), number(o.y)) if o is not None else (None, None)
   36      values = Pose(frame="odom", x=x, y=y, yaw=number(o.theta)) if o is not None and x is not None and y is not None else None
   37      state = state_from(topic.freshness, topic.error)
   38      reason = {
   39          SensorState.ERROR: f"{topic.topic}: {topic.error}",
   40          SensorState.NO_DATA: f"No data on {topic.topic}",
   41          SensorState.STALE: f"{topic.topic}: last update {topic.freshness.age_ms} ms ago (stale after {topic.freshness.stale_after_ms} ms)",
   42      }.get(state, "Odometry pose (frame odom); not localization")
   43      pose = nav_section("pose", state, values=values, freshness=topic.freshness, source=topic.topic, origin=origin, reason=reason)
   44      return no_navigation_snapshot(
   45          BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={"pose": pose}, origin=origin,
   46          sources=[SensorSource(key="odometer", name=topic.topic, state=state, rate_hz=topic.rate_hz, freshness=topic.freshness, error=topic.error)],
   47      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 navigation in the common model (Stage 26). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | This project has no Booster navigation interface: no SLAM / map server, no | Statement / continuation | Contributes This project has no Booster navigation interface: no SLAM / map server, no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | localization, no planner and no goal or cancel interface (no navigation ROS | Statement / continuation | Contributes localization, no planner and no goal or cancel interface (no navigation ROS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | action or topic in the Booster application). Navigation is unsupported and | Statement / continuation | Contributes action or topic in the Booster application). Navigation is unsupported and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | every navigation command is refused; the teleop STOP is not a navigation stop. | Statement / continuation | Contributes every navigation command is refused; the teleop STOP is not a navigation stop. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | The one navigation-relevant read that exists is the robot's odometry pose | Statement / continuation | Contributes The one navigation-relevant read that exists is the robot's odometry pose to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | (``/odometer_state`` via ``StatusService``, frame ``odom``, Stage 11 | Statement / continuation | Contributes (``/odometer_state`` via ``StatusService``, frame ``odom``, Stage 11 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | freshness). It is shown as a pose, never as localization. | Statement / continuation | Contributes freshness). It is shown as a pose, never as localization. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from app.models.navigation import Pose, NavigationSnapshot | Python import | from app.models.navigation import Pose, NavigationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.robots import CapabilitySupport | Python import | from app.models.robots import CapabilitySupport | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.models.sensors import SensorOrigin, SensorSource, SensorState | Python import | from app.models.sensors import SensorOrigin, SensorSource, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.models.status import DashboardSnapshot, DataSource | Python import | from app.models.status import DashboardSnapshot, DataSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.robots.navigation import nav_section, no_navigation_snapshot | Python import | from app.robots.navigation import nav_section, no_navigation_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.robots.sensors import number, state_from | Python import | from app.robots.sensors import number, state_from | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | BOOSTER_T2_ID = "booster_t2" | Assignment / annotation | Updates BOOSTER_T2_ID from 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_T2_ID |
| 25 | NO_NAVIGATION = "Booster T2 has no navigation interface in this project (no map server, localization, planner or goal interface)" | Assignment / annotation | Updates NO_NAVIGATION from 'Booster T2 has no navigation interface in this project (no map server, localization, planner or goal interface)'. | Evaluated in module / file scope; state changes may affect later calls. | NO_NAVIGATION |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def booster_navigation_snapshot(snap: Optional[DashboardSnapshot], capability: CapabilitySupport) -&gt; NavigationSnapshot: | Function definition | Binds booster_navigation_snapshot with arguments snap: Optional[DashboardSnapshot], capability: CapabilitySupport . | Defines the callable during module or class initialization; body runs on invocation. | booster_navigation_snapshot |
| 29 | if snap is None: | Conditional | Checks snap is None. | Only the matching branch executes in booster_navigation_snapshot. | Branch body |
| 30 | pose = nav_section("pose", SensorState.UNAVAILABLE, reason="Booster T2 feed not attached in this backend") | Assignment / annotation | Updates pose from nav_section('pose', SensorState.UNAVAILABLE, reason='Booster T2 feed not attached in this backend'). | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | pose |
| 31 | return no_navigation_snapshot(BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={"pose": pose}) | Return | Exits with no_navigation_snapshot(BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={'pose': pose}). | Control and any result return to the caller. | Caller |
| 32 | origin = SensorOrigin.MOCK if snap.source == DataSource.MOCK else SensorOrigin.ROBOT | Assignment / annotation | Updates origin from SensorOrigin.MOCK if snap.source == DataSource.MOCK else SensorOrigin.ROBOT. | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | origin |
| 33 | topic = next(t for t in snap.robot_state.topics if t.key == "odometer") | Assignment / annotation | Updates topic from next((t for t in snap.robot_state.topics if t.key == 'odometer')). | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | topic |
| 34 | o = snap.robot_state.odometry | Assignment / annotation | Updates o from snap.robot_state.odometry. | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | o |
| 35 | x, y = (number(o.x), number(o.y)) if o is not None else (None, None) | Assignment / annotation | Updates (x, y) from (number(o.x), number(o.y)) if o is not None else (None, None). | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | (x, y) |
| 36 | values = Pose(frame="odom", x=x, y=y, yaw=number(o.theta)) if o is not None and x is not None and y is not None else None | Assignment / annotation | Updates values from Pose(frame='odom', x=x, y=y, yaw=number(o.theta)) if o is not None and x is not None and (y is not None) else None. | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | values |
| 37 | state = state_from(topic.freshness, topic.error) | Assignment / annotation | Updates state from state_from(topic.freshness, topic.error). | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | state |
| 38 | reason = { | Assignment / annotation | Updates reason from {SensorState.ERROR: f'{topic.topic}: {topic.error}', SensorState.NO_DATA: f'No data on {topic.topic}', SensorState.STALE: f'{topic.topic}: last update {topic.f…. | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | reason |
| 39 | SensorState.ERROR: f"{topic.topic}: {topic.error}", | Statement / continuation | Contributes SensorState.ERROR: f"{topic.topic}: {topic.error}", to the surrounding expression, declaration or configuration. | Interpreted in booster_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 40 | SensorState.NO_DATA: f"No data on {topic.topic}", | Statement / continuation | Contributes SensorState.NO_DATA: f"No data on {topic.topic}", to the surrounding expression, declaration or configuration. | Interpreted in booster_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 41 | SensorState.STALE: f"{topic.topic}: last update {topic.freshness.age_ms} ms ago (stale after {topic.freshness.stale_after_ms} ms)", | Statement / continuation | Contributes SensorState.STALE: f"{topic.topic}: last update {topic.freshness.age_ms} ms ago (stale after {topic.freshness.stale_after_ms} ms)", to the surrounding expression, declaration or configuration. | Interpreted in booster_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 42 | }.get(state, "Odometry pose (frame odom); not localization") | Statement / continuation | Contributes }.get(state, "Odometry pose (frame odom); not localization") to the surrounding expression, declaration or configuration. | Interpreted in booster_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 43 | pose = nav_section("pose", state, values=values, freshness=topic.freshness, source=topic.topic, origin=origin, reason=reason) | Assignment / annotation | Updates pose from nav_section('pose', state, values=values, freshness=topic.freshness, source=topic.topic, origin=origin, reason=reason). | Evaluated in booster_navigation_snapshot; state changes may affect later calls. | pose |
| 44 | return no_navigation_snapshot( | Return | Exits with no_navigation_snapshot(BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={'pose': pose}, origin=origin, sources=[SensorSource(key='odometer', n…. | Control and any result return to the caller. | Caller |
| 45 | BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={"pose": pose}, origin=origin, | Statement / continuation | Contributes BOOSTER_T2_ID, capability, NO_NAVIGATION, sections={"pose": pose}, origin=origin, to the surrounding expression, declaration or configuration. | Interpreted in booster_navigation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 46 | sources=[SensorSource(key="odometer", name=topic.topic, state=state, rate_hz=topic.rate_hz, freshness=topic.freshness, error=topic.error)], | Function or method call | Applies SensorSource to the configured arguments. | Runs when booster_navigation_snapshot reaches the expression. | SensorSource |
| 47 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-4f07d1c6e7f195"></a>

#### 10.300 Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py

- Package and format — · python · dashboard Python service. 52 lines.
- Role Booster T2 perception in the common model (Stage 25)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/perception.py](part_040.md#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](part_040.md#f-de85983446ee93), [Booster_T2/dashboard/backend/app/services/perception_service.py](part_042.md#f-1c413fc1cf3b54), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316).
- Definitions booster_perception_snapshot L45.

**Original source with line numbers**

```python
    1  """Booster T2 perception in the common model (Stage 25).
    2  
    3  There is no Booster perception feed today. The cameras' images (head and
    4  waist, colour and depth, discovered on the ROS 2 graph) are shown on the
    5  Teleop page as images only; no perception output is derived from them, and the SDK
    6  ``VisionClient`` (object / face detection) supports K1 and T1, not T2. Every
    7  section is therefore NOT_REPORTED with that reason; nothing is simulated in
    8  production. A perception source (a future Booster-side publisher, or a test
    9  fixture) can be injected into the adapter; its frames go through the common
   10  normalizer unchanged.
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  from typing import Optional
   16  
   17  from app.models.perception import PerceptionSnapshot
   18  from app.models.robots import CapabilitySupport
   19  from app.models.sensors import SensorState
   20  from app.robots.perception import PerceptionSource, perception_snapshot, placeholder_perception
   21  
   22  BOOSTER_T2_ID = "booster_t2"
   23  CAMERAS = ("Head stereo camera", "Waist stereo camera")
   24  
   25  NO_STREAM = (
   26      "Camera images (head / waist, colour / depth) are shown on the Teleop page; "
   27      "this page shows perception results, and no Booster perception source produces them"
   28  )
   29  NO_PIPELINE = (
   30      "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) "
   31      "supports K1 and T1 only, not T2; a project pipeline is not built yet"
   32  )
   33  NO_DEPTH = "Depth images are shown on the Teleop page; no point cloud or depth perception result is published to the dashboard"
   34  
   35  REASONS = {
   36      "camera": NO_STREAM,
   37      "depth": NO_DEPTH,
   38      "detections": NO_PIPELINE,
   39      "segmentation": NO_PIPELINE,
   40      "point_cloud": NO_DEPTH,
   41      "tracked_objects": NO_PIPELINE,
   42  }
   43  
   44  
   45  def booster_perception_snapshot(source: Optional[PerceptionSource], capability: CapabilitySupport) -> PerceptionSnapshot:
   46      if source is None:
   47          # The T2 has cameras, but nothing brings their data to the dashboard: NOT_REPORTED, with the reason.
   48          return placeholder_perception(
   49              BOOSTER_T2_ID, capability, REASONS, CAMERAS, state=SensorState.NOT_REPORTED,
   50              detail="No Booster perception source is integrated: nothing on the Perception page is live or simulated",
   51          )
   52      return perception_snapshot(BOOSTER_T2_ID, capability, source, devices=CAMERAS)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 perception in the common model (Stage 25). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | There is no Booster perception feed today. The cameras' images (head and | Statement / continuation | Contributes There is no Booster perception feed today. The cameras' images (head and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | waist, colour and depth, discovered on the ROS 2 graph) are shown on the | Statement / continuation | Contributes waist, colour and depth, discovered on the ROS 2 graph) are shown on the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | Teleop page as images only; no perception output is derived from them, and the SDK | Statement / continuation | Contributes Teleop page as images only; no perception output is derived from them, and the SDK to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ``VisionClient`` (object / face detection) supports K1 and T1, not T2. Every | Statement / continuation | Contributes ``VisionClient`` (object / face detection) supports K1 and T1, not T2. Every to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | section is therefore NOT_REPORTED with that reason; nothing is simulated in | Statement / continuation | Contributes section is therefore NOT_REPORTED with that reason; nothing is simulated in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | production. A perception source (a future Booster-side publisher, or a test | Statement / continuation | Contributes production. A perception source (a future Booster-side publisher, or a test to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | fixture) can be injected into the adapter; its frames go through the common | Statement / continuation | Contributes fixture) can be injected into the adapter; its frames go through the common to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | normalizer unchanged. | Statement / continuation | Contributes normalizer unchanged. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.models.robots import CapabilitySupport | Python import | from app.models.robots import CapabilitySupport | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.models.sensors import SensorState | Python import | from app.models.sensors import SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.robots.perception import PerceptionSource, perception_snapshot, placeholder_perception | Python import | from app.robots.perception import PerceptionSource, perception_snapshot, placeholder_perception | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | BOOSTER_T2_ID = "booster_t2" | Assignment / annotation | Updates BOOSTER_T2_ID from 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | BOOSTER_T2_ID |
| 23 | CAMERAS = ("Head stereo camera", "Waist stereo camera") | Assignment / annotation | Updates CAMERAS from ('Head stereo camera', 'Waist stereo camera'). | Evaluated in module / file scope; state changes may affect later calls. | CAMERAS |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | NO_STREAM = ( | Assignment / annotation | Updates NO_STREAM from 'Camera images (head / waist, colour / depth) are shown on the Teleop page; this page shows perception results, and no Booster perception source produces them'. | Evaluated in module / file scope; state changes may affect later calls. | NO_STREAM |
| 26 | "Camera images (head / waist, colour / depth) are shown on the Teleop page; " | Statement / continuation | Contributes "Camera images (head / waist, colour / depth) are shown on the Teleop page; " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | "this page shows perception results, and no Booster perception source produces them" | Statement / continuation | Contributes "this page shows perception results, and no Booster perception source produces them" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | NO_PIPELINE = ( | Assignment / annotation | Updates NO_PIPELINE from 'No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not bu…. | Evaluated in module / file scope; state changes may affect later calls. | NO_PIPELINE |
| 30 | "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) " | Statement / continuation | Contributes "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | "supports K1 and T1 only, not T2; a project pipeline is not built yet" | Statement / continuation | Contributes "supports K1 and T1 only, not T2; a project pipeline is not built yet" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | NO_DEPTH = "Depth images are shown on the Teleop page; no point cloud or depth perception result is published to the dashboard" | Assignment / annotation | Updates NO_DEPTH from 'Depth images are shown on the Teleop page; no point cloud or depth perception result is published to the dashboard'. | Evaluated in module / file scope; state changes may affect later calls. | NO_DEPTH |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | REASONS = { | Assignment / annotation | Updates REASONS from {'camera': NO_STREAM, 'depth': NO_DEPTH, 'detections': NO_PIPELINE, 'segmentation': NO_PIPELINE, 'point_cloud': NO_DEPTH, 'tracked_objects': NO_PIPELINE}. | Evaluated in module / file scope; state changes may affect later calls. | REASONS |
| 36 | "camera": NO_STREAM, | Statement / continuation | Contributes "camera": NO_STREAM, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | "depth": NO_DEPTH, | Statement / continuation | Contributes "depth": NO_DEPTH, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "detections": NO_PIPELINE, | Statement / continuation | Contributes "detections": NO_PIPELINE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "segmentation": NO_PIPELINE, | Statement / continuation | Contributes "segmentation": NO_PIPELINE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "point_cloud": NO_DEPTH, | Statement / continuation | Contributes "point_cloud": NO_DEPTH, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | "tracked_objects": NO_PIPELINE, | Statement / continuation | Contributes "tracked_objects": NO_PIPELINE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def booster_perception_snapshot(source: Optional[PerceptionSource], capability: CapabilitySupport) -&gt; PerceptionSnapshot: | Function definition | Binds booster_perception_snapshot with arguments source: Optional[PerceptionSource], capability: CapabilitySupport . | Defines the callable during module or class initialization; body runs on invocation. | booster_perception_snapshot |
| 46 | if source is None: | Conditional | Checks source is None. | Only the matching branch executes in booster_perception_snapshot. | Branch body |
| 47 | # The T2 has cameras, but nothing brings their data to the dashboard: NOT_REPORTED, with the reason. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | return placeholder_perception( | Return | Exits with placeholder_perception(BOOSTER_T2_ID, capability, REASONS, CAMERAS, state=SensorState.NOT_REPORTED, detail='No Booster perception source is inte…. | Control and any result return to the caller. | Caller |
| 49 | BOOSTER_T2_ID, capability, REASONS, CAMERAS, state=SensorState.NOT_REPORTED, | Statement / continuation | Contributes BOOSTER_T2_ID, capability, REASONS, CAMERAS, state=SensorState.NOT_REPORTED, to the surrounding expression, declaration or configuration. | Interpreted in booster_perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 50 | detail="No Booster perception source is integrated: nothing on the Perception page is live or simulated", | Statement / continuation | Contributes detail="No Booster perception source is integrated: nothing on the Perception page is live or simulated", to the surrounding expression, declaration or configuration. | Interpreted in booster_perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 51 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | return perception_snapshot(BOOSTER_T2_ID, capability, source, devices=CAMERAS) | Return | Exits with perception_snapshot(BOOSTER_T2_ID, capability, source, devices=CAMERAS). | Control and any result return to the caller. | Caller |

<a id="f-c7cf3583f2e129"></a>

#### 10.301 Booster_T2/dashboard/backend/app/robots/booster_t2/replay.py

- Package and format — · python · dashboard Python service. 31 lines.
- Role Booster T2 recordings for the common replay (Stage 29): the Section 30 telemetry JSONL..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/replay/source.py](part_037.md#f-c9a7b69d8159ff).
- Referenced by [Booster_T2/dashboard/backend/app/api/replay.py](part_035.md#f-2aeead6cb51603), [Booster_T2/dashboard/backend/app/replay/reader.py](part_037.md#f-6068ce11884110), [Booster_T2/dashboard/backend/app/replay/source.py](part_037.md#f-c9a7b69d8159ff), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/services/replay_service.py](part_042.md#f-aca5706c684730), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9).
- Definitions section30_frame L21.

**Original source with line numbers**

```python
    1  """Booster T2 recordings for the common replay (Stage 29): the Section 30 telemetry JSONL.
    2  
    3  The Booster core's ``TelemetryLogger`` writes one JSON object per line to
    4  ``logs/telemetry/telemetry.jsonl`` (rotated files beside it):
    5  ``{"timestamp_ns", "sequence", "source", "payload": {...}}``. The file names no
    6  session or robot (Section 31 ``ReplayArtifact``: both optional), so sessions in
    7  this root belong to the Booster T2 and are named after their file. The C++
    8  replay framework is not used or changed: this only maps a line to a common
    9  frame (``source`` → stream). Reading never touches the robot or its runtime.
   10  """
   11  
   12  from __future__ import annotations
   13  
   14  from typing import Any
   15  
   16  from app.replay.source import FrameError, unsigned
   17  
   18  SECTION30_KEYS = {"timestamp_ns", "sequence", "source", "payload"}
   19  
   20  
   21  def section30_frame(obj: dict[str, Any]) -> tuple[int, int, str, dict[str, Any]]:
   22      missing = SECTION30_KEYS - set(obj)
   23      if missing:
   24          raise FrameError(f"missing Section 30 fields {sorted(missing)}")
   25      source = obj["source"]
   26      if not isinstance(source, str) or not source:
   27          raise FrameError("source must be a non-empty string")
   28      payload = obj["payload"]
   29      if not isinstance(payload, dict):
   30          raise FrameError("payload must be an object")
   31      return unsigned(obj, "sequence"), unsigned(obj, "timestamp_ns", positive=True), source, payload
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Booster T2 recordings for the common replay (Stage 29): the Section 30 telemetry JSONL. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The Booster core's ``TelemetryLogger`` writes one JSON object per line to | Statement / continuation | Contributes The Booster core's ``TelemetryLogger`` writes one JSON object per line to to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``logs/telemetry/telemetry.jsonl`` (rotated files beside it): | Statement / continuation | Contributes ``logs/telemetry/telemetry.jsonl`` (rotated files beside it): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``{"timestamp_ns", "sequence", "source", "payload": {...}}``. The file names no | Statement / continuation | Contributes ``{"timestamp_ns", "sequence", "source", "payload": {...}}``. The file names no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | session or robot (Section 31 ``ReplayArtifact``: both optional), so sessions in | Statement / continuation | Contributes session or robot (Section 31 ``ReplayArtifact``: both optional), so sessions in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | this root belong to the Booster T2 and are named after their file. The C++ | Statement / continuation | Contributes this root belong to the Booster T2 and are named after their file. The C++ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | replay framework is not used or changed: this only maps a line to a common | Statement / continuation | Contributes replay framework is not used or changed: this only maps a line to a common to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | frame (``source`` → stream). Reading never touches the robot or its runtime. | Statement / continuation | Contributes frame (``source`` → stream). Reading never touches the robot or its runtime. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from typing import Any | Python import | from typing import Any | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.replay.source import FrameError, unsigned | Python import | from app.replay.source import FrameError, unsigned | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | SECTION30_KEYS = {"timestamp_ns", "sequence", "source", "payload"} | Assignment / annotation | Updates SECTION30_KEYS from {'timestamp_ns', 'sequence', 'source', 'payload'}. | Evaluated in module / file scope; state changes may affect later calls. | SECTION30_KEYS |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def section30_frame(obj: dict[str, Any]) -&gt; tuple[int, int, str, dict[str, Any]]: | Function definition | Binds section30_frame with arguments obj: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | section30_frame |
| 22 | missing = SECTION30_KEYS - set(obj) | Assignment / annotation | Updates missing from SECTION30_KEYS - set(obj). | Evaluated in section30_frame; state changes may affect later calls. | missing |
| 23 | if missing: | Conditional | Checks missing. | Only the matching branch executes in section30_frame. | Branch body |
| 24 | raise FrameError(f"missing Section 30 fields {sorted(missing)}") | Exception | Raises FrameError(f'missing Section 30 fields {sorted(missing)}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 25 | source = obj["source"] | Assignment / annotation | Updates source from obj['source']. | Evaluated in section30_frame; state changes may affect later calls. | source |
| 26 | if not isinstance(source, str) or not source: | Conditional | Checks not isinstance(source, str) or not source. | Only the matching branch executes in section30_frame. | Branch body |
| 27 | raise FrameError("source must be a non-empty string") | Exception | Raises FrameError('source must be a non-empty string'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 28 | payload = obj["payload"] | Assignment / annotation | Updates payload from obj['payload']. | Evaluated in section30_frame; state changes may affect later calls. | payload |
| 29 | if not isinstance(payload, dict): | Conditional | Checks not isinstance(payload, dict). | Only the matching branch executes in section30_frame. | Branch body |
| 30 | raise FrameError("payload must be an object") | Exception | Raises FrameError('payload must be an object'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 31 | return unsigned(obj, "sequence"), unsigned(obj, "timestamp_ns", positive=True), source, payload | Return | Exits with (unsigned(obj, 'sequence'), unsigned(obj, 'timestamp_ns', positive=True), source, payload). | Control and any result return to the caller. | Caller |

<a id="f-99938a1af5ec02"></a>

#### 10.302 Booster_T2/dashboard/backend/app/robots/booster_t2/robot_translator.py

- Package and format — · python · dashboard Python service. 180 lines.
- Role Translate cached robot-topic dicts into RobotLiveState..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/config/settings.py](part_035.md#f-6684f8f072a5e0), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/robot_msg_convert.py](part_039.md#f-bf56eb6f27e318), [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/topic_cache.py](part_039.md#f-b98826b593a825), [Booster_T2/dashboard/backend/app/robots/booster_t2/translator.py](part_039.md#f-d55417454dfab9).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/status_service.py](part_039.md#f-6af06d793df7de), [Booster_T2/dashboard/backend/tests/test_robot_state.py](part_048.md#f-a81d82669c311d), [Booster_T2/dashboard/backend/tests/test_status_derivation.py](part_049.md#f-0601d0ba98edf7).
- Definitions _event_freshness L32, _load L38, _name L52, _num L58, translate_robot_state L62, _robot_link L159.

**Original source with line numbers**

```python
    1  """Translate cached robot-topic dicts into RobotLiveState.
    2  
    3  Pure function (time passed in). Unknown enum codes are reported as
    4  UNKNOWN(<code>) instead of being guessed; malformed payloads become a
    5  per-topic error rather than an exception.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import json
   11  from typing import Any, Optional
   12  
   13  from app.config.settings import Settings
   14  from app.models.status import (
   15      BatterySummary,
   16      DataSource,
   17      Freshness,
   18      ImuSummary,
   19      JointState,
   20      Link,
   21      LinkState,
   22      MotorSummary,
   23      OdometrySummary,
   24      RobotLiveState,
   25      RobotTopicStatus,
   26  )
   27  from app.robots.booster_t2.ros import robot_msg_convert as conv
   28  from app.robots.booster_t2.ros.topic_cache import CachedMessage, TopicCache
   29  from app.robots.booster_t2.translator import freshness
   30  
   31  
   32  def _event_freshness(cached: Optional[CachedMessage], now_mono: float) -> Freshness:
   33      """Freshness for event topics: age is reported, but never stale."""
   34      f = freshness(cached, 0, now_mono)
   35      return f.model_copy(update={"stale": not f.received})
   36  
   37  
   38  def _load(cached: Optional[CachedMessage]) -> tuple[Optional[dict[str, Any]], Optional[str]]:
   39      if cached is None:
   40          return None, None
   41      try:
   42          data = json.loads(cached.raw)
   43      except json.JSONDecodeError as exc:
   44          return None, f"invalid JSON: {exc.msg}"
   45      if not isinstance(data, dict):
   46          return None, "expected a JSON object"
   47      if "error" in data:
   48          return None, str(data["error"])
   49      return data, None
   50  
   51  
   52  def _name(table: dict[int, str], code: Any) -> tuple[Optional[str], Optional[int]]:
   53      if not isinstance(code, int) or isinstance(code, bool):
   54          return None, None
   55      return table.get(code, f"UNKNOWN({code})"), code
   56  
   57  
   58  def _num(value: Any) -> Optional[float]:
   59      return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None
   60  
   61  
   62  def translate_robot_state(
   63      cache: TopicCache,
   64      settings: Settings,
   65      feed_link: Link,
   66      source: DataSource,
   67      now_mono: float,
   68  ) -> RobotLiveState:
   69      t = settings.robot_topics
   70      entries = {
   71          "low_state": (t.low_state, cache.get(t.low_state), settings.robot_stale_ms),
   72          "robot_states": (t.robot_states, cache.get(t.robot_states), settings.robot_states_stale_ms),
   73          "odometer": (t.odometer, cache.get(t.odometer), settings.robot_stale_ms),
   74          "fall_down": (t.fall_down, cache.get(t.fall_down), 0),
   75          "battery": (t.battery, cache.get(t.battery), settings.battery_stale_ms),
   76      }
   77  
   78      topics: list[RobotTopicStatus] = []
   79      data: dict[str, Optional[dict[str, Any]]] = {}
   80      for key, (topic, cached, stale_ms) in entries.items():
   81          payload, error = _load(cached)
   82          fresh = _event_freshness(cached, now_mono) if stale_ms == 0 else freshness(cached, stale_ms, now_mono)
   83          data[key] = payload
   84          topics.append(
   85              RobotTopicStatus(
   86                  key=key,
   87                  topic=topic,
   88                  # A stale topic has no current rate; never show the last one as live.
   89                  rate_hz=_num(payload.get("rx_rate_hz")) if payload and not fresh.stale else None,
   90                  error=error,
   91                  freshness=fresh,
   92              )
   93          )
   94      by_key = {tp.key: tp for tp in topics}
   95  
   96      state = RobotLiveState(link=_robot_link(feed_link, source, by_key), topics=topics)
   97  
   98      if (rs := data["robot_states"]) is not None:
   99          state.mode, state.mode_code = _name(conv.ROBOT_MODES, rs.get("current_mode"))
  100          state.body_control, state.body_control_code = _name(conv.BODY_CONTROLS, rs.get("current_body_control"))
  101          actions = rs.get("current_actions") or []
  102          state.actions = [_name(conv.ACTIONS, a)[0] or "UNKNOWN" for a in actions if isinstance(a, int)]
  103  
  104      if (fd := data["fall_down"]) is not None:
  105          state.fall_state, _ = _name(conv.FALL_STATES, fd.get("fall_down_state"))
  106          rec = fd.get("is_recovery_available")
  107          state.recovery_available = rec if isinstance(rec, bool) else None
  108  
  109      if (ls := data["low_state"]) is not None:
  110          imu = ls.get("imu") or {}
  111          rpy = imu.get("rpy") or [None, None, None]
  112          state.imu = ImuSummary(
  113              roll=_num(rpy[0]) if len(rpy) > 0 else None,
  114              pitch=_num(rpy[1]) if len(rpy) > 1 else None,
  115              yaw=_num(rpy[2]) if len(rpy) > 2 else None,
  116              gyro=[_num(v) for v in imu.get("gyro") or []],
  117              acc=[_num(v) for v in imu.get("acc") or []],
  118          )
  119          m = ls.get("motors") or {}
  120          state.motors = MotorSummary(
  121              count=int(m.get("count") or 0),
  122              max_temp_c=_num(m.get("max_temp_c")),
  123              mean_temp_c=_num(m.get("mean_temp_c")),
  124              hottest_index=m.get("hottest_index") if isinstance(m.get("hottest_index"), int) else None,
  125              lost_total=m.get("lost_total") if isinstance(m.get("lost_total"), int) else None,
  126          )
  127          joints = [j for j in ls.get("joints") or [] if isinstance(j, dict)]
  128          names = conv.T2_JOINT_NAMES if len(joints) == len(conv.T2_JOINT_NAMES) else None
  129          state.joint_layout = "T2 (SDK JointIndexWith7DofArm)" if names else None
  130          state.joints = [
  131              JointState(
  132                  index=i,
  133                  name=names[i] if names else None,
  134                  q=_num(j.get("q")),
  135                  dq=_num(j.get("dq")),
  136                  tau=_num(j.get("tau")),
  137                  temp_c=_num(j.get("temp")),
  138                  lost=j.get("lost") if isinstance(j.get("lost"), int) else None,
  139              )
  140              for i, j in enumerate(joints)
  141          ]
  142  
  143      if (od := data["odometer"]) is not None:
  144          state.odometry = OdometrySummary(x=_num(od.get("x")), y=_num(od.get("y")), theta=_num(od.get("theta")))
  145  
  146      if (bt := data["battery"]) is not None:
  147          charging = bt.get("charging")
  148          state.battery = BatterySummary(
  149              percent=_num(bt.get("percent")),
  150              voltage_v=_num(bt.get("voltage")),
  151              current_a=_num(bt.get("current")),
  152              temperature_c=_num(bt.get("temperature")),
  153              charging=charging if isinstance(charging, bool) else None,
  154          )
  155  
  156      return state
  157  
  158  
  159  def _robot_link(feed_link: Link, source: DataSource, topics: dict[str, RobotTopicStatus]) -> Link:
  160      if source == DataSource.MOCK or feed_link.state in (LinkState.MOCK, LinkState.ERROR):
  161          return feed_link
  162      low = topics["low_state"]
  163      states = topics["robot_states"]
  164      live = [tp for tp in (low, states) if tp.freshness.received and not tp.freshness.stale]
  165      if live:
  166          first = live[0]
  167          detail = f"Receiving {first.topic}" + (f" at {first.rate_hz:.0f} Hz" if first.rate_hz else "")
  168          if len(live) == 1:
  169              missing = states if first is low else low
  170              return Link(state=LinkState.DEGRADED, detail=f"{detail}; no fresh {missing.topic}")
  171          return Link(state=LinkState.CONNECTED, detail=detail)
  172      if low.freshness.received:
  173          return Link(
  174              state=LinkState.DISCONNECTED,
  175              detail=f"Robot data stopped {(low.freshness.age_ms or 0) / 1000:.1f} s ago",
  176          )
  177      return Link(
  178          state=LinkState.DISCONNECTED,
  179          detail=f"No data on {low.topic}: robot not reachable on this network?",
  180      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Translate cached robot-topic dicts into RobotLiveState. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Pure function (time passed in). Unknown enum codes are reported as | Statement / continuation | Contributes Pure function (time passed in). Unknown enum codes are reported as to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | UNKNOWN(&lt;code&gt;) instead of being guessed; malformed payloads become a | Statement / continuation | Contributes UNKNOWN(&lt;code&gt;) instead of being guessed; malformed payloads become a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | per-topic error rather than an exception. | Statement / continuation | Contributes per-topic error rather than an exception. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.config.settings import Settings | Python import | from app.config.settings import Settings | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from app.models.status import ( | Python import | from app.models.status import BatterySummary, DataSource, Freshness, ImuSummary, JointState, Link, LinkState, MotorSummary, OdometrySummary, RobotLiveState, RobotTopicStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | BatterySummary, | Statement / continuation | Contributes BatterySummary, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | DataSource, | Statement / continuation | Contributes DataSource, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | Freshness, | Statement / continuation | Contributes Freshness, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ImuSummary, | Statement / continuation | Contributes ImuSummary, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | JointState, | Statement / continuation | Contributes JointState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | Link, | Statement / continuation | Contributes Link, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | LinkState, | Statement / continuation | Contributes LinkState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | MotorSummary, | Statement / continuation | Contributes MotorSummary, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | OdometrySummary, | Statement / continuation | Contributes OdometrySummary, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | RobotLiveState, | Statement / continuation | Contributes RobotLiveState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | RobotTopicStatus, | Statement / continuation | Contributes RobotTopicStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | from app.robots.booster_t2.ros import robot_msg_convert as conv | Python import | from app.robots.booster_t2.ros import robot_msg_convert as conv | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.robots.booster_t2.ros.topic_cache import CachedMessage, TopicCache | Python import | from app.robots.booster_t2.ros.topic_cache import CachedMessage, TopicCache | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.robots.booster_t2.translator import freshness | Python import | from app.robots.booster_t2.translator import freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def _event_freshness(cached: Optional[CachedMessage], now_mono: float) -&gt; Freshness: | Function definition | Binds _event_freshness with arguments cached: Optional[CachedMessage], now_mono: float . | Defines the callable during module or class initialization; body runs on invocation. | _event_freshness |
| 33 | """Freshness for event topics: age is reported, but never stale.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 34 | f = freshness(cached, 0, now_mono) | Assignment / annotation | Updates f from freshness(cached, 0, now_mono). | Evaluated in _event_freshness; state changes may affect later calls. | f |
| 35 | return f.model_copy(update={"stale": not f.received}) | Return | Exits with f.model_copy(update={'stale': not f.received}). | Control and any result return to the caller. | Caller |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def _load(cached: Optional[CachedMessage]) -&gt; tuple[Optional[dict[str, Any]], Optional[str]]: | Function definition | Binds _load with arguments cached: Optional[CachedMessage] . | Defines the callable during module or class initialization; body runs on invocation. | _load |
| 39 | if cached is None: | Conditional | Checks cached is None. | Only the matching branch executes in _load. | Branch body |
| 40 | return None, None | Return | Exits with (None, None). | Control and any result return to the caller. | Caller |
| 41 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in _load; effects depend on adjacent lines. | Enclosing construct |
| 42 | data = json.loads(cached.raw) | Assignment / annotation | Updates data from json.loads(cached.raw). | Evaluated in _load; state changes may affect later calls. | data |
| 43 | except json.JSONDecodeError as exc: | Statement / continuation | Contributes except json.JSONDecodeError as exc: to the surrounding expression, declaration or configuration. | Interpreted in _load; effects depend on adjacent lines. | Enclosing construct |
| 44 | return None, f"invalid JSON: {exc.msg}" | Return | Exits with (None, f'invalid JSON: {exc.msg}'). | Control and any result return to the caller. | Caller |
| 45 | if not isinstance(data, dict): | Conditional | Checks not isinstance(data, dict). | Only the matching branch executes in _load. | Branch body |
| 46 | return None, "expected a JSON object" | Return | Exits with (None, 'expected a JSON object'). | Control and any result return to the caller. | Caller |
| 47 | if "error" in data: | Conditional | Checks 'error' in data. | Only the matching branch executes in _load. | Branch body |
| 48 | return None, str(data["error"]) | Return | Exits with (None, str(data['error'])). | Control and any result return to the caller. | Caller |
| 49 | return data, None | Return | Exits with (data, None). | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def _name(table: dict[int, str], code: Any) -&gt; tuple[Optional[str], Optional[int]]: | Function definition | Binds _name with arguments table: dict[int, str], code: Any . | Defines the callable during module or class initialization; body runs on invocation. | _name |
| 53 | if not isinstance(code, int) or isinstance(code, bool): | Conditional | Checks not isinstance(code, int) or isinstance(code, bool). | Only the matching branch executes in _name. | Branch body |
| 54 | return None, None | Return | Exits with (None, None). | Control and any result return to the caller. | Caller |
| 55 | return table.get(code, f"UNKNOWN({code})"), code | Return | Exits with (table.get(code, f'UNKNOWN({code})'), code). | Control and any result return to the caller. | Caller |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def _num(value: Any) -&gt; Optional[float]: | Function definition | Binds _num with arguments value: Any . | Defines the callable during module or class initialization; body runs on invocation. | _num |
| 59 | return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None | Return | Exits with float(value) if isinstance(value, (int, float)) and (not isinstance(value, bool)) else None. | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def translate_robot_state( | Function definition | Binds translate_robot_state with arguments cache: TopicCache, settings: Settings, feed_link: Link, source: DataSource, now_mono: float . | Defines the callable during module or class initialization; body runs on invocation. | translate_robot_state |
| 63 | cache: TopicCache, | Statement / continuation | Contributes cache: TopicCache, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 64 | settings: Settings, | Statement / continuation | Contributes settings: Settings, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 65 | feed_link: Link, | Statement / continuation | Contributes feed_link: Link, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 66 | source: DataSource, | Statement / continuation | Contributes source: DataSource, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 67 | now_mono: float, | Statement / continuation | Contributes now_mono: float, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 68 | ) -&gt; RobotLiveState: | Statement / continuation | Contributes ) -&gt; RobotLiveState: to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 69 | t = settings.robot_topics | Assignment / annotation | Updates t from settings.robot_topics. | Evaluated in translate_robot_state; state changes may affect later calls. | t |
| 70 | entries = { | Assignment / annotation | Updates entries from {'low_state': (t.low_state, cache.get(t.low_state), settings.robot_stale_ms), 'robot_states': (t.robot_states, cache.get(t.robot_states), settings.robot_states…. | Evaluated in translate_robot_state; state changes may affect later calls. | entries |
| 71 | "low_state": (t.low_state, cache.get(t.low_state), settings.robot_stale_ms), | Function or method call | Applies cache.get to t.low_state. | Runs when translate_robot_state reaches the expression. | cache.get |
| 72 | "robot_states": (t.robot_states, cache.get(t.robot_states), settings.robot_states_stale_ms), | Function or method call | Applies cache.get to t.robot_states. | Runs when translate_robot_state reaches the expression. | cache.get |
| 73 | "odometer": (t.odometer, cache.get(t.odometer), settings.robot_stale_ms), | Function or method call | Applies cache.get to t.odometer. | Runs when translate_robot_state reaches the expression. | cache.get |
| 74 | "fall_down": (t.fall_down, cache.get(t.fall_down), 0), | Function or method call | Applies cache.get to t.fall_down. | Runs when translate_robot_state reaches the expression. | cache.get |
| 75 | "battery": (t.battery, cache.get(t.battery), settings.battery_stale_ms), | Function or method call | Applies cache.get to t.battery. | Runs when translate_robot_state reaches the expression. | cache.get |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | topics: list[RobotTopicStatus] = [] | Assignment / annotation | Updates topics from []. | Evaluated in translate_robot_state; state changes may affect later calls. | topics |
| 79 | data: dict[str, Optional[dict[str, Any]]] = {} | Assignment / annotation | Updates data from {}. | Evaluated in translate_robot_state; state changes may affect later calls. | data |
| 80 | for key, (topic, cached, stale_ms) in entries.items(): | Iteration | Binds (key, (topic, cached, stale_ms)) for members of entries.items(). | Repeats the enclosed operations in translate_robot_state. | Loop body |
| 81 | payload, error = _load(cached) | Assignment / annotation | Updates (payload, error) from _load(cached). | Evaluated in translate_robot_state; state changes may affect later calls. | (payload, error) |
| 82 | fresh = _event_freshness(cached, now_mono) if stale_ms == 0 else freshness(cached, stale_ms, now_mono) | Assignment / annotation | Updates fresh from _event_freshness(cached, now_mono) if stale_ms == 0 else freshness(cached, stale_ms, now_mono). | Evaluated in translate_robot_state; state changes may affect later calls. | fresh |
| 83 | data[key] = payload | Assignment / annotation | Updates data[key] from payload. | Evaluated in translate_robot_state; state changes may affect later calls. | data[key] |
| 84 | topics.append( | Function or method call | Applies topics.append to RobotTopicStatus(key=key, topic=topic, rate_hz=_num(payload.get('rx_rate_hz')) if payload and (not fresh.stale) else None, error=error, freshnes…. | Runs when translate_robot_state reaches the expression. | topics.append |
| 85 | RobotTopicStatus( | Function or method call | Applies RobotTopicStatus to the configured arguments. | Runs when translate_robot_state reaches the expression. | RobotTopicStatus |
| 86 | key=key, | Statement / continuation | Contributes key=key, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 87 | topic=topic, | Statement / continuation | Contributes topic=topic, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 88 | # A stale topic has no current rate; never show the last one as live. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | rate_hz=_num(payload.get("rx_rate_hz")) if payload and not fresh.stale else None, | Function or method call | Applies _num to payload.get('rx_rate_hz'). | Runs when translate_robot_state reaches the expression. | _num |
| 90 | error=error, | Statement / continuation | Contributes error=error, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 91 | freshness=fresh, | Statement / continuation | Contributes freshness=fresh, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 92 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | by_key = {tp.key: tp for tp in topics} | Assignment / annotation | Updates by_key from {tp.key: tp for tp in topics}. | Evaluated in translate_robot_state; state changes may affect later calls. | by_key |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | state = RobotLiveState(link=_robot_link(feed_link, source, by_key), topics=topics) | Assignment / annotation | Updates state from RobotLiveState(link=_robot_link(feed_link, source, by_key), topics=topics). | Evaluated in translate_robot_state; state changes may affect later calls. | state |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | if (rs := data["robot_states"]) is not None: | Conditional | Checks (rs := data['robot_states']) is not None. | Only the matching branch executes in translate_robot_state. | Branch body |
| 99 | state.mode, state.mode_code = _name(conv.ROBOT_MODES, rs.get("current_mode")) | Assignment / annotation | Updates (state.mode, state.mode_code) from _name(conv.ROBOT_MODES, rs.get('current_mode')). | Evaluated in translate_robot_state; state changes may affect later calls. | (state.mode, state.mode_code) |
| 100 | state.body_control, state.body_control_code = _name(conv.BODY_CONTROLS, rs.get("current_body_control")) | Assignment / annotation | Updates (state.body_control, state.body_control_code) from _name(conv.BODY_CONTROLS, rs.get('current_body_control')). | Evaluated in translate_robot_state; state changes may affect later calls. | (state.body_control, state.body_control_code) |
| 101 | actions = rs.get("current_actions") or [] | Assignment / annotation | Updates actions from rs.get('current_actions') or []. | Evaluated in translate_robot_state; state changes may affect later calls. | actions |
| 102 | state.actions = [_name(conv.ACTIONS, a)[0] or "UNKNOWN" for a in actions if isinstance(a, int)] | Assignment / annotation | Updates state.actions from [_name(conv.ACTIONS, a)[0] or 'UNKNOWN' for a in actions if isinstance(a, int)]. | Evaluated in translate_robot_state; state changes may affect later calls. | state.actions |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | if (fd := data["fall_down"]) is not None: | Conditional | Checks (fd := data['fall_down']) is not None. | Only the matching branch executes in translate_robot_state. | Branch body |
| 105 | state.fall_state, _ = _name(conv.FALL_STATES, fd.get("fall_down_state")) | Assignment / annotation | Updates (state.fall_state, _) from _name(conv.FALL_STATES, fd.get('fall_down_state')). | Evaluated in translate_robot_state; state changes may affect later calls. | (state.fall_state, _) |
| 106 | rec = fd.get("is_recovery_available") | Assignment / annotation | Updates rec from fd.get('is_recovery_available'). | Evaluated in translate_robot_state; state changes may affect later calls. | rec |
| 107 | state.recovery_available = rec if isinstance(rec, bool) else None | Assignment / annotation | Updates state.recovery_available from rec if isinstance(rec, bool) else None. | Evaluated in translate_robot_state; state changes may affect later calls. | state.recovery_available |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | if (ls := data["low_state"]) is not None: | Conditional | Checks (ls := data['low_state']) is not None. | Only the matching branch executes in translate_robot_state. | Branch body |
| 110 | imu = ls.get("imu") or {} | Assignment / annotation | Updates imu from ls.get('imu') or {}. | Evaluated in translate_robot_state; state changes may affect later calls. | imu |
| 111 | rpy = imu.get("rpy") or [None, None, None] | Assignment / annotation | Updates rpy from imu.get('rpy') or [None, None, None]. | Evaluated in translate_robot_state; state changes may affect later calls. | rpy |
| 112 | state.imu = ImuSummary( | Assignment / annotation | Updates state.imu from ImuSummary(roll=_num(rpy[0]) if len(rpy) &gt; 0 else None, pitch=_num(rpy[1]) if len(rpy) &gt; 1 else None, yaw=_num(rpy[2]) if len(rpy) &gt; 2 else None, gyro=[_num(v)…. | Evaluated in translate_robot_state; state changes may affect later calls. | state.imu |
| 113 | roll=_num(rpy[0]) if len(rpy) &gt; 0 else None, | Function or method call | Applies _num to rpy[0]. | Runs when translate_robot_state reaches the expression. | _num |
| 114 | pitch=_num(rpy[1]) if len(rpy) &gt; 1 else None, | Function or method call | Applies _num to rpy[1]. | Runs when translate_robot_state reaches the expression. | _num |
| 115 | yaw=_num(rpy[2]) if len(rpy) &gt; 2 else None, | Function or method call | Applies _num to rpy[2]. | Runs when translate_robot_state reaches the expression. | _num |
| 116 | gyro=[_num(v) for v in imu.get("gyro") or []], | Function or method call | Applies _num to v. | Runs when translate_robot_state reaches the expression. | _num |
| 117 | acc=[_num(v) for v in imu.get("acc") or []], | Function or method call | Applies _num to v. | Runs when translate_robot_state reaches the expression. | _num |
| 118 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | m = ls.get("motors") or {} | Assignment / annotation | Updates m from ls.get('motors') or {}. | Evaluated in translate_robot_state; state changes may affect later calls. | m |
| 120 | state.motors = MotorSummary( | Assignment / annotation | Updates state.motors from MotorSummary(count=int(m.get('count') or 0), max_temp_c=_num(m.get('max_temp_c')), mean_temp_c=_num(m.get('mean_temp_c')), hottest_index=m.get('hottest_index')…. | Evaluated in translate_robot_state; state changes may affect later calls. | state.motors |
| 121 | count=int(m.get("count") or 0), | Function or method call | Applies int to m.get('count') or 0. | Runs when translate_robot_state reaches the expression. | int |
| 122 | max_temp_c=_num(m.get("max_temp_c")), | Function or method call | Applies _num to m.get('max_temp_c'). | Runs when translate_robot_state reaches the expression. | _num |
| 123 | mean_temp_c=_num(m.get("mean_temp_c")), | Function or method call | Applies _num to m.get('mean_temp_c'). | Runs when translate_robot_state reaches the expression. | _num |
| 124 | hottest_index=m.get("hottest_index") if isinstance(m.get("hottest_index"), int) else None, | Function or method call | Applies isinstance to m.get('hottest_index'), int. | Runs when translate_robot_state reaches the expression. | isinstance |
| 125 | lost_total=m.get("lost_total") if isinstance(m.get("lost_total"), int) else None, | Function or method call | Applies isinstance to m.get('lost_total'), int. | Runs when translate_robot_state reaches the expression. | isinstance |
| 126 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | joints = [j for j in ls.get("joints") or [] if isinstance(j, dict)] | Assignment / annotation | Updates joints from [j for j in ls.get('joints') or [] if isinstance(j, dict)]. | Evaluated in translate_robot_state; state changes may affect later calls. | joints |
| 128 | names = conv.T2_JOINT_NAMES if len(joints) == len(conv.T2_JOINT_NAMES) else None | Assignment / annotation | Updates names from conv.T2_JOINT_NAMES if len(joints) == len(conv.T2_JOINT_NAMES) else None. | Evaluated in translate_robot_state; state changes may affect later calls. | names |
| 129 | state.joint_layout = "T2 (SDK JointIndexWith7DofArm)" if names else None | Assignment / annotation | Updates state.joint_layout from 'T2 (SDK JointIndexWith7DofArm)' if names else None. | Evaluated in translate_robot_state; state changes may affect later calls. | state.joint_layout |
| 130 | state.joints = [ | Assignment / annotation | Updates state.joints from [JointState(index=i, name=names[i] if names else None, q=_num(j.get('q')), dq=_num(j.get('dq')), tau=_num(j.get('tau')), temp_c=_num(j.get('temp')), lost=j.get…. | Evaluated in translate_robot_state; state changes may affect later calls. | state.joints |
| 131 | JointState( | Function or method call | Applies JointState to the configured arguments. | Runs when translate_robot_state reaches the expression. | JointState |
| 132 | index=i, | Statement / continuation | Contributes index=i, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 133 | name=names[i] if names else None, | Statement / continuation | Contributes name=names[i] if names else None, to the surrounding expression, declaration or configuration. | Interpreted in translate_robot_state; effects depend on adjacent lines. | Enclosing construct |
| 134 | q=_num(j.get("q")), | Function or method call | Applies _num to j.get('q'). | Runs when translate_robot_state reaches the expression. | _num |
| 135 | dq=_num(j.get("dq")), | Function or method call | Applies _num to j.get('dq'). | Runs when translate_robot_state reaches the expression. | _num |
| 136 | tau=_num(j.get("tau")), | Function or method call | Applies _num to j.get('tau'). | Runs when translate_robot_state reaches the expression. | _num |
| 137 | temp_c=_num(j.get("temp")), | Function or method call | Applies _num to j.get('temp'). | Runs when translate_robot_state reaches the expression. | _num |
| 138 | lost=j.get("lost") if isinstance(j.get("lost"), int) else None, | Function or method call | Applies isinstance to j.get('lost'), int. | Runs when translate_robot_state reaches the expression. | isinstance |
| 139 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | for i, j in enumerate(joints) | Function or method call | Applies enumerate to joints. | Runs when translate_robot_state reaches the expression. | enumerate |
| 141 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | if (od := data["odometer"]) is not None: | Conditional | Checks (od := data['odometer']) is not None. | Only the matching branch executes in translate_robot_state. | Branch body |
| 144 | state.odometry = OdometrySummary(x=_num(od.get("x")), y=_num(od.get("y")), theta=_num(od.get("theta"))) | Assignment / annotation | Updates state.odometry from OdometrySummary(x=_num(od.get('x')), y=_num(od.get('y')), theta=_num(od.get('theta'))). | Evaluated in translate_robot_state; state changes may affect later calls. | state.odometry |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | if (bt := data["battery"]) is not None: | Conditional | Checks (bt := data['battery']) is not None. | Only the matching branch executes in translate_robot_state. | Branch body |
| 147 | charging = bt.get("charging") | Assignment / annotation | Updates charging from bt.get('charging'). | Evaluated in translate_robot_state; state changes may affect later calls. | charging |
| 148 | state.battery = BatterySummary( | Assignment / annotation | Updates state.battery from BatterySummary(percent=_num(bt.get('percent')), voltage_v=_num(bt.get('voltage')), current_a=_num(bt.get('current')), temperature_c=_num(bt.get('temperature'))…. | Evaluated in translate_robot_state; state changes may affect later calls. | state.battery |
| 149 | percent=_num(bt.get("percent")), | Function or method call | Applies _num to bt.get('percent'). | Runs when translate_robot_state reaches the expression. | _num |
| 150 | voltage_v=_num(bt.get("voltage")), | Function or method call | Applies _num to bt.get('voltage'). | Runs when translate_robot_state reaches the expression. | _num |
| 151 | current_a=_num(bt.get("current")), | Function or method call | Applies _num to bt.get('current'). | Runs when translate_robot_state reaches the expression. | _num |
| 152 | temperature_c=_num(bt.get("temperature")), | Function or method call | Applies _num to bt.get('temperature'). | Runs when translate_robot_state reaches the expression. | _num |
| 153 | charging=charging if isinstance(charging, bool) else None, | Function or method call | Applies isinstance to charging, bool. | Runs when translate_robot_state reaches the expression. | isinstance |
| 154 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | return state | Return | Exits with state. | Control and any result return to the caller. | Caller |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | def _robot_link(feed_link: Link, source: DataSource, topics: dict[str, RobotTopicStatus]) -&gt; Link: | Function definition | Binds _robot_link with arguments feed_link: Link, source: DataSource, topics: dict[str, RobotTopicStatus] . | Defines the callable during module or class initialization; body runs on invocation. | _robot_link |
| 160 | if source == DataSource.MOCK or feed_link.state in (LinkState.MOCK, LinkState.ERROR): | Conditional | Checks source == DataSource.MOCK or feed_link.state in (LinkState.MOCK, LinkState.ERROR). | Only the matching branch executes in _robot_link. | Branch body |
| 161 | return feed_link | Return | Exits with feed_link. | Control and any result return to the caller. | Caller |
| 162 | low = topics["low_state"] | Assignment / annotation | Updates low from topics['low_state']. | Evaluated in _robot_link; state changes may affect later calls. | low |
| 163 | states = topics["robot_states"] | Assignment / annotation | Updates states from topics['robot_states']. | Evaluated in _robot_link; state changes may affect later calls. | states |
| 164 | live = [tp for tp in (low, states) if tp.freshness.received and not tp.freshness.stale] | Assignment / annotation | Updates live from [tp for tp in (low, states) if tp.freshness.received and (not tp.freshness.stale)]. | Evaluated in _robot_link; state changes may affect later calls. | live |
| 165 | if live: | Conditional | Checks live. | Only the matching branch executes in _robot_link. | Branch body |
| 166 | first = live[0] | Assignment / annotation | Updates first from live[0]. | Evaluated in _robot_link; state changes may affect later calls. | first |
| 167 | detail = f"Receiving {first.topic}" + (f" at {first.rate_hz:.0f} Hz" if first.rate_hz else "") | Assignment / annotation | Updates detail from f'Receiving {first.topic}' + (f' at {first.rate_hz:.0f} Hz' if first.rate_hz else ''). | Evaluated in _robot_link; state changes may affect later calls. | detail |
| 168 | if len(live) == 1: | Conditional | Checks len(live) == 1. | Only the matching branch executes in _robot_link. | Branch body |
| 169 | missing = states if first is low else low | Assignment / annotation | Updates missing from states if first is low else low. | Evaluated in _robot_link; state changes may affect later calls. | missing |
| 170 | return Link(state=LinkState.DEGRADED, detail=f"{detail}; no fresh {missing.topic}") | Return | Exits with Link(state=LinkState.DEGRADED, detail=f'{detail}; no fresh {missing.topic}'). | Control and any result return to the caller. | Caller |
| 171 | return Link(state=LinkState.CONNECTED, detail=detail) | Return | Exits with Link(state=LinkState.CONNECTED, detail=detail). | Control and any result return to the caller. | Caller |
| 172 | if low.freshness.received: | Conditional | Checks low.freshness.received. | Only the matching branch executes in _robot_link. | Branch body |
| 173 | return Link( | Return | Exits with Link(state=LinkState.DISCONNECTED, detail=f'Robot data stopped {(low.freshness.age_ms or 0) / 1000:.1f} s ago'). | Control and any result return to the caller. | Caller |
| 174 | state=LinkState.DISCONNECTED, | Statement / continuation | Contributes state=LinkState.DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in _robot_link; effects depend on adjacent lines. | Enclosing construct |
| 175 | detail=f"Robot data stopped {(low.freshness.age_ms or 0) / 1000:.1f} s ago", | Statement / continuation | Contributes detail=f"Robot data stopped {(low.freshness.age_ms or 0) / 1000:.1f} s ago", to the surrounding expression, declaration or configuration. | Interpreted in _robot_link; effects depend on adjacent lines. | Enclosing construct |
| 176 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | return Link( | Return | Exits with Link(state=LinkState.DISCONNECTED, detail=f'No data on {low.topic}: robot not reachable on this network?'). | Control and any result return to the caller. | Caller |
| 178 | state=LinkState.DISCONNECTED, | Statement / continuation | Contributes state=LinkState.DISCONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in _robot_link; effects depend on adjacent lines. | Enclosing construct |
| 179 | detail=f"No data on {low.topic}: robot not reachable on this network?", | Statement / continuation | Contributes detail=f"No data on {low.topic}: robot not reachable on this network?", to the surrounding expression, declaration or configuration. | Interpreted in _robot_link; effects depend on adjacent lines. | Enclosing construct |
| 180 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-ccb7a933a6f5f7"></a>

#### 10.303 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/__init__.py

- Package and format — · python · dashboard Python service. 1 lines.
- Role init — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-7888c5e1dfb4e6"></a>

#### 10.304 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/audio_bridge.py

- Package and format — · python · dashboard Python service. 138 lines.
- Role ROS 2 transport for the robot's audio service (Microphone panel)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/audio.py](part_036.md#f-5b049c67ca26c3), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](part_037.md#f-2c0b4738934fe0).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b).
- Definitions AudioBridge L37, __init__ L38, _service_ready L70, _call L75, _on_response L93, _subscribe L102, _on_frame L110, _run L126, shutdown L134.

**Original source with line numbers**

```python
    1  """ROS 2 transport for the robot's audio service (Microphone panel).
    2  
    3  Hosts the client side of the Booster RPC channels used for capture
    4  (``/booster/audio/<method>Req`` / ``...Resp`` with ``booster_msgs`` RpcReqMsg /
    5  RpcRespMsg) and the subscription to the frame topic the service names. A
    6  worker thread runs ``AudioSessionController.step`` (calls block until the
    7  reply arrives on the executor thread). Requires ``booster_msgs`` from
    8  ros2_ws (ros2_ws/src/booster_sdk_msgs).
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  import json
   14  import logging
   15  import sys
   16  import threading
   17  import uuid
   18  from typing import Any
   19  
   20  from app.robots.booster_t2.audio import (
   21      CHANNEL_PREFIX,
   22      METHODS,
   23      RC_TIMEOUT,
   24      AudioCallError,
   25      AudioSessionController,
   26      AudioStore,
   27      parse_reply,
   28      request_header,
   29      ros_topic,
   30  )
   31  
   32  logger = logging.getLogger(__name__)
   33  
   34  STEP_S = 0.2
   35  
   36  
   37  class AudioBridge:
   38      def __init__(self, node: Any, store: AudioStore) -> None:
   39          # Imported lazily: requires a sourced ROS 2 environment with ros2_ws built.
   40          from booster_msgs.audio import AudioCaptureFrameTopic
   41          from booster_msgs.msg import RpcReqMsg, RpcRespMsg
   42          from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy
   43  
   44          self._node = node
   45          self._req_type = RpcReqMsg
   46          self._frame_type = AudioCaptureFrameTopic
   47          # Requests: reliable, volatile (the SDK uses transient-local, which would replay
   48          # old requests to a service that restarts; volatile matches its reader too).
   49          rpc_qos = QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=10, reliability=ReliabilityPolicy.RELIABLE,
   50                               durability=DurabilityPolicy.VOLATILE)
   51          self._frame_qos_args = dict(history=HistoryPolicy.KEEP_LAST, depth=64, reliability=ReliabilityPolicy.BEST_EFFORT,
   52                                      durability=DurabilityPolicy.VOLATILE)
   53          self._qos_type = QoSProfile
   54          self._lock = threading.Lock()
   55          self._pending: dict[str, list[Any]] = {}  # uuid -> [event, reply]
   56          self._publishers: dict[str, Any] = {}
   57          self._responses: dict[str, Any] = {}
   58          for method in METHODS:
   59              name, _ = ros_topic(CHANNEL_PREFIX + method)
   60              self._publishers[method] = node.create_publisher(RpcReqMsg, name + "Req", rpc_qos)
   61              self._responses[method] = node.create_subscription(RpcRespMsg, name + "Resp", self._on_response, rpc_qos)
   62          self._frame_subscriptions: dict[str, Any] = {}
   63          self.controller = AudioSessionController(store, self._call, self._service_ready, self._subscribe)
   64          self._stop = threading.Event()
   65          self._thread = threading.Thread(target=self._run, name="audio-session", daemon=True)
   66          self._thread.start()
   67  
   68      # ---- RPC --------------------------------------------------------------------------------
   69  
   70      def _service_ready(self) -> bool:
   71          """Every channel's request reader and response writer is matched (otherwise a request is lost)."""
   72          return all(self._publishers[m].get_subscription_count() > 0 and self._responses[m].get_publisher_count() > 0
   73                     for m in METHODS)
   74  
   75      def _call(self, method: str, body: dict, timeout: float) -> dict:
   76          key = str(uuid.uuid4())
   77          entry: list[Any] = [threading.Event(), None]
   78          with self._lock:
   79              self._pending[key] = entry
   80          msg = self._req_type()
   81          msg.uuid = key
   82          msg.header = request_header()
   83          msg.body = json.dumps(body)
   84          try:
   85              self._publishers[method].publish(msg)
   86              if not entry[0].wait(timeout):
   87                  raise AudioCallError(method, RC_TIMEOUT, f"no reply within {timeout:.1f} s")
   88          finally:
   89              with self._lock:
   90                  self._pending.pop(key, None)
   91          return parse_reply(method, entry[1].header, entry[1].body)
   92  
   93      def _on_response(self, msg: Any) -> None:
   94          with self._lock:
   95              entry = self._pending.get(msg.uuid)
   96          if entry is not None:  # replies to other clients share the topic
   97              entry[1] = msg
   98              entry[0].set()
   99  
  100      # ---- frames -------------------------------------------------------------------------------
  101  
  102      def _subscribe(self, dds_topic: str) -> None:
  103          if dds_topic in self._frame_subscriptions:
  104              return
  105          name, verbatim = ros_topic(dds_topic)
  106          qos = self._qos_type(**self._frame_qos_args, avoid_ros_namespace_conventions=verbatim)
  107          self._frame_subscriptions[dds_topic] = self._node.create_subscription(self._frame_type, name, self._on_frame, qos)
  108          logger.info("audio: subscribed to %s (%s)", name, dds_topic)
  109  
  110      def _on_frame(self, msg: Any) -> None:
  111          try:
  112              pcm = msg.raw_pcm
  113              data = pcm.tobytes() if hasattr(pcm, "tobytes") else b"".join(int(s).to_bytes(2, "little", signed=True) for s in pcm)
  114              if sys.byteorder == "big" and hasattr(pcm, "tobytes"):
  115                  swapped = type(pcm)(pcm.typecode, pcm)
  116                  swapped.byteswap()
  117                  data = swapped.tobytes()
  118              h = msg.header
  119              self.controller.on_frame(int(h.session_type), int(h.session_id), h.client_id, bool(msg.raw_valid),
  120                                       int(msg.raw_sample_rate_hz), max(1, int(msg.raw_channels)), pcm, data)
  121          except Exception:  # noqa: BLE001 - a malformed frame must not stop the executor
  122              logger.exception("audio: cannot read a capture frame")
  123  
  124      # ---- lifecycle ----------------------------------------------------------------------------
  125  
  126      def _run(self) -> None:
  127          while not self._stop.is_set():
  128              try:
  129                  self.controller.step()
  130              except Exception:  # noqa: BLE001 - keep the worker alive
  131                  logger.exception("audio: session step failed")
  132              self._stop.wait(STEP_S)
  133  
  134      def shutdown(self) -> None:
  135          """Close the session while the executor still delivers replies."""
  136          self._stop.set()
  137          self._thread.join(timeout=2.0)
  138          self.controller.close("Dashboard stopped")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """ROS 2 transport for the robot's audio service (Microphone panel). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Hosts the client side of the Booster RPC channels used for capture | Statement / continuation | Contributes Hosts the client side of the Booster RPC channels used for capture to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | (``/booster/audio/&lt;method&gt;Req`` / ``...Resp`` with ``booster_msgs`` RpcReqMsg / | Statement / continuation | Contributes (``/booster/audio/&lt;method&gt;Req`` / ``...Resp`` with ``booster_msgs`` RpcReqMsg / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | RpcRespMsg) and the subscription to the frame topic the service names. A | Statement / continuation | Contributes RpcRespMsg) and the subscription to the frame topic the service names. A to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | worker thread runs ``AudioSessionController.step`` (calls block until the | Statement / continuation | Contributes worker thread runs ``AudioSessionController.step`` (calls block until the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | reply arrives on the executor thread). Requires ``booster_msgs`` from | Statement / continuation | Contributes reply arrives on the executor thread). Requires ``booster_msgs`` from to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ros2_ws (ros2_ws/src/booster_sdk_msgs). | Statement / continuation | Contributes ros2_ws (ros2_ws/src/booster_sdk_msgs). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | import logging | Python import | import logging | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import uuid | Python import | import uuid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from typing import Any | Python import | from typing import Any | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from app.robots.booster_t2.audio import ( | Python import | from app.robots.booster_t2.audio import CHANNEL_PREFIX, METHODS, RC_TIMEOUT, AudioCallError, AudioSessionController, AudioStore, parse_reply, request_header, ros_topic | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | CHANNEL_PREFIX, | Statement / continuation | Contributes CHANNEL_PREFIX, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | METHODS, | Statement / continuation | Contributes METHODS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | RC_TIMEOUT, | Statement / continuation | Contributes RC_TIMEOUT, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | AudioCallError, | Statement / continuation | Contributes AudioCallError, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | AudioSessionController, | Statement / continuation | Contributes AudioSessionController, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | AudioStore, | Statement / continuation | Contributes AudioStore, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | parse_reply, | Statement / continuation | Contributes parse_reply, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | request_header, | Statement / continuation | Contributes request_header, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ros_topic, | Statement / continuation | Contributes ros_topic, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | logger = logging.getLogger(__name__) | Assignment / annotation | Updates logger from logging.getLogger(__name__). | Evaluated in module / file scope; state changes may affect later calls. | logger |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | STEP_S = 0.2 | Assignment / annotation | Updates STEP_S from 0.2. | Evaluated in module / file scope; state changes may affect later calls. | STEP_S |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | class AudioBridge: | Class definition | Binds AudioBridge with bases object. | Class body is evaluated when the definition is reached. | AudioBridge |
| 38 | def __init__(self, node: Any, store: AudioStore) -&gt; None: | Function definition | Binds __init__ with arguments self, node: Any, store: AudioStore . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 39 | # Imported lazily: requires a sourced ROS 2 environment with ros2_ws built. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | from booster_msgs.audio import AudioCaptureFrameTopic | Python import | from booster_msgs.audio import AudioCaptureFrameTopic | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | from booster_msgs.msg import RpcReqMsg, RpcRespMsg | Python import | from booster_msgs.msg import RpcReqMsg, RpcRespMsg | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 | from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy | Python import | from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | self._node = node | Assignment / annotation | Updates self._node from node. | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._node |
| 45 | self._req_type = RpcReqMsg | Assignment / annotation | Updates self._req_type from RpcReqMsg. | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._req_type |
| 46 | self._frame_type = AudioCaptureFrameTopic | Assignment / annotation | Updates self._frame_type from AudioCaptureFrameTopic. | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._frame_type |
| 47 | # Requests: reliable, volatile (the SDK uses transient-local, which would replay | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | # old requests to a service that restarts; volatile matches its reader too). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | rpc_qos = QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=10, reliability=ReliabilityPolicy.RELIABLE, | Assignment / annotation | Updates rpc_qos from QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=10, reliability=ReliabilityPolicy.RELIABLE, durability=DurabilityPolicy.VOLATILE). | Evaluated in AudioBridge.__init__; state changes may affect later calls. | rpc_qos |
| 50 | durability=DurabilityPolicy.VOLATILE) | Statement / continuation | Contributes durability=DurabilityPolicy.VOLATILE) to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 51 | self._frame_qos_args = dict(history=HistoryPolicy.KEEP_LAST, depth=64, reliability=ReliabilityPolicy.BEST_EFFORT, | Assignment / annotation | Updates self._frame_qos_args from dict(history=HistoryPolicy.KEEP_LAST, depth=64, reliability=ReliabilityPolicy.BEST_EFFORT, durability=DurabilityPolicy.VOLATILE). | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._frame_qos_args |
| 52 | durability=DurabilityPolicy.VOLATILE) | Statement / continuation | Contributes durability=DurabilityPolicy.VOLATILE) to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge.__init__; effects depend on adjacent lines. | Enclosing construct |
| 53 | self._qos_type = QoSProfile | Assignment / annotation | Updates self._qos_type from QoSProfile. | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._qos_type |
| 54 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._lock |
| 55 | self._pending: dict[str, list[Any]] = {}  # uuid -&gt; [event, reply] | Assignment / annotation | Updates self._pending from {}. | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._pending |
| 56 | self._publishers: dict[str, Any] = {} | Assignment / annotation | Updates self._publishers from {}. | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._publishers |
| 57 | self._responses: dict[str, Any] = {} | Assignment / annotation | Updates self._responses from {}. | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._responses |
| 58 | for method in METHODS: | Iteration | Binds method for members of METHODS. | Repeats the enclosed operations in AudioBridge.__init__. | Loop body |
| 59 | name, _ = ros_topic(CHANNEL_PREFIX + method) | Assignment / annotation | Updates (name, _) from ros_topic(CHANNEL_PREFIX + method). | Evaluated in AudioBridge.__init__; state changes may affect later calls. | (name, _) |
| 60 | self._publishers[method] = node.create_publisher(RpcReqMsg, name + "Req", rpc_qos) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | RpcReqMsg, name + 'Req', rpc_qos. Runs in AudioBridge.__init__. | node.create_publisher |
| 61 | self._responses[method] = node.create_subscription(RpcRespMsg, name + "Resp", self._on_response, rpc_qos) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | RpcRespMsg, name + 'Resp', self._on_response, rpc_qos. Runs in AudioBridge.__init__. | node.create_subscription |
| 62 | self._frame_subscriptions: dict[str, Any] = {} | Assignment / annotation | Updates self._frame_subscriptions from {}. | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._frame_subscriptions |
| 63 | self.controller = AudioSessionController(store, self._call, self._service_ready, self._subscribe) | Assignment / annotation | Updates self.controller from AudioSessionController(store, self._call, self._service_ready, self._subscribe). | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self.controller |
| 64 | self._stop = threading.Event() | Assignment / annotation | Updates self._stop from threading.Event(). | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._stop |
| 65 | self._thread = threading.Thread(target=self._run, name="audio-session", daemon=True) | Assignment / annotation | Updates self._thread from threading.Thread(target=self._run, name='audio-session', daemon=True). | Evaluated in AudioBridge.__init__; state changes may affect later calls. | self._thread |
| 66 | self._thread.start() | Function or method call | Applies self._thread.start to the configured arguments. | Runs when AudioBridge.__init__ reaches the expression. | self._thread.start |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | # ---- RPC -------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | def _service_ready(self) -&gt; bool: | Function definition | Binds _service_ready with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _service_ready |
| 71 | """Every channel's request reader and response writer is matched (otherwise a request is lost).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 72 | return all(self._publishers[m].get_subscription_count() &gt; 0 and self._responses[m].get_publisher_count() &gt; 0 | Return | Exits with all((self._publishers[m].get_subscription_count() &gt; 0 and self._responses[m].get_publisher_count() &gt; 0 for m in METHODS)). | Control and any result return to the caller. | Caller |
| 73 | for m in METHODS) | Statement / continuation | Contributes for m in METHODS) to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge._service_ready; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | def _call(self, method: str, body: dict, timeout: float) -&gt; dict: | Function definition | Binds _call with arguments self, method: str, body: dict, timeout: float . | Defines the callable during module or class initialization; body runs on invocation. | _call |
| 76 | key = str(uuid.uuid4()) | Assignment / annotation | Updates key from str(uuid.uuid4()). | Evaluated in AudioBridge._call; state changes may affect later calls. | key |
| 77 | entry: list[Any] = [threading.Event(), None] | Assignment / annotation | Updates entry from [threading.Event(), None]. | Evaluated in AudioBridge._call; state changes may affect later calls. | entry |
| 78 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 79 | self._pending[key] = entry | Assignment / annotation | Updates self._pending[key] from entry. | Evaluated in AudioBridge._call; state changes may affect later calls. | self._pending[key] |
| 80 | msg = self._req_type() | Assignment / annotation | Updates msg from self._req_type(). | Evaluated in AudioBridge._call; state changes may affect later calls. | msg |
| 81 | msg.uuid = key | Assignment / annotation | Updates msg.uuid from key. | Evaluated in AudioBridge._call; state changes may affect later calls. | msg.uuid |
| 82 | msg.header = request_header() | Assignment / annotation | Updates msg.header from request_header(). | Evaluated in AudioBridge._call; state changes may affect later calls. | msg.header |
| 83 | msg.body = json.dumps(body) | Assignment / annotation | Updates msg.body from json.dumps(body). | Evaluated in AudioBridge._call; state changes may affect later calls. | msg.body |
| 84 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge._call; effects depend on adjacent lines. | Enclosing construct |
| 85 | self._publishers[method].publish(msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | msg. Runs in AudioBridge._call. | self._publishers[method].publish |
| 86 | if not entry[0].wait(timeout): | Conditional | Checks not entry[0].wait(timeout). | Only the matching branch executes in AudioBridge._call. | Branch body |
| 87 | raise AudioCallError(method, RC_TIMEOUT, f"no reply within {timeout:.1f} s") | Exception | Raises AudioCallError(method, RC_TIMEOUT, f'no reply within {timeout:.1f} s'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 88 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge._call; effects depend on adjacent lines. | Enclosing construct |
| 89 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 90 | self._pending.pop(key, None) | Function or method call | Applies self._pending.pop to key, None. | Runs when AudioBridge._call reaches the expression. | self._pending.pop |
| 91 | return parse_reply(method, entry[1].header, entry[1].body) | Return | Exits with parse_reply(method, entry[1].header, entry[1].body). | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def _on_response(self, msg: Any) -&gt; None: | Function definition | Binds _on_response with arguments self, msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | _on_response |
| 94 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 95 | entry = self._pending.get(msg.uuid) | Assignment / annotation | Updates entry from self._pending.get(msg.uuid). | Evaluated in AudioBridge._on_response; state changes may affect later calls. | entry |
| 96 | if entry is not None:  # replies to other clients share the topic | Conditional | Checks entry is not None. | Only the matching branch executes in AudioBridge._on_response. | Branch body |
| 97 | entry[1] = msg | Assignment / annotation | Updates entry[1] from msg. | Evaluated in AudioBridge._on_response; state changes may affect later calls. | entry[1] |
| 98 | entry[0].set() | Function or method call | Applies entry[0].set to the configured arguments. | Runs when AudioBridge._on_response reaches the expression. | entry[0].set |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | # ---- frames ------------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | def _subscribe(self, dds_topic: str) -&gt; None: | Function definition | Binds _subscribe with arguments self, dds_topic: str . | Defines the callable during module or class initialization; body runs on invocation. | _subscribe |
| 103 | if dds_topic in self._frame_subscriptions: | Conditional | Checks dds_topic in self._frame_subscriptions. | Only the matching branch executes in AudioBridge._subscribe. | Branch body |
| 104 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 105 | name, verbatim = ros_topic(dds_topic) | Assignment / annotation | Updates (name, verbatim) from ros_topic(dds_topic). | Evaluated in AudioBridge._subscribe; state changes may affect later calls. | (name, verbatim) |
| 106 | qos = self._qos_type(**self._frame_qos_args, avoid_ros_namespace_conventions=verbatim) | Assignment / annotation | Updates qos from self._qos_type(**self._frame_qos_args, avoid_ros_namespace_conventions=verbatim). | Evaluated in AudioBridge._subscribe; state changes may affect later calls. | qos |
| 107 | self._frame_subscriptions[dds_topic] = self._node.create_subscription(self._frame_type, name, self._on_frame, qos) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | self._frame_type, name, self._on_frame, qos. Runs in AudioBridge._subscribe. | self._node.create_subscription |
| 108 | logger.info("audio: subscribed to %s (%s)", name, dds_topic) | Function or method call | Applies logger.info to 'audio: subscribed to %s (%s)', name, dds_topic. | Runs when AudioBridge._subscribe reaches the expression. | logger.info |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def _on_frame(self, msg: Any) -&gt; None: | Function definition | Binds _on_frame with arguments self, msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | _on_frame |
| 111 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge._on_frame; effects depend on adjacent lines. | Enclosing construct |
| 112 | pcm = msg.raw_pcm | Assignment / annotation | Updates pcm from msg.raw_pcm. | Evaluated in AudioBridge._on_frame; state changes may affect later calls. | pcm |
| 113 | data = pcm.tobytes() if hasattr(pcm, "tobytes") else b"".join(int(s).to_bytes(2, "little", signed=True) for s in pcm) | Assignment / annotation | Updates data from pcm.tobytes() if hasattr(pcm, 'tobytes') else b''.join((int(s).to_bytes(2, 'little', signed=True) for s in pcm)). | Evaluated in AudioBridge._on_frame; state changes may affect later calls. | data |
| 114 | if sys.byteorder == "big" and hasattr(pcm, "tobytes"): | Conditional | Checks sys.byteorder == 'big' and hasattr(pcm, 'tobytes'). | Only the matching branch executes in AudioBridge._on_frame. | Branch body |
| 115 | swapped = type(pcm)(pcm.typecode, pcm) | Assignment / annotation | Updates swapped from type(pcm)(pcm.typecode, pcm). | Evaluated in AudioBridge._on_frame; state changes may affect later calls. | swapped |
| 116 | swapped.byteswap() | Function or method call | Applies swapped.byteswap to the configured arguments. | Runs when AudioBridge._on_frame reaches the expression. | swapped.byteswap |
| 117 | data = swapped.tobytes() | Assignment / annotation | Updates data from swapped.tobytes(). | Evaluated in AudioBridge._on_frame; state changes may affect later calls. | data |
| 118 | h = msg.header | Assignment / annotation | Updates h from msg.header. | Evaluated in AudioBridge._on_frame; state changes may affect later calls. | h |
| 119 | self.controller.on_frame(int(h.session_type), int(h.session_id), h.client_id, bool(msg.raw_valid), | Function or method call | Applies self.controller.on_frame to int(h.session_type), int(h.session_id), h.client_id, bool(msg.raw_valid), int(msg.raw_sample_rate_hz), max(1, int(msg.raw_channels)), pcm, data. | Runs when AudioBridge._on_frame reaches the expression. | self.controller.on_frame |
| 120 | int(msg.raw_sample_rate_hz), max(1, int(msg.raw_channels)), pcm, data) | Function or method call | Applies int to msg.raw_sample_rate_hz. | Runs when AudioBridge._on_frame reaches the expression. | int |
| 121 | except Exception:  # noqa: BLE001 - a malformed frame must not stop the executor | Statement / continuation | Contributes except Exception: # noqa: BLE001 - a malformed frame must not stop the executor to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge._on_frame; effects depend on adjacent lines. | Enclosing construct |
| 122 | logger.exception("audio: cannot read a capture frame") | Function or method call | Applies logger.exception to 'audio: cannot read a capture frame'. | Runs when AudioBridge._on_frame reaches the expression. | logger.exception |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | # ---- lifecycle ---------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | def _run(self) -&gt; None: | Function definition | Binds _run with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _run |
| 127 | while not self._stop.is_set(): | Conditional loop | Repeats while not self._stop.is_set() is true. | Runs until the guard changes or control exits. | Loop body |
| 128 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge._run; effects depend on adjacent lines. | Enclosing construct |
| 129 | self.controller.step() | Function or method call | Applies self.controller.step to the configured arguments. | Runs when AudioBridge._run reaches the expression. | self.controller.step |
| 130 | except Exception:  # noqa: BLE001 - keep the worker alive | Statement / continuation | Contributes except Exception: # noqa: BLE001 - keep the worker alive to the surrounding expression, declaration or configuration. | Interpreted in AudioBridge._run; effects depend on adjacent lines. | Enclosing construct |
| 131 | logger.exception("audio: session step failed") | Function or method call | Applies logger.exception to 'audio: session step failed'. | Runs when AudioBridge._run reaches the expression. | logger.exception |
| 132 | self._stop.wait(STEP_S) | Function or method call | Applies self._stop.wait to STEP_S. | Runs when AudioBridge._run reaches the expression. | self._stop.wait |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def shutdown(self) -&gt; None: | Function definition | Binds shutdown with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | shutdown |
| 135 | """Close the session while the executor still delivers replies.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 136 | self._stop.set() | Function or method call | Applies self._stop.set to the configured arguments. | Runs when AudioBridge.shutdown reaches the expression. | self._stop.set |
| 137 | self._thread.join(timeout=2.0) | Function or method call | Applies self._thread.join to the configured arguments. | Runs when AudioBridge.shutdown reaches the expression. | self._thread.join |
| 138 | self.controller.close("Dashboard stopped") | Function or method call | Applies self.controller.close to 'Dashboard stopped'. | Runs when AudioBridge.shutdown reaches the expression. | self.controller.close |

<a id="f-81fde5024c6690"></a>

#### 10.305 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/camera_bridge.py

- Package and format — · python · dashboard Python service. 46 lines.
- Role Read-only subscriptions to the robot's camera image topics (Teleop camera panels)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](#f-abac149eb6bc3d).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b).
- Definitions CameraBridge L18, __init__ L19, subscribe L30, _relay L37, on_msg L38.

**Original source with line numbers**

```python
    1  """Read-only subscriptions to the robot's camera image topics (Teleop camera panels).
    2  
    3  ``RosManager`` discovers the image topics on the ROS 2 graph and calls
    4  ``subscribe`` once per stream. sensor_msgs/CompressedImage is relayed
    5  unchanged (every frame); sensor_msgs/Image is relayed as pixel bytes at most
    6  ``MAX_RAW_HZ`` times per second (the browser draws it). Every message is
    7  counted for the frame rate. No image is processed here, and a malformed
    8  message is recorded on its stream and never stops the executor.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  from typing import Any, Callable
   14  
   15  from app.robots.booster_t2.cameras import CameraSpec, CameraStore, compressed_frame, raw_frame
   16  
   17  
   18  class CameraBridge:
   19      def __init__(self, node: Any, store: CameraStore) -> None:
   20          # Imported lazily: requires a sourced ROS 2 environment.
   21          from rclpy.qos import qos_profile_sensor_data
   22          from sensor_msgs.msg import CompressedImage, Image
   23  
   24          self._node = node
   25          self._store = store
   26          self._qos = qos_profile_sensor_data
   27          self._types = {True: CompressedImage, False: Image}
   28          self._subscriptions: list[Any] = []
   29  
   30      def subscribe(self, spec: CameraSpec) -> None:
   31          convert = compressed_frame if spec.compressed else raw_frame
   32          callback = self._relay(self._store, spec, convert, every_frame=spec.compressed)
   33          # Sensor-data QoS (best effort) matches reliable and best-effort publishers.
   34          self._subscriptions.append(self._node.create_subscription(self._types[spec.compressed], spec.topic, callback, self._qos))
   35  
   36      @staticmethod
   37      def _relay(store: CameraStore, spec: CameraSpec, convert: Callable[[Any], dict], every_frame: bool) -> Callable[[Any], None]:
   38          def on_msg(msg: Any) -> None:
   39              if not store.arrival(spec.key) and not every_frame:
   40                  return
   41              try:
   42                  store.put(spec.key, convert(msg))
   43              except Exception as exc:  # noqa: BLE001 - malformed message must not kill the executor
   44                  store.fail(spec.key, f"Cannot show frames from {spec.topic}: {exc}")
   45  
   46          return on_msg
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Read-only subscriptions to the robot's camera image topics (Teleop camera panels). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``RosManager`` discovers the image topics on the ROS 2 graph and calls | Statement / continuation | Contributes ``RosManager`` discovers the image topics on the ROS 2 graph and calls to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``subscribe`` once per stream. sensor_msgs/CompressedImage is relayed | Statement / continuation | Contributes ``subscribe`` once per stream. sensor_msgs/CompressedImage is relayed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | unchanged (every frame); sensor_msgs/Image is relayed as pixel bytes at most | Statement / continuation | Contributes unchanged (every frame); sensor_msgs/Image is relayed as pixel bytes at most to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ``MAX_RAW_HZ`` times per second (the browser draws it). Every message is | Statement / continuation | Contributes ``MAX_RAW_HZ`` times per second (the browser draws it). Every message is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | counted for the frame rate. No image is processed here, and a malformed | Statement / continuation | Contributes counted for the frame rate. No image is processed here, and a malformed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | message is recorded on its stream and never stops the executor. | Statement / continuation | Contributes message is recorded on its stream and never stops the executor. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from typing import Any, Callable | Python import | from typing import Any, Callable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.robots.booster_t2.cameras import CameraSpec, CameraStore, compressed_frame, raw_frame | Python import | from app.robots.booster_t2.cameras import CameraSpec, CameraStore, compressed_frame, raw_frame | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | class CameraBridge: | Class definition | Binds CameraBridge with bases object. | Class body is evaluated when the definition is reached. | CameraBridge |
| 19 | def __init__(self, node: Any, store: CameraStore) -&gt; None: | Function definition | Binds __init__ with arguments self, node: Any, store: CameraStore . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 20 | # Imported lazily: requires a sourced ROS 2 environment. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from sensor_msgs.msg import CompressedImage, Image | Python import | from sensor_msgs.msg import CompressedImage, Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | self._node = node | Assignment / annotation | Updates self._node from node. | Evaluated in CameraBridge.__init__; state changes may affect later calls. | self._node |
| 25 | self._store = store | Assignment / annotation | Updates self._store from store. | Evaluated in CameraBridge.__init__; state changes may affect later calls. | self._store |
| 26 | self._qos = qos_profile_sensor_data | Assignment / annotation | Updates self._qos from qos_profile_sensor_data. | Evaluated in CameraBridge.__init__; state changes may affect later calls. | self._qos |
| 27 | self._types = {True: CompressedImage, False: Image} | Assignment / annotation | Updates self._types from {True: CompressedImage, False: Image}. | Evaluated in CameraBridge.__init__; state changes may affect later calls. | self._types |
| 28 | self._subscriptions: list[Any] = [] | Assignment / annotation | Updates self._subscriptions from []. | Evaluated in CameraBridge.__init__; state changes may affect later calls. | self._subscriptions |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def subscribe(self, spec: CameraSpec) -&gt; None: | Function definition | Binds subscribe with arguments self, spec: CameraSpec . | Defines the callable during module or class initialization; body runs on invocation. | subscribe |
| 31 | convert = compressed_frame if spec.compressed else raw_frame | Assignment / annotation | Updates convert from compressed_frame if spec.compressed else raw_frame. | Evaluated in CameraBridge.subscribe; state changes may affect later calls. | convert |
| 32 | callback = self._relay(self._store, spec, convert, every_frame=spec.compressed) | Assignment / annotation | Updates callback from self._relay(self._store, spec, convert, every_frame=spec.compressed). | Evaluated in CameraBridge.subscribe; state changes may affect later calls. | callback |
| 33 | # Sensor-data QoS (best effort) matches reliable and best-effort publishers. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | self._subscriptions.append(self._node.create_subscription(self._types[spec.compressed], spec.topic, callback, self._qos)) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | self._types[spec.compressed], spec.topic, callback, self._qos. Runs in CameraBridge.subscribe. | self._node.create_subscription |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in CameraBridge; effects depend on adjacent lines. | Enclosing construct |
| 37 | def _relay(store: CameraStore, spec: CameraSpec, convert: Callable[[Any], dict], every_frame: bool) -&gt; Callable[[Any], None]: | Function definition | Binds _relay with arguments store: CameraStore, spec: CameraSpec, convert: Callable[[Any], dict], every_frame: bool . | Defines the callable during module or class initialization; body runs on invocation. | _relay |
| 38 | def on_msg(msg: Any) -&gt; None: | Function definition | Binds on_msg with arguments msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | on_msg |
| 39 | if not store.arrival(spec.key) and not every_frame: | Conditional | Checks not store.arrival(spec.key) and (not every_frame). | Only the matching branch executes in CameraBridge._relay.on_msg. | Branch body |
| 40 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 41 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in CameraBridge._relay.on_msg; effects depend on adjacent lines. | Enclosing construct |
| 42 | store.put(spec.key, convert(msg)) | Function or method call | Applies store.put to spec.key, convert(msg). | Runs when CameraBridge._relay.on_msg reaches the expression. | store.put |
| 43 | except Exception as exc:  # noqa: BLE001 - malformed message must not kill the executor | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - malformed message must not kill the executor to the surrounding expression, declaration or configuration. | Interpreted in CameraBridge._relay.on_msg; effects depend on adjacent lines. | Enclosing construct |
| 44 | store.fail(spec.key, f"Cannot show frames from {spec.topic}: {exc}") | Function or method call | Applies store.fail to spec.key, f'Cannot show frames from {spec.topic}: {exc}'. | Runs when CameraBridge._relay.on_msg reaches the expression. | store.fail |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | return on_msg | Return | Exits with on_msg. | Control and any result return to the caller. | Caller |

<a id="f-ebf66fa17dee1a"></a>

#### 10.306 Booster_T2/dashboard/backend/app/robots/booster_t2/ros/mapping_bridge.py

- Package and format — · python · dashboard Python service. 44 lines.
- Role Read-only subscriptions to the mapping launch's outputs (Navigation page)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/services/mapping_store.py](part_042.md#f-a2c0f84de4f29f).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/tests/test_mapping_runtime.py](part_047.md#f-2a3d1defa9b48d).
- Definitions MappingBridge L20, __init__ L21, _on_grid L34.

**Original source with line numbers**

```python
    1  """Read-only subscriptions to the mapping launch's outputs (Navigation page).
    2  
    3  Two topics, both small or rare: the T2 mapping node's status JSON (2 Hz) and
    4  RTAB-Map's 2D occupancy grid (at most once a second, latched). Nothing is
    5  published; with mapping stopped there are no publishers and nothing arrives.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import math
   11  from typing import Any
   12  
   13  from app.services.mapping_store import MappingStore
   14  
   15  NAMESPACE = "/booster_t2/mapping"  # mapping/t2_rtabmap.launch.py
   16  STATUS_TOPIC = f"{NAMESPACE}/status"
   17  MAP_TOPIC = f"{NAMESPACE}/map"
   18  
   19  
   20  class MappingBridge:
   21      def __init__(self, node: Any, store: MappingStore) -> None:
   22          # Imported lazily: requires a sourced ROS 2 environment.
   23          from nav_msgs.msg import OccupancyGrid
   24          from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy
   25          from std_msgs.msg import String
   26  
   27          self._store = store
   28          latched = QoSProfile(depth=1, reliability=ReliabilityPolicy.RELIABLE, durability=DurabilityPolicy.TRANSIENT_LOCAL)
   29          self._subscriptions = [
   30              node.create_subscription(String, STATUS_TOPIC, lambda m: store.put_status(m.data), 1),
   31              node.create_subscription(OccupancyGrid, MAP_TOPIC, self._on_grid, latched),
   32          ]
   33  
   34      def _on_grid(self, msg: Any) -> None:
   35          info = msg.info
   36          q = info.origin.orientation
   37          # RTAB-Map's grid is axis-aligned; a rotated origin is not drawn (and never guessed).
   38          if abs(2.0 * math.atan2(q.z, q.w)) > 1e-3 or abs(q.x) > 1e-3 or abs(q.y) > 1e-3:
   39              return
   40          try:
   41              self._store.put_grid(int(info.width), int(info.height), float(info.resolution),
   42                                   float(info.origin.position.x), float(info.origin.position.y), bytes(msg.data))
   43          except ValueError:
   44              pass  # a malformed grid must not stop the executor
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Read-only subscriptions to the mapping launch's outputs (Navigation page). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Two topics, both small or rare: the T2 mapping node's status JSON (2 Hz) and | Statement / continuation | Contributes Two topics, both small or rare: the T2 mapping node's status JSON (2 Hz) and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | RTAB-Map's 2D occupancy grid (at most once a second, latched). Nothing is | Statement / continuation | Contributes RTAB-Map's 2D occupancy grid (at most once a second, latched). Nothing is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | published; with mapping stopped there are no publishers and nothing arrives. | Statement / continuation | Contributes published; with mapping stopped there are no publishers and nothing arrives. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from typing import Any | Python import | from typing import Any | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from app.services.mapping_store import MappingStore | Python import | from app.services.mapping_store import MappingStore | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | NAMESPACE = "/booster_t2/mapping"  # mapping/t2_rtabmap.launch.py | Assignment / annotation | Updates NAMESPACE from '/booster_t2/mapping'. | Evaluated in module / file scope; state changes may affect later calls. | NAMESPACE |
| 16 | STATUS_TOPIC = f"{NAMESPACE}/status" | Assignment / annotation | Updates STATUS_TOPIC from f'{NAMESPACE}/status'. | Evaluated in module / file scope; state changes may affect later calls. | STATUS_TOPIC |
| 17 | MAP_TOPIC = f"{NAMESPACE}/map" | Assignment / annotation | Updates MAP_TOPIC from f'{NAMESPACE}/map'. | Evaluated in module / file scope; state changes may affect later calls. | MAP_TOPIC |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | class MappingBridge: | Class definition | Binds MappingBridge with bases object. | Class body is evaluated when the definition is reached. | MappingBridge |
| 21 | def __init__(self, node: Any, store: MappingStore) -&gt; None: | Function definition | Binds __init__ with arguments self, node: Any, store: MappingStore . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 22 | # Imported lazily: requires a sourced ROS 2 environment. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | from nav_msgs.msg import OccupancyGrid | Python import | from nav_msgs.msg import OccupancyGrid | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy | Python import | from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | self._store = store | Assignment / annotation | Updates self._store from store. | Evaluated in MappingBridge.__init__; state changes may affect later calls. | self._store |
| 28 | latched = QoSProfile(depth=1, reliability=ReliabilityPolicy.RELIABLE, durability=DurabilityPolicy.TRANSIENT_LOCAL) | Assignment / annotation | Updates latched from QoSProfile(depth=1, reliability=ReliabilityPolicy.RELIABLE, durability=DurabilityPolicy.TRANSIENT_LOCAL). | Evaluated in MappingBridge.__init__; state changes may affect later calls. | latched |
| 29 | self._subscriptions = [ | Assignment / annotation | Updates self._subscriptions from [node.create_subscription(String, STATUS_TOPIC, lambda m: store.put_status(m.data), 1), node.create_subscription(OccupancyGrid, MAP_TOPIC, self._on_grid, latch…. | Evaluated in MappingBridge.__init__; state changes may affect later calls. | self._subscriptions |
| 30 | node.create_subscription(String, STATUS_TOPIC, lambda m: store.put_status(m.data), 1), | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | String, STATUS_TOPIC, lambda m: store.put_status(m.data), 1. Runs in MappingBridge.__init__. | node.create_subscription |
| 31 | node.create_subscription(OccupancyGrid, MAP_TOPIC, self._on_grid, latched), | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | OccupancyGrid, MAP_TOPIC, self._on_grid, latched. Runs in MappingBridge.__init__. | node.create_subscription |
| 32 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | def _on_grid(self, msg: Any) -&gt; None: | Function definition | Binds _on_grid with arguments self, msg: Any . | Defines the callable during module or class initialization; body runs on invocation. | _on_grid |
| 35 | info = msg.info | Assignment / annotation | Updates info from msg.info. | Evaluated in MappingBridge._on_grid; state changes may affect later calls. | info |
| 36 | q = info.origin.orientation | Assignment / annotation | Updates q from info.origin.orientation. | Evaluated in MappingBridge._on_grid; state changes may affect later calls. | q |
| 37 | # RTAB-Map's grid is axis-aligned; a rotated origin is not drawn (and never guessed). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | if abs(2.0 * math.atan2(q.z, q.w)) &gt; 1e-3 or abs(q.x) &gt; 1e-3 or abs(q.y) &gt; 1e-3: | Conditional | Checks abs(2.0 * math.atan2(q.z, q.w)) &gt; 0.001 or abs(q.x) &gt; 0.001 or abs(q.y) &gt; 0.001. | Only the matching branch executes in MappingBridge._on_grid. | Branch body |
| 39 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 40 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in MappingBridge._on_grid; effects depend on adjacent lines. | Enclosing construct |
| 41 | self._store.put_grid(int(info.width), int(info.height), float(info.resolution), | Function or method call | Applies self._store.put_grid to int(info.width), int(info.height), float(info.resolution), float(info.origin.position.x), float(info.origin.position.y), bytes(msg.data). | Runs when MappingBridge._on_grid reaches the expression. | self._store.put_grid |
| 42 | float(info.origin.position.x), float(info.origin.position.y), bytes(msg.data)) | Function or method call | Applies float to info.origin.position.x. | Runs when MappingBridge._on_grid reaches the expression. | float |
| 43 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in MappingBridge._on_grid; effects depend on adjacent lines. | Enclosing construct |
| 44 | pass  # a malformed grid must not stop the executor | Statement / continuation | Contributes pass # a malformed grid must not stop the executor to the surrounding expression, declaration or configuration. | Interpreted in MappingBridge._on_grid; effects depend on adjacent lines. | Enclosing construct |

