# Source atlas · Part 40

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_039.md) · [Next part](part_041.md)

<a id="f-fff099de5fa7ff"></a>

#### 10.324 Booster_T2/dashboard/backend/app/robots/perception.py

- Package and format — · python · dashboard Python service. 277 lines.
- Role Robot-neutral perception normalization (Stage 25)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/sensors.py](#f-2df10425849fde).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](#f-de85983446ee93), [Booster_T2/dashboard/backend/app/services/perception_service.py](part_042.md#f-1c413fc1cf3b54), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316).
- Definitions PerceptionFrame L56, PerceptionSource L62, MalformedFrame L74, _int L78, _float L86, _str L95, _confidence L103, _object L110, _list L116, _detection L125, parse_frame L151, frame_freshness L206, section L215, placeholder_perception L229, perception_snapshot L243, latest L71.

**Original source with line numbers**

```python
    1  """Robot-neutral perception normalization (Stage 25).
    2  
    3  A robot's perception outputs reach the dashboard through a ``PerceptionSource``
    4  (published by the robot's own application; tests inject deterministic
    5  fixtures). ``perception_snapshot()`` validates the latest frame's metadata and
    6  builds the common ``PerceptionSnapshot``; nothing here knows a robot, a
    7  detector or a transport.
    8  
    9  Frame contract (one JSON object per frame; every key except ``camera`` optional):
   10  
   11      camera            str     camera the frame comes from
   12      sequence          int     frame counter
   13      stamp_ms          number  capture time, epoch milliseconds
   14      width, height     int     image size in pixels
   15      encoding          str     e.g. "rgb8"
   16      detections        list    {label, confidence 0..1, bbox {x, y, width, height, unit px|normalized},
   17                                 track_id, camera, ...detector-specific keys → extensions}
   18      depth             object  {camera, width, height, min_range_m, max_range_m}; null = missing
   19      segmentation      object  {classes: [str], width, height}
   20      point_cloud       object  {points: int, frame: str}
   21      tracked_objects   list    {track_id, label, confidence, last_seen}
   22  
   23  A frame that breaks this contract is refused whole (ERROR, reason given):
   24  nothing from it is shown. Freshness uses the source's own ``stale_after_ms``
   25  with the Stage 11 rule (age > threshold = stale).
   26  """
   27  
   28  from __future__ import annotations
   29  
   30  import time
   31  from dataclasses import dataclass
   32  from typing import Any, Iterable, Optional, Protocol
   33  
   34  from app.models.perception import (
   35      SECTION_LABELS,
   36      SECTION_MODELS,
   37      BoundingBox,
   38      CameraFrame,
   39      DepthInfo,
   40      Detection,
   41      DetectionValues,
   42      PerceptionSection,
   43      PerceptionSnapshot,
   44      PointCloudInfo,
   45      SegmentationInfo,
   46      TrackedObject,
   47      TrackedValues,
   48  )
   49  from app.models.robots import CapabilitySupport, RobotId
   50  from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorSource, SensorState
   51  from app.models.status import Freshness
   52  from app.robots.sensors import number, state_from
   53  
   54  
   55  @dataclass(frozen=True)
   56  class PerceptionFrame:
   57      raw: Any
   58      received_mono: float
   59      received_wall_ms: float
   60  
   61  
   62  class PerceptionSource(Protocol):
   63      robot_id: str
   64      # Where the frames come from (topic / stream name).
   65      name: str
   66      origin: SensorOrigin
   67      stale_after_ms: int
   68      # Sections this source publishes; the others are NOT_REPORTED.
   69      provides: frozenset[str]
   70  
   71      def latest(self) -> Optional[PerceptionFrame]: ...
   72  
   73  
   74  class MalformedFrame(ValueError):
   75      """The frame breaks the perception frame contract; nothing from it is shown."""
   76  
   77  
   78  def _int(value: Any, name: str, required: bool = False) -> Optional[int]:
   79      if value is None and not required:
   80          return None
   81      if isinstance(value, bool) or not isinstance(value, int) or value < 0:
   82          raise MalformedFrame(f"{name} must be a non-negative integer, got {value!r}")
   83      return value
   84  
   85  
   86  def _float(value: Any, name: str) -> Optional[float]:
   87      if value is None:
   88          return None
   89      n = number(value)
   90      if n is None:
   91          raise MalformedFrame(f"{name} must be a finite number, got {value!r}")
   92      return n
   93  
   94  
   95  def _str(value: Any, name: str, required: bool = False) -> Optional[str]:
   96      if value is None and not required:
   97          return None
   98      if not isinstance(value, str) or not value.strip():
   99          raise MalformedFrame(f"{name} must be a non-empty string, got {value!r}")
  100      return value
  101  
  102  
  103  def _confidence(value: Any, name: str) -> Optional[float]:
  104      c = _float(value, name)
  105      if c is not None and not 0.0 <= c <= 1.0:
  106          raise MalformedFrame(f"{name} must be within 0..1, got {c}")
  107      return c
  108  
  109  
  110  def _object(value: Any, name: str) -> dict[str, Any]:
  111      if not isinstance(value, dict):
  112          raise MalformedFrame(f"{name} must be an object")
  113      return value
  114  
  115  
  116  def _list(value: Any, name: str) -> list[Any]:
  117      if not isinstance(value, list):
  118          raise MalformedFrame(f"{name} must be a list")
  119      return value
  120  
  121  
  122  _DETECTION_KEYS = {"label", "confidence", "bbox", "track_id", "camera"}
  123  
  124  
  125  def _detection(item: Any, i: int, camera: str, stamp: Optional[float]) -> Detection:
  126      d = _object(item, f"detections[{i}]")
  127      bbox = None
  128      if d.get("bbox") is not None:
  129          b = _object(d["bbox"], f"detections[{i}].bbox")
  130          values = {k: _float(b.get(k), f"detections[{i}].bbox.{k}") for k in ("x", "y", "width", "height")}
  131          if any(v is None for v in values.values()) or values["width"] < 0 or values["height"] < 0:  # type: ignore[operator]
  132              raise MalformedFrame(f"detections[{i}].bbox needs x, y and a non-negative width and height")
  133          unit = b.get("unit", "px")
  134          if unit not in ("px", "normalized"):
  135              raise MalformedFrame(f"detections[{i}].bbox.unit must be px or normalized")
  136          bbox = BoundingBox(unit=unit, **values)  # type: ignore[arg-type]
  137      track = d.get("track_id")
  138      if track is not None and (isinstance(track, bool) or not isinstance(track, (str, int))):
  139          raise MalformedFrame(f"detections[{i}].track_id must be a string or integer")
  140      return Detection(
  141          label=_str(d.get("label"), f"detections[{i}].label", required=True),  # type: ignore[arg-type]
  142          confidence=_confidence(d.get("confidence"), f"detections[{i}].confidence"),
  143          bbox=bbox,
  144          track_id=str(track) if track is not None else None,
  145          timestamp=stamp,
  146          source_camera=_str(d.get("camera"), f"detections[{i}].camera") or camera,
  147          extensions={k: v for k, v in d.items() if k not in _DETECTION_KEYS},
  148      )
  149  
  150  
  151  def parse_frame(raw: Any) -> dict[str, Any]:
  152      """Section values of one frame (None = the frame carries none); raises MalformedFrame."""
  153      frame = _object(raw, "frame")
  154      camera = _str(frame.get("camera"), "camera", required=True)
  155      assert camera is not None
  156      stamp = _float(frame.get("stamp_ms"), "stamp_ms")
  157      out: dict[str, Any] = {
  158          "camera": CameraFrame(
  159              camera=camera,
  160              sequence=_int(frame.get("sequence"), "sequence"),
  161              width=_int(frame.get("width"), "width"),
  162              height=_int(frame.get("height"), "height"),
  163              encoding=_str(frame.get("encoding"), "encoding"),
  164          )
  165      }
  166      if "detections" in frame:
  167          items = _list(frame["detections"], "detections")
  168          out["detections"] = DetectionValues(
  169              detections=[_detection(item, i, camera, stamp) for i, item in enumerate(items)],
  170              frame_sequence=out["camera"].sequence,
  171          )
  172      if frame.get("depth") is not None:
  173          d = _object(frame["depth"], "depth")
  174          lo, hi = _float(d.get("min_range_m"), "depth.min_range_m"), _float(d.get("max_range_m"), "depth.max_range_m")
  175          if lo is not None and hi is not None and lo > hi:
  176              raise MalformedFrame("depth.min_range_m is above depth.max_range_m")
  177          out["depth"] = DepthInfo(
  178              camera=_str(d.get("camera"), "depth.camera"), width=_int(d.get("width"), "depth.width"),
  179              height=_int(d.get("height"), "depth.height"), min_range_m=lo, max_range_m=hi,
  180          )
  181      if frame.get("segmentation") is not None:
  182          s = _object(frame["segmentation"], "segmentation")
  183          classes = [_str(c, "segmentation.classes[]", required=True) for c in _list(s.get("classes", []), "segmentation.classes")]
  184          out["segmentation"] = SegmentationInfo(
  185              classes=classes, width=_int(s.get("width"), "segmentation.width"), height=_int(s.get("height"), "segmentation.height")  # type: ignore[arg-type]
  186          )
  187      if frame.get("point_cloud") is not None:
  188          pc = _object(frame["point_cloud"], "point_cloud")
  189          out["point_cloud"] = PointCloudInfo(points=_int(pc.get("points"), "point_cloud.points"), frame=_str(pc.get("frame"), "point_cloud.frame"))
  190      if "tracked_objects" in frame:
  191          objects = []
  192          for i, item in enumerate(_list(frame["tracked_objects"], "tracked_objects")):
  193              o = _object(item, f"tracked_objects[{i}]")
  194              track = o.get("track_id")
  195              if track is None or isinstance(track, bool) or not isinstance(track, (str, int)):
  196                  raise MalformedFrame(f"tracked_objects[{i}].track_id is required")
  197              objects.append(TrackedObject(
  198                  track_id=str(track), label=_str(o.get("label"), f"tracked_objects[{i}].label", required=True),  # type: ignore[arg-type]
  199                  confidence=_confidence(o.get("confidence"), f"tracked_objects[{i}].confidence"),
  200                  last_seen=_float(o.get("last_seen"), f"tracked_objects[{i}].last_seen"),
  201              ))
  202          out["tracked_objects"] = TrackedValues(objects=objects)
  203      return out
  204  
  205  
  206  def frame_freshness(frame: Optional[PerceptionFrame], stale_after_ms: int, now_mono: float) -> Freshness:
  207      """The Stage 11 freshness rule for one perception source."""
  208      if frame is None:
  209          return Freshness(received=False, stale=True, stale_after_ms=stale_after_ms)
  210      age_ms = max(0, int((now_mono - frame.received_mono) * 1000))
  211      return Freshness(received=True, last_update=frame.received_wall_ms, age_ms=age_ms, stale=age_ms > stale_after_ms,
  212                       stale_after_ms=stale_after_ms)
  213  
  214  
  215  def section(key: str, state: SensorState, *, values: Any = None, freshness: Optional[Freshness] = None, source: Optional[str] = None,
  216              origin: SensorOrigin = SensorOrigin.NONE, reason: str = "", devices: Iterable[str] = ()) -> PerceptionSection:
  217      if state in AVAILABLE_STATES and values is None:
  218          state, reason = SensorState.NO_DATA, reason or f"The frame carries no {SECTION_LABELS[key].lower()}"
  219      if state not in AVAILABLE_STATES:
  220          values = None
  221      return SECTION_MODELS[key](
  222          key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None,
  223          state=state, freshness=freshness,
  224          timestamp=freshness.last_update if freshness is not None and freshness.received else None,
  225          source=source, origin=origin, reason=reason, devices=list(devices), values=values,
  226      )
  227  
  228  
  229  def placeholder_perception(robot_id: RobotId, capability: CapabilitySupport, reasons: dict[str, str],
  230                             devices: Iterable[str] = (), detail: str = "", state: Optional[SensorState] = None) -> PerceptionSnapshot:
  231      """No perception source: every section says why (unsupported / pending / not reported)."""
  232      state = state or {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING}.get(
  233          capability, SensorState.NOT_REPORTED
  234      )
  235      cams = list(devices)
  236      return PerceptionSnapshot(
  237          robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=SensorOrigin.NONE,
  238          detail=detail,
  239          **{key: section(key, state, reason=reasons.get(key, detail), devices=cams if key == "camera" else ()) for key in SECTION_MODELS},
  240      )
  241  
  242  
  243  def perception_snapshot(robot_id: RobotId, capability: CapabilitySupport, source: PerceptionSource, now_mono: Optional[float] = None,
  244                          devices: Iterable[str] = ()) -> PerceptionSnapshot:
  245      """The common snapshot from a source's latest frame."""
  246      if source.robot_id != robot_id:
  247          raise ValueError(f"perception source of {source.robot_id} attached to {robot_id}")
  248      now_mono = time.monotonic() if now_mono is None else now_mono
  249      frame = source.latest()
  250      fresh = frame_freshness(frame, source.stale_after_ms, now_mono)
  251      origin = source.origin
  252      state = state_from(fresh)
  253      parsed: dict[str, Any] = {}
  254      error: Optional[str] = None
  255      if frame is not None:
  256          try:
  257              parsed = parse_frame(frame.raw)
  258          except MalformedFrame as exc:
  259              state, error = SensorState.ERROR, f"Malformed frame metadata: {exc}"
  260      reason = error or {
  261          SensorState.NO_DATA: f"Nothing received on {source.name}",
  262          SensorState.STALE: f"{source.name}: last frame {fresh.age_ms} ms ago (stale after {fresh.stale_after_ms} ms)",
  263      }.get(state, "")
  264      cams = list(devices)
  265      sections = {}
  266      for key in SECTION_MODELS:
  267          if key != "camera" and key not in source.provides:
  268              sections[key] = section(key, SensorState.NOT_REPORTED, reason=f"{source.name} does not publish {SECTION_LABELS[key].lower()}")
  269              continue
  270          sections[key] = section(key, state, values=parsed.get(key), freshness=fresh, source=source.name, origin=origin, reason=reason,
  271                                  devices=cams if key == "camera" else ())
  272      return PerceptionSnapshot(
  273          robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=origin,
  274          detail=f"{'Mock perception fixture' if origin == SensorOrigin.MOCK else 'Perception outputs'} from {source.name}",
  275          sources=[SensorSource(key="perception", name=source.name, state=state, freshness=fresh, error=error)],
  276          **sections,
  277      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral perception normalization (Stage 25). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | A robot's perception outputs reach the dashboard through a ``PerceptionSource`` | Statement / continuation | Contributes A robot's perception outputs reach the dashboard through a ``PerceptionSource`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | (published by the robot's own application; tests inject deterministic | Statement / continuation | Contributes (published by the robot's own application; tests inject deterministic to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | fixtures). ``perception_snapshot()`` validates the latest frame's metadata and | Statement / continuation | Contributes fixtures). ``perception_snapshot()`` validates the latest frame's metadata and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | builds the common ``PerceptionSnapshot``; nothing here knows a robot, a | Statement / continuation | Contributes builds the common ``PerceptionSnapshot``; nothing here knows a robot, a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | detector or a transport. | Statement / continuation | Contributes detector or a transport. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | Frame contract (one JSON object per frame; every key except ``camera`` optional): | Statement / continuation | Contributes Frame contract (one JSON object per frame; every key except ``camera`` optional): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | camera            str     camera the frame comes from | Statement / continuation | Contributes camera str camera the frame comes from to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | sequence          int     frame counter | Statement / continuation | Contributes sequence int frame counter to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | stamp_ms          number  capture time, epoch milliseconds | Statement / continuation | Contributes stamp_ms number capture time, epoch milliseconds to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | width, height     int     image size in pixels | Statement / continuation | Contributes width, height int image size in pixels to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | encoding          str     e.g. "rgb8" | Statement / continuation | Contributes encoding str e.g. "rgb8" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | detections        list    {label, confidence 0..1, bbox {x, y, width, height, unit px\|normalized}, | Statement / continuation | Contributes detections list {label, confidence 0..1, bbox {x, y, width, height, unit px\|normalized}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | track_id, camera, ...detector-specific keys → extensions} | Statement / continuation | Contributes track_id, camera, ...detector-specific keys → extensions} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | depth             object  {camera, width, height, min_range_m, max_range_m}; null = missing | Statement / continuation | Contributes depth object {camera, width, height, min_range_m, max_range_m}; null = missing to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | segmentation      object  {classes: [str], width, height} | Statement / continuation | Contributes segmentation object {classes: [str], width, height} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | point_cloud       object  {points: int, frame: str} | Statement / continuation | Contributes point_cloud object {points: int, frame: str} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | tracked_objects   list    {track_id, label, confidence, last_seen} | Statement / continuation | Contributes tracked_objects list {track_id, label, confidence, last_seen} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | A frame that breaks this contract is refused whole (ERROR, reason given): | Statement / continuation | Contributes A frame that breaks this contract is refused whole (ERROR, reason given): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | nothing from it is shown. Freshness uses the source's own ``stale_after_ms`` | Statement / continuation | Contributes nothing from it is shown. Freshness uses the source's own ``stale_after_ms`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | with the Stage 11 rule (age &gt; threshold = stale). | Statement / continuation | Contributes with the Stage 11 rule (age &gt; threshold = stale). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from typing import Any, Iterable, Optional, Protocol | Python import | from typing import Any, Iterable, Optional, Protocol | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | from app.models.perception import ( | Python import | from app.models.perception import SECTION_LABELS, SECTION_MODELS, BoundingBox, CameraFrame, DepthInfo, Detection, DetectionValues, PerceptionSection, PerceptionSnapshot, Poin… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | SECTION_LABELS, | Statement / continuation | Contributes SECTION_LABELS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | SECTION_MODELS, | Statement / continuation | Contributes SECTION_MODELS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | BoundingBox, | Statement / continuation | Contributes BoundingBox, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | CameraFrame, | Statement / continuation | Contributes CameraFrame, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | DepthInfo, | Statement / continuation | Contributes DepthInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | Detection, | Statement / continuation | Contributes Detection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | DetectionValues, | Statement / continuation | Contributes DetectionValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | PerceptionSection, | Statement / continuation | Contributes PerceptionSection, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | PerceptionSnapshot, | Statement / continuation | Contributes PerceptionSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | PointCloudInfo, | Statement / continuation | Contributes PointCloudInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | SegmentationInfo, | Statement / continuation | Contributes SegmentationInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | TrackedObject, | Statement / continuation | Contributes TrackedObject, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | TrackedValues, | Statement / continuation | Contributes TrackedValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | from app.models.robots import CapabilitySupport, RobotId | Python import | from app.models.robots import CapabilitySupport, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 50 | from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorSource, SensorState | Python import | from app.models.sensors import AVAILABLE_STATES, UNSUPPORTED_STATES, SensorOrigin, SensorSource, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 51 | from app.models.status import Freshness | Python import | from app.models.status import Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 52 | from app.robots.sensors import number, state_from | Python import | from app.robots.sensors import number, state_from | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 56 | class PerceptionFrame: | Class definition | Binds PerceptionFrame with bases object. | Class body is evaluated when the definition is reached. | PerceptionFrame |
| 57 | raw: Any | Assignment / annotation | Updates raw from (annotation only). | Evaluated in PerceptionFrame; state changes may affect later calls. | raw |
| 58 | received_mono: float | Assignment / annotation | Updates received_mono from (annotation only). | Evaluated in PerceptionFrame; state changes may affect later calls. | received_mono |
| 59 | received_wall_ms: float | Assignment / annotation | Updates received_wall_ms from (annotation only). | Evaluated in PerceptionFrame; state changes may affect later calls. | received_wall_ms |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | class PerceptionSource(Protocol): | Class definition | Binds PerceptionSource with bases Protocol. | Class body is evaluated when the definition is reached. | PerceptionSource |
| 63 | robot_id: str | Assignment / annotation | Updates robot_id from (annotation only). | Evaluated in PerceptionSource; state changes may affect later calls. | robot_id |
| 64 | # Where the frames come from (topic / stream name). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | name: str | Assignment / annotation | Updates name from (annotation only). | Evaluated in PerceptionSource; state changes may affect later calls. | name |
| 66 | origin: SensorOrigin | Assignment / annotation | Updates origin from (annotation only). | Evaluated in PerceptionSource; state changes may affect later calls. | origin |
| 67 | stale_after_ms: int | Assignment / annotation | Updates stale_after_ms from (annotation only). | Evaluated in PerceptionSource; state changes may affect later calls. | stale_after_ms |
| 68 | # Sections this source publishes; the others are NOT_REPORTED. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | provides: frozenset[str] | Assignment / annotation | Updates provides from (annotation only). | Evaluated in PerceptionSource; state changes may affect later calls. | provides |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | def latest(self) -&gt; Optional[PerceptionFrame]: ... | Function definition | Binds latest with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | latest |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | class MalformedFrame(ValueError): | Class definition | Binds MalformedFrame with bases ValueError. | Class body is evaluated when the definition is reached. | MalformedFrame |
| 75 | """The frame breaks the perception frame contract; nothing from it is shown.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | def _int(value: Any, name: str, required: bool = False) -&gt; Optional[int]: | Function definition | Binds _int with arguments value: Any, name: str, required: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | _int |
| 79 | if value is None and not required: | Conditional | Checks value is None and (not required). | Only the matching branch executes in _int. | Branch body |
| 80 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 81 | if isinstance(value, bool) or not isinstance(value, int) or value &lt; 0: | Conditional | Checks isinstance(value, bool) or not isinstance(value, int) or value &lt; 0. | Only the matching branch executes in _int. | Branch body |
| 82 | raise MalformedFrame(f"{name} must be a non-negative integer, got {value!r}") | Exception | Raises MalformedFrame(f'{name} must be a non-negative integer, got {value!r}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 83 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def _float(value: Any, name: str) -&gt; Optional[float]: | Function definition | Binds _float with arguments value: Any, name: str . | Defines the callable during module or class initialization; body runs on invocation. | _float |
| 87 | if value is None: | Conditional | Checks value is None. | Only the matching branch executes in _float. | Branch body |
| 88 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 89 | n = number(value) | Assignment / annotation | Updates n from number(value). | Evaluated in _float; state changes may affect later calls. | n |
| 90 | if n is None: | Conditional | Checks n is None. | Only the matching branch executes in _float. | Branch body |
| 91 | raise MalformedFrame(f"{name} must be a finite number, got {value!r}") | Exception | Raises MalformedFrame(f'{name} must be a finite number, got {value!r}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 92 | return n | Return | Exits with n. | Control and any result return to the caller. | Caller |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def _str(value: Any, name: str, required: bool = False) -&gt; Optional[str]: | Function definition | Binds _str with arguments value: Any, name: str, required: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | _str |
| 96 | if value is None and not required: | Conditional | Checks value is None and (not required). | Only the matching branch executes in _str. | Branch body |
| 97 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 98 | if not isinstance(value, str) or not value.strip(): | Conditional | Checks not isinstance(value, str) or not value.strip(). | Only the matching branch executes in _str. | Branch body |
| 99 | raise MalformedFrame(f"{name} must be a non-empty string, got {value!r}") | Exception | Raises MalformedFrame(f'{name} must be a non-empty string, got {value!r}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 100 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | def _confidence(value: Any, name: str) -&gt; Optional[float]: | Function definition | Binds _confidence with arguments value: Any, name: str . | Defines the callable during module or class initialization; body runs on invocation. | _confidence |
| 104 | c = _float(value, name) | Assignment / annotation | Updates c from _float(value, name). | Evaluated in _confidence; state changes may affect later calls. | c |
| 105 | if c is not None and not 0.0 &lt;= c &lt;= 1.0: | Conditional | Checks c is not None and (not 0.0 &lt;= c &lt;= 1.0). | Only the matching branch executes in _confidence. | Branch body |
| 106 | raise MalformedFrame(f"{name} must be within 0..1, got {c}") | Exception | Raises MalformedFrame(f'{name} must be within 0..1, got {c}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 107 | return c | Return | Exits with c. | Control and any result return to the caller. | Caller |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def _object(value: Any, name: str) -&gt; dict[str, Any]: | Function definition | Binds _object with arguments value: Any, name: str . | Defines the callable during module or class initialization; body runs on invocation. | _object |
| 111 | if not isinstance(value, dict): | Conditional | Checks not isinstance(value, dict). | Only the matching branch executes in _object. | Branch body |
| 112 | raise MalformedFrame(f"{name} must be an object") | Exception | Raises MalformedFrame(f'{name} must be an object'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 113 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | def _list(value: Any, name: str) -&gt; list[Any]: | Function definition | Binds _list with arguments value: Any, name: str . | Defines the callable during module or class initialization; body runs on invocation. | _list |
| 117 | if not isinstance(value, list): | Conditional | Checks not isinstance(value, list). | Only the matching branch executes in _list. | Branch body |
| 118 | raise MalformedFrame(f"{name} must be a list") | Exception | Raises MalformedFrame(f'{name} must be a list'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 119 | return value | Return | Exits with value. | Control and any result return to the caller. | Caller |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | _DETECTION_KEYS = {"label", "confidence", "bbox", "track_id", "camera"} | Assignment / annotation | Updates _DETECTION_KEYS from {'label', 'confidence', 'bbox', 'track_id', 'camera'}. | Evaluated in module / file scope; state changes may affect later calls. | _DETECTION_KEYS |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | def _detection(item: Any, i: int, camera: str, stamp: Optional[float]) -&gt; Detection: | Function definition | Binds _detection with arguments item: Any, i: int, camera: str, stamp: Optional[float] . | Defines the callable during module or class initialization; body runs on invocation. | _detection |
| 126 | d = _object(item, f"detections[{i}]") | Assignment / annotation | Updates d from _object(item, f'detections[{i}]'). | Evaluated in _detection; state changes may affect later calls. | d |
| 127 | bbox = None | Assignment / annotation | Updates bbox from None. | Evaluated in _detection; state changes may affect later calls. | bbox |
| 128 | if d.get("bbox") is not None: | Conditional | Checks d.get('bbox') is not None. | Only the matching branch executes in _detection. | Branch body |
| 129 | b = _object(d["bbox"], f"detections[{i}].bbox") | Assignment / annotation | Updates b from _object(d['bbox'], f'detections[{i}].bbox'). | Evaluated in _detection; state changes may affect later calls. | b |
| 130 | values = {k: _float(b.get(k), f"detections[{i}].bbox.{k}") for k in ("x", "y", "width", "height")} | Assignment / annotation | Updates values from {k: _float(b.get(k), f'detections[{i}].bbox.{k}') for k in ('x', 'y', 'width', 'height')}. | Evaluated in _detection; state changes may affect later calls. | values |
| 131 | if any(v is None for v in values.values()) or values["width"] &lt; 0 or values["height"] &lt; 0:  # type: ignore[operator] | Conditional | Checks any((v is None for v in values.values())) or values['width'] &lt; 0 or values['height'] &lt; 0. | Only the matching branch executes in _detection. | Branch body |
| 132 | raise MalformedFrame(f"detections[{i}].bbox needs x, y and a non-negative width and height") | Exception | Raises MalformedFrame(f'detections[{i}].bbox needs x, y and a non-negative width and height'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 133 | unit = b.get("unit", "px") | Assignment / annotation | Updates unit from b.get('unit', 'px'). | Evaluated in _detection; state changes may affect later calls. | unit |
| 134 | if unit not in ("px", "normalized"): | Conditional | Checks unit not in ('px', 'normalized'). | Only the matching branch executes in _detection. | Branch body |
| 135 | raise MalformedFrame(f"detections[{i}].bbox.unit must be px or normalized") | Exception | Raises MalformedFrame(f'detections[{i}].bbox.unit must be px or normalized'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 136 | bbox = BoundingBox(unit=unit, **values)  # type: ignore[arg-type] | Assignment / annotation | Updates bbox from BoundingBox(unit=unit, **values). | Evaluated in _detection; state changes may affect later calls. | bbox |
| 137 | track = d.get("track_id") | Assignment / annotation | Updates track from d.get('track_id'). | Evaluated in _detection; state changes may affect later calls. | track |
| 138 | if track is not None and (isinstance(track, bool) or not isinstance(track, (str, int))): | Conditional | Checks track is not None and (isinstance(track, bool) or not isinstance(track, (str, int))). | Only the matching branch executes in _detection. | Branch body |
| 139 | raise MalformedFrame(f"detections[{i}].track_id must be a string or integer") | Exception | Raises MalformedFrame(f'detections[{i}].track_id must be a string or integer'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 140 | return Detection( | Return | Exits with Detection(label=_str(d.get('label'), f'detections[{i}].label', required=True), confidence=_confidence(d.get('confidence'), f'detections[{i}].con…. | Control and any result return to the caller. | Caller |
| 141 | label=_str(d.get("label"), f"detections[{i}].label", required=True),  # type: ignore[arg-type] | Function or method call | Applies _str to d.get('label'), f'detections[{i}].label'. | Runs when _detection reaches the expression. | _str |
| 142 | confidence=_confidence(d.get("confidence"), f"detections[{i}].confidence"), | Function or method call | Applies _confidence to d.get('confidence'), f'detections[{i}].confidence'. | Runs when _detection reaches the expression. | _confidence |
| 143 | bbox=bbox, | Statement / continuation | Contributes bbox=bbox, to the surrounding expression, declaration or configuration. | Interpreted in _detection; effects depend on adjacent lines. | Enclosing construct |
| 144 | track_id=str(track) if track is not None else None, | Function or method call | Applies str to track. | Runs when _detection reaches the expression. | str |
| 145 | timestamp=stamp, | Statement / continuation | Contributes timestamp=stamp, to the surrounding expression, declaration or configuration. | Interpreted in _detection; effects depend on adjacent lines. | Enclosing construct |
| 146 | source_camera=_str(d.get("camera"), f"detections[{i}].camera") or camera, | Function or method call | Applies _str to d.get('camera'), f'detections[{i}].camera'. | Runs when _detection reaches the expression. | _str |
| 147 | extensions={k: v for k, v in d.items() if k not in _DETECTION_KEYS}, | Function or method call | Applies d.items to the configured arguments. | Runs when _detection reaches the expression. | d.items |
| 148 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | def parse_frame(raw: Any) -&gt; dict[str, Any]: | Function definition | Binds parse_frame with arguments raw: Any . | Defines the callable during module or class initialization; body runs on invocation. | parse_frame |
| 152 | """Section values of one frame (None = the frame carries none); raises MalformedFrame.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 153 | frame = _object(raw, "frame") | Assignment / annotation | Updates frame from _object(raw, 'frame'). | Evaluated in parse_frame; state changes may affect later calls. | frame |
| 154 | camera = _str(frame.get("camera"), "camera", required=True) | Assignment / annotation | Updates camera from _str(frame.get('camera'), 'camera', required=True). | Evaluated in parse_frame; state changes may affect later calls. | camera |
| 155 | assert camera is not None | Assertion | Checks camera is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 156 | stamp = _float(frame.get("stamp_ms"), "stamp_ms") | Assignment / annotation | Updates stamp from _float(frame.get('stamp_ms'), 'stamp_ms'). | Evaluated in parse_frame; state changes may affect later calls. | stamp |
| 157 | out: dict[str, Any] = { | Assignment / annotation | Updates out from {'camera': CameraFrame(camera=camera, sequence=_int(frame.get('sequence'), 'sequence'), width=_int(frame.get('width'), 'width'), height=_int(frame.get('height'…. | Evaluated in parse_frame; state changes may affect later calls. | out |
| 158 | "camera": CameraFrame( | Function or method call | Applies CameraFrame to the configured arguments. | Runs when parse_frame reaches the expression. | CameraFrame |
| 159 | camera=camera, | Statement / continuation | Contributes camera=camera, to the surrounding expression, declaration or configuration. | Interpreted in parse_frame; effects depend on adjacent lines. | Enclosing construct |
| 160 | sequence=_int(frame.get("sequence"), "sequence"), | Function or method call | Applies _int to frame.get('sequence'), 'sequence'. | Runs when parse_frame reaches the expression. | _int |
| 161 | width=_int(frame.get("width"), "width"), | Function or method call | Applies _int to frame.get('width'), 'width'. | Runs when parse_frame reaches the expression. | _int |
| 162 | height=_int(frame.get("height"), "height"), | Function or method call | Applies _int to frame.get('height'), 'height'. | Runs when parse_frame reaches the expression. | _int |
| 163 | encoding=_str(frame.get("encoding"), "encoding"), | Function or method call | Applies _str to frame.get('encoding'), 'encoding'. | Runs when parse_frame reaches the expression. | _str |
| 164 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | if "detections" in frame: | Conditional | Checks 'detections' in frame. | Only the matching branch executes in parse_frame. | Branch body |
| 167 | items = _list(frame["detections"], "detections") | Assignment / annotation | Updates items from _list(frame['detections'], 'detections'). | Evaluated in parse_frame; state changes may affect later calls. | items |
| 168 | out["detections"] = DetectionValues( | Assignment / annotation | Updates out['detections'] from DetectionValues(detections=[_detection(item, i, camera, stamp) for i, item in enumerate(items)], frame_sequence=out['camera'].sequence). | Evaluated in parse_frame; state changes may affect later calls. | out['detections'] |
| 169 | detections=[_detection(item, i, camera, stamp) for i, item in enumerate(items)], | Function or method call | Applies _detection to item, i, camera, stamp. | Runs when parse_frame reaches the expression. | _detection |
| 170 | frame_sequence=out["camera"].sequence, | Statement / continuation | Contributes frame_sequence=out["camera"].sequence, to the surrounding expression, declaration or configuration. | Interpreted in parse_frame; effects depend on adjacent lines. | Enclosing construct |
| 171 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | if frame.get("depth") is not None: | Conditional | Checks frame.get('depth') is not None. | Only the matching branch executes in parse_frame. | Branch body |
| 173 | d = _object(frame["depth"], "depth") | Assignment / annotation | Updates d from _object(frame['depth'], 'depth'). | Evaluated in parse_frame; state changes may affect later calls. | d |
| 174 | lo, hi = _float(d.get("min_range_m"), "depth.min_range_m"), _float(d.get("max_range_m"), "depth.max_range_m") | Assignment / annotation | Updates (lo, hi) from (_float(d.get('min_range_m'), 'depth.min_range_m'), _float(d.get('max_range_m'), 'depth.max_range_m')). | Evaluated in parse_frame; state changes may affect later calls. | (lo, hi) |
| 175 | if lo is not None and hi is not None and lo &gt; hi: | Conditional | Checks lo is not None and hi is not None and (lo &gt; hi). | Only the matching branch executes in parse_frame. | Branch body |
| 176 | raise MalformedFrame("depth.min_range_m is above depth.max_range_m") | Exception | Raises MalformedFrame('depth.min_range_m is above depth.max_range_m'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 177 | out["depth"] = DepthInfo( | Assignment / annotation | Updates out['depth'] from DepthInfo(camera=_str(d.get('camera'), 'depth.camera'), width=_int(d.get('width'), 'depth.width'), height=_int(d.get('height'), 'depth.height'), min_range_m=lo…. | Evaluated in parse_frame; state changes may affect later calls. | out['depth'] |
| 178 | camera=_str(d.get("camera"), "depth.camera"), width=_int(d.get("width"), "depth.width"), | Function or method call | Applies _str to d.get('camera'), 'depth.camera'. | Runs when parse_frame reaches the expression. | _str |
| 179 | height=_int(d.get("height"), "depth.height"), min_range_m=lo, max_range_m=hi, | Function or method call | Applies _int to d.get('height'), 'depth.height'. | Runs when parse_frame reaches the expression. | _int |
| 180 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | if frame.get("segmentation") is not None: | Conditional | Checks frame.get('segmentation') is not None. | Only the matching branch executes in parse_frame. | Branch body |
| 182 | s = _object(frame["segmentation"], "segmentation") | Assignment / annotation | Updates s from _object(frame['segmentation'], 'segmentation'). | Evaluated in parse_frame; state changes may affect later calls. | s |
| 183 | classes = [_str(c, "segmentation.classes[]", required=True) for c in _list(s.get("classes", []), "segmentation.classes")] | Assignment / annotation | Updates classes from [_str(c, 'segmentation.classes[]', required=True) for c in _list(s.get('classes', []), 'segmentation.classes')]. | Evaluated in parse_frame; state changes may affect later calls. | classes |
| 184 | out["segmentation"] = SegmentationInfo( | Assignment / annotation | Updates out['segmentation'] from SegmentationInfo(classes=classes, width=_int(s.get('width'), 'segmentation.width'), height=_int(s.get('height'), 'segmentation.height')). | Evaluated in parse_frame; state changes may affect later calls. | out['segmentation'] |
| 185 | classes=classes, width=_int(s.get("width"), "segmentation.width"), height=_int(s.get("height"), "segmentation.height")  # type: ignore[arg-type] | Function or method call | Applies _int to s.get('width'), 'segmentation.width'. | Runs when parse_frame reaches the expression. | _int |
| 186 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | if frame.get("point_cloud") is not None: | Conditional | Checks frame.get('point_cloud') is not None. | Only the matching branch executes in parse_frame. | Branch body |
| 188 | pc = _object(frame["point_cloud"], "point_cloud") | Assignment / annotation | Updates pc from _object(frame['point_cloud'], 'point_cloud'). | Evaluated in parse_frame; state changes may affect later calls. | pc |
| 189 | out["point_cloud"] = PointCloudInfo(points=_int(pc.get("points"), "point_cloud.points"), frame=_str(pc.get("frame"), "point_cloud.frame")) | Assignment / annotation | Updates out['point_cloud'] from PointCloudInfo(points=_int(pc.get('points'), 'point_cloud.points'), frame=_str(pc.get('frame'), 'point_cloud.frame')). | Evaluated in parse_frame; state changes may affect later calls. | out['point_cloud'] |
| 190 | if "tracked_objects" in frame: | Conditional | Checks 'tracked_objects' in frame. | Only the matching branch executes in parse_frame. | Branch body |
| 191 | objects = [] | Assignment / annotation | Updates objects from []. | Evaluated in parse_frame; state changes may affect later calls. | objects |
| 192 | for i, item in enumerate(_list(frame["tracked_objects"], "tracked_objects")): | Iteration | Binds (i, item) for members of enumerate(_list(frame['tracked_objects'], 'tracked_objects')). | Repeats the enclosed operations in parse_frame. | Loop body |
| 193 | o = _object(item, f"tracked_objects[{i}]") | Assignment / annotation | Updates o from _object(item, f'tracked_objects[{i}]'). | Evaluated in parse_frame; state changes may affect later calls. | o |
| 194 | track = o.get("track_id") | Assignment / annotation | Updates track from o.get('track_id'). | Evaluated in parse_frame; state changes may affect later calls. | track |
| 195 | if track is None or isinstance(track, bool) or not isinstance(track, (str, int)): | Conditional | Checks track is None or isinstance(track, bool) or (not isinstance(track, (str, int))). | Only the matching branch executes in parse_frame. | Branch body |
| 196 | raise MalformedFrame(f"tracked_objects[{i}].track_id is required") | Exception | Raises MalformedFrame(f'tracked_objects[{i}].track_id is required'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 197 | objects.append(TrackedObject( | Function or method call | Applies objects.append to TrackedObject(track_id=str(track), label=_str(o.get('label'), f'tracked_objects[{i}].label', required=True), confidence=_confidence(o.get('confi…. | Runs when parse_frame reaches the expression. | objects.append |
| 198 | track_id=str(track), label=_str(o.get("label"), f"tracked_objects[{i}].label", required=True),  # type: ignore[arg-type] | Function or method call | Applies str to track. | Runs when parse_frame reaches the expression. | str |
| 199 | confidence=_confidence(o.get("confidence"), f"tracked_objects[{i}].confidence"), | Function or method call | Applies _confidence to o.get('confidence'), f'tracked_objects[{i}].confidence'. | Runs when parse_frame reaches the expression. | _confidence |
| 200 | last_seen=_float(o.get("last_seen"), f"tracked_objects[{i}].last_seen"), | Function or method call | Applies _float to o.get('last_seen'), f'tracked_objects[{i}].last_seen'. | Runs when parse_frame reaches the expression. | _float |
| 201 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in parse_frame; effects depend on adjacent lines. | Enclosing construct |
| 202 | out["tracked_objects"] = TrackedValues(objects=objects) | Assignment / annotation | Updates out['tracked_objects'] from TrackedValues(objects=objects). | Evaluated in parse_frame; state changes may affect later calls. | out['tracked_objects'] |
| 203 | return out | Return | Exits with out. | Control and any result return to the caller. | Caller |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | def frame_freshness(frame: Optional[PerceptionFrame], stale_after_ms: int, now_mono: float) -&gt; Freshness: | Function definition | Binds frame_freshness with arguments frame: Optional[PerceptionFrame], stale_after_ms: int, now_mono: float . | Defines the callable during module or class initialization; body runs on invocation. | frame_freshness |
| 207 | """The Stage 11 freshness rule for one perception source.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 208 | if frame is None: | Conditional | Checks frame is None. | Only the matching branch executes in frame_freshness. | Branch body |
| 209 | return Freshness(received=False, stale=True, stale_after_ms=stale_after_ms) | Return | Exits with Freshness(received=False, stale=True, stale_after_ms=stale_after_ms). | Control and any result return to the caller. | Caller |
| 210 | age_ms = max(0, int((now_mono - frame.received_mono) * 1000)) | Assignment / annotation | Updates age_ms from max(0, int((now_mono - frame.received_mono) * 1000)). | Evaluated in frame_freshness; state changes may affect later calls. | age_ms |
| 211 | return Freshness(received=True, last_update=frame.received_wall_ms, age_ms=age_ms, stale=age_ms &gt; stale_after_ms, | Return | Exits with Freshness(received=True, last_update=frame.received_wall_ms, age_ms=age_ms, stale=age_ms &gt; stale_after_ms, stale_after_ms=stale_after_ms). | Control and any result return to the caller. | Caller |
| 212 | stale_after_ms=stale_after_ms) | Statement / continuation | Contributes stale_after_ms=stale_after_ms) to the surrounding expression, declaration or configuration. | Interpreted in frame_freshness; effects depend on adjacent lines. | Enclosing construct |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | def section(key: str, state: SensorState, *, values: Any = None, freshness: Optional[Freshness] = None, source: Optional[str] = None, | Function definition | Binds section with arguments key: str, state: SensorState, *, values: Any=None, freshness: Optional[Freshness]=None, source: Optional[str]=None, origin: Senso… . | Defines the callable during module or class initialization; body runs on invocation. | section |
| 216 | origin: SensorOrigin = SensorOrigin.NONE, reason: str = "", devices: Iterable[str] = ()) -&gt; PerceptionSection: | Statement / continuation | Contributes origin: SensorOrigin = SensorOrigin.NONE, reason: str = "", devices: Iterable[str] = ()) -&gt; PerceptionSection: to the surrounding expression, declaration or configuration. | Interpreted in section; effects depend on adjacent lines. | Enclosing construct |
| 217 | if state in AVAILABLE_STATES and values is None: | Conditional | Checks state in AVAILABLE_STATES and values is None. | Only the matching branch executes in section. | Branch body |
| 218 | state, reason = SensorState.NO_DATA, reason or f"The frame carries no {SECTION_LABELS[key].lower()}" | Assignment / annotation | Updates (state, reason) from (SensorState.NO_DATA, reason or f'The frame carries no {SECTION_LABELS[key].lower()}'). | Evaluated in section; state changes may affect later calls. | (state, reason) |
| 219 | if state not in AVAILABLE_STATES: | Conditional | Checks state not in AVAILABLE_STATES. | Only the matching branch executes in section. | Branch body |
| 220 | values = None | Assignment / annotation | Updates values from None. | Evaluated in section; state changes may affect later calls. | values |
| 221 | return SECTION_MODELS[key]( | Return | Exits with SECTION_MODELS[key](key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None, state=state, fr…. | Control and any result return to the caller. | Caller |
| 222 | key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None, | Statement / continuation | Contributes key=key, label=SECTION_LABELS[key], supported=state not in UNSUPPORTED_STATES, available=values is not None, to the surrounding expression, declaration or configuration. | Interpreted in section; effects depend on adjacent lines. | Enclosing construct |
| 223 | state=state, freshness=freshness, | Statement / continuation | Contributes state=state, freshness=freshness, to the surrounding expression, declaration or configuration. | Interpreted in section; effects depend on adjacent lines. | Enclosing construct |
| 224 | timestamp=freshness.last_update if freshness is not None and freshness.received else None, | Statement / continuation | Contributes timestamp=freshness.last_update if freshness is not None and freshness.received else None, to the surrounding expression, declaration or configuration. | Interpreted in section; effects depend on adjacent lines. | Enclosing construct |
| 225 | source=source, origin=origin, reason=reason, devices=list(devices), values=values, | Function or method call | Applies list to devices. | Runs when section reaches the expression. | list |
| 226 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | def placeholder_perception(robot_id: RobotId, capability: CapabilitySupport, reasons: dict[str, str], | Function definition | Binds placeholder_perception with arguments robot_id: RobotId, capability: CapabilitySupport, reasons: dict[str, str], devices: Iterable[str]=(), detail: str='', state: Opti… . | Defines the callable during module or class initialization; body runs on invocation. | placeholder_perception |
| 230 | devices: Iterable[str] = (), detail: str = "", state: Optional[SensorState] = None) -&gt; PerceptionSnapshot: | Statement / continuation | Contributes devices: Iterable[str] = (), detail: str = "", state: Optional[SensorState] = None) -&gt; PerceptionSnapshot: to the surrounding expression, declaration or configuration. | Interpreted in placeholder_perception; effects depend on adjacent lines. | Enclosing construct |
| 231 | """No perception source: every section says why (unsupported / pending / not reported).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 232 | state = state or {"unsupported": SensorState.UNSUPPORTED, "integration_pending": SensorState.INTEGRATION_PENDING}.get( | Assignment / annotation | Updates state from state or {'unsupported': SensorState.UNSUPPORTED, 'integration_pending': SensorState.INTEGRATION_PENDING}.get(capability, SensorState.NOT_REPORTED). | Evaluated in placeholder_perception; state changes may affect later calls. | state |
| 233 | capability, SensorState.NOT_REPORTED | Statement / continuation | Contributes capability, SensorState.NOT_REPORTED to the surrounding expression, declaration or configuration. | Interpreted in placeholder_perception; effects depend on adjacent lines. | Enclosing construct |
| 234 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 | cams = list(devices) | Assignment / annotation | Updates cams from list(devices). | Evaluated in placeholder_perception; state changes may affect later calls. | cams |
| 236 | return PerceptionSnapshot( | Return | Exits with PerceptionSnapshot(robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=SensorOrigin.NONE, detail=detail, **{key: …. | Control and any result return to the caller. | Caller |
| 237 | robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=SensorOrigin.NONE, | Function or method call | Applies time.time to the configured arguments. | Runs when placeholder_perception reaches the expression. | time.time |
| 238 | detail=detail, | Statement / continuation | Contributes detail=detail, to the surrounding expression, declaration or configuration. | Interpreted in placeholder_perception; effects depend on adjacent lines. | Enclosing construct |
| 239 | **{key: section(key, state, reason=reasons.get(key, detail), devices=cams if key == "camera" else ()) for key in SECTION_MODELS}, | Function or method call | Applies section to key, state. | Runs when placeholder_perception reaches the expression. | section |
| 240 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | def perception_snapshot(robot_id: RobotId, capability: CapabilitySupport, source: PerceptionSource, now_mono: Optional[float] = None, | Function definition | Binds perception_snapshot with arguments robot_id: RobotId, capability: CapabilitySupport, source: PerceptionSource, now_mono: Optional[float]=None, devices: Iterable[str… . | Defines the callable during module or class initialization; body runs on invocation. | perception_snapshot |
| 244 | devices: Iterable[str] = ()) -&gt; PerceptionSnapshot: | Statement / continuation | Contributes devices: Iterable[str] = ()) -&gt; PerceptionSnapshot: to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 245 | """The common snapshot from a source's latest frame.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 246 | if source.robot_id != robot_id: | Conditional | Checks source.robot_id != robot_id. | Only the matching branch executes in perception_snapshot. | Branch body |
| 247 | raise ValueError(f"perception source of {source.robot_id} attached to {robot_id}") | Exception | Raises ValueError(f'perception source of {source.robot_id} attached to {robot_id}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 248 | now_mono = time.monotonic() if now_mono is None else now_mono | Assignment / annotation | Updates now_mono from time.monotonic() if now_mono is None else now_mono. | Evaluated in perception_snapshot; state changes may affect later calls. | now_mono |
| 249 | frame = source.latest() | Assignment / annotation | Updates frame from source.latest(). | Evaluated in perception_snapshot; state changes may affect later calls. | frame |
| 250 | fresh = frame_freshness(frame, source.stale_after_ms, now_mono) | Assignment / annotation | Updates fresh from frame_freshness(frame, source.stale_after_ms, now_mono). | Evaluated in perception_snapshot; state changes may affect later calls. | fresh |
| 251 | origin = source.origin | Assignment / annotation | Updates origin from source.origin. | Evaluated in perception_snapshot; state changes may affect later calls. | origin |
| 252 | state = state_from(fresh) | Assignment / annotation | Updates state from state_from(fresh). | Evaluated in perception_snapshot; state changes may affect later calls. | state |
| 253 | parsed: dict[str, Any] = {} | Assignment / annotation | Updates parsed from {}. | Evaluated in perception_snapshot; state changes may affect later calls. | parsed |
| 254 | error: Optional[str] = None | Assignment / annotation | Updates error from None. | Evaluated in perception_snapshot; state changes may affect later calls. | error |
| 255 | if frame is not None: | Conditional | Checks frame is not None. | Only the matching branch executes in perception_snapshot. | Branch body |
| 256 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 257 | parsed = parse_frame(frame.raw) | Assignment / annotation | Updates parsed from parse_frame(frame.raw). | Evaluated in perception_snapshot; state changes may affect later calls. | parsed |
| 258 | except MalformedFrame as exc: | Statement / continuation | Contributes except MalformedFrame as exc: to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 259 | state, error = SensorState.ERROR, f"Malformed frame metadata: {exc}" | Assignment / annotation | Updates (state, error) from (SensorState.ERROR, f'Malformed frame metadata: {exc}'). | Evaluated in perception_snapshot; state changes may affect later calls. | (state, error) |
| 260 | reason = error or { | Assignment / annotation | Updates reason from error or {SensorState.NO_DATA: f'Nothing received on {source.name}', SensorState.STALE: f'{source.name}: last frame {fresh.age_ms} ms ago (stale after {fresh.s…. | Evaluated in perception_snapshot; state changes may affect later calls. | reason |
| 261 | SensorState.NO_DATA: f"Nothing received on {source.name}", | Statement / continuation | Contributes SensorState.NO_DATA: f"Nothing received on {source.name}", to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 262 | SensorState.STALE: f"{source.name}: last frame {fresh.age_ms} ms ago (stale after {fresh.stale_after_ms} ms)", | Statement / continuation | Contributes SensorState.STALE: f"{source.name}: last frame {fresh.age_ms} ms ago (stale after {fresh.stale_after_ms} ms)", to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 263 | }.get(state, "") | Statement / continuation | Contributes }.get(state, "") to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 264 | cams = list(devices) | Assignment / annotation | Updates cams from list(devices). | Evaluated in perception_snapshot; state changes may affect later calls. | cams |
| 265 | sections = {} | Assignment / annotation | Updates sections from {}. | Evaluated in perception_snapshot; state changes may affect later calls. | sections |
| 266 | for key in SECTION_MODELS: | Iteration | Binds key for members of SECTION_MODELS. | Repeats the enclosed operations in perception_snapshot. | Loop body |
| 267 | if key != "camera" and key not in source.provides: | Conditional | Checks key != 'camera' and key not in source.provides. | Only the matching branch executes in perception_snapshot. | Branch body |
| 268 | sections[key] = section(key, SensorState.NOT_REPORTED, reason=f"{source.name} does not publish {SECTION_LABELS[key].lower()}") | Assignment / annotation | Updates sections[key] from section(key, SensorState.NOT_REPORTED, reason=f'{source.name} does not publish {SECTION_LABELS[key].lower()}'). | Evaluated in perception_snapshot; state changes may affect later calls. | sections[key] |
| 269 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 270 | sections[key] = section(key, state, values=parsed.get(key), freshness=fresh, source=source.name, origin=origin, reason=reason, | Assignment / annotation | Updates sections[key] from section(key, state, values=parsed.get(key), freshness=fresh, source=source.name, origin=origin, reason=reason, devices=cams if key == 'camera' else ()). | Evaluated in perception_snapshot; state changes may affect later calls. | sections[key] |
| 271 | devices=cams if key == "camera" else ()) | Statement / continuation | Contributes devices=cams if key == "camera" else ()) to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 272 | return PerceptionSnapshot( | Return | Exits with PerceptionSnapshot(robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=origin, detail=f'{('Mock perception fixtur…. | Control and any result return to the caller. | Caller |
| 273 | robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=origin, | Function or method call | Applies time.time to the configured arguments. | Runs when perception_snapshot reaches the expression. | time.time |
| 274 | detail=f"{'Mock perception fixture' if origin == SensorOrigin.MOCK else 'Perception outputs'} from {source.name}", | Statement / continuation | Contributes detail=f"{'Mock perception fixture' if origin == SensorOrigin.MOCK else 'Perception outputs'} from {source.name}", to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 275 | sources=[SensorSource(key="perception", name=source.name, state=state, freshness=fresh, error=error)], | Function or method call | Applies SensorSource to the configured arguments. | Runs when perception_snapshot reaches the expression. | SensorSource |
| 276 | **sections, | Statement / continuation | Contributes **sections, to the surrounding expression, declaration or configuration. | Interpreted in perception_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 277 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-209b497c922e9d"></a>

#### 10.325 Booster_T2/dashboard/backend/app/robots/registry.py

- Package and format — · python · dashboard Python service. 87 lines.
- Role Multi-robot registry..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7).
- Referenced by [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/mapping_runtime.py](part_042.md#f-2440b3d56f8622), [Booster_T2/dashboard/backend/app/services/perception_runtime.py](part_042.md#f-0460ab3b35e176), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/tests/conftest.py](part_044.md#f-5060d473ae5f90), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_ai_tasks.py](part_045.md#f-27791be354e15c), [Booster_T2/dashboard/backend/tests/test_booster_motion_simulation.py](part_045.md#f-5cd0d16919a3db), [Booster_T2/dashboard/backend/tests/test_command_target_guard.py](part_045.md#f-14d35e15cdc0cb), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_config.py](part_046.md#f-30e2ceb74c04ad), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_health_status.py](part_046.md#f-90f1d07026abeb), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motions_bridge.py](part_047.md#f-93d19be14e52d7), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_replay.py](part_048.md#f-c5f340ecf955b9), [Booster_T2/dashboard/backend/tests/test_robot_selection.py](part_048.md#f-969482375dd55e), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_teleop_bridge.py](part_049.md#f-1c36c1fe5abd21), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4).
- Definitions RobotRegistry L24, __init__ L26, default_robot_id L43, list L47, active L53, adapters L58, adapter L61, get L64, select L72.

**Original source with line numbers**

```python
    1  """Multi-robot registry.
    2  
    3  Only adapters marked selectable may become active.
    4  Booster remains the default during the conversion.
    5  
    6  Lookups return adapters and descriptors only. They never create a robot
    7  runtime (Stage 01 gap G1 stays open until Stage 09).
    8  
    9  Stage 07: there is no module-level registry. Each app builds one in
   10  ``build_services`` (``Services.registry``), and attaches the runtime of
   11  exactly one adapter: the default robot's (or the injected feed's robot).
   12  """
   13  
   14  from collections.abc import Sequence
   15  
   16  from app.models.robots import RobotDescriptor
   17  from app.robots.base import RobotAdapter
   18  from app.robots.booster_t2 import BoosterT2Adapter
   19  from app.robots.unitree_r1 import UnitreeR1Adapter
   20  
   21  DEFAULT_ROBOT_ID = "booster_t2"
   22  
   23  
   24  class RobotRegistry:
   25  
   26      def __init__(self, adapters: Sequence[RobotAdapter] | None = None) -> None:
   27          if adapters is None:
   28              adapters = [
   29                  BoosterT2Adapter(),
   30                  UnitreeR1Adapter(),
   31              ]
   32  
   33          self._adapters = {
   34              adapter.descriptor.id: adapter
   35              for adapter in adapters
   36          }
   37  
   38          if DEFAULT_ROBOT_ID not in self._adapters:
   39              raise ValueError(f"the registry needs the default robot {DEFAULT_ROBOT_ID}")
   40          self._active_robot_id = DEFAULT_ROBOT_ID
   41  
   42      @property
   43      def default_robot_id(self) -> str:
   44          """Robot whose runtime the backend attaches when none is injected."""
   45          return DEFAULT_ROBOT_ID
   46  
   47      def list(self) -> list[RobotDescriptor]:
   48          return [
   49              adapter.descriptor
   50              for adapter in self._adapters.values()
   51          ]
   52  
   53      def active(self) -> RobotDescriptor:
   54          return self._adapters[
   55              self._active_robot_id
   56          ].descriptor
   57  
   58      def adapters(self) -> tuple[RobotAdapter, ...]:
   59          return tuple(self._adapters.values())
   60  
   61      def adapter(self, robot_id: str) -> RobotAdapter | None:
   62          return self._adapters.get(robot_id)
   63  
   64      def get(self, robot_id: str) -> RobotDescriptor | None:
   65          adapter = self._adapters.get(robot_id)
   66  
   67          if adapter is None:
   68              return None
   69  
   70          return adapter.descriptor
   71  
   72      def select(self, robot_id: str) -> RobotDescriptor:
   73          adapter = self._adapters.get(robot_id)
   74  
   75          if adapter is None:
   76              raise KeyError(robot_id)
   77  
   78          if not adapter.selectable:
   79              raise RuntimeError(
   80                  f"{adapter.descriptor.name} adapter is "
   81                  f"{adapter.descriptor.integration_state}"
   82              )
   83  
   84          self._active_robot_id = robot_id
   85  
   86          return adapter.descriptor
   87  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Multi-robot registry. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Only adapters marked selectable may become active. | Statement / continuation | Contributes Only adapters marked selectable may become active. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Booster remains the default during the conversion. | Statement / continuation | Contributes Booster remains the default during the conversion. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | Lookups return adapters and descriptors only. They never create a robot | Statement / continuation | Contributes Lookups return adapters and descriptors only. They never create a robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | runtime (Stage 01 gap G1 stays open until Stage 09). | Statement / continuation | Contributes runtime (Stage 01 gap G1 stays open until Stage 09). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | Stage 07: there is no module-level registry. Each app builds one in | Statement / continuation | Contributes Stage 07: there is no module-level registry. Each app builds one in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ``build_services`` (``Services.registry``), and attaches the runtime of | Statement / continuation | Contributes ``build_services`` (``Services.registry``), and attaches the runtime of to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | exactly one adapter: the default robot's (or the injected feed's robot). | Statement / continuation | Contributes exactly one adapter: the default robot's (or the injected feed's robot). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from collections.abc import Sequence | Python import | from collections.abc import Sequence | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from app.models.robots import RobotDescriptor | Python import | from app.models.robots import RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.robots.base import RobotAdapter | Python import | from app.robots.base import RobotAdapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from app.robots.booster_t2 import BoosterT2Adapter | Python import | from app.robots.booster_t2 import BoosterT2Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from app.robots.unitree_r1 import UnitreeR1Adapter | Python import | from app.robots.unitree_r1 import UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | DEFAULT_ROBOT_ID = "booster_t2" | Assignment / annotation | Updates DEFAULT_ROBOT_ID from 'booster_t2'. | Evaluated in module / file scope; state changes may affect later calls. | DEFAULT_ROBOT_ID |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | class RobotRegistry: | Class definition | Binds RobotRegistry with bases object. | Class body is evaluated when the definition is reached. | RobotRegistry |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def __init__(self, adapters: Sequence[RobotAdapter] \| None = None) -&gt; None: | Function definition | Binds __init__ with arguments self, adapters: Sequence[RobotAdapter] \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 27 | if adapters is None: | Conditional | Checks adapters is None. | Only the matching branch executes in RobotRegistry.__init__. | Branch body |
| 28 | adapters = [ | Assignment / annotation | Updates adapters from [BoosterT2Adapter(), UnitreeR1Adapter()]. | Evaluated in RobotRegistry.__init__; state changes may affect later calls. | adapters |
| 29 | BoosterT2Adapter(), | Function or method call | Applies BoosterT2Adapter to the configured arguments. | Runs when RobotRegistry.__init__ reaches the expression. | BoosterT2Adapter |
| 30 | UnitreeR1Adapter(), | Function or method call | Applies UnitreeR1Adapter to the configured arguments. | Runs when RobotRegistry.__init__ reaches the expression. | UnitreeR1Adapter |
| 31 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | self._adapters = { | Assignment / annotation | Updates self._adapters from {adapter.descriptor.id: adapter for adapter in adapters}. | Evaluated in RobotRegistry.__init__; state changes may affect later calls. | self._adapters |
| 34 | adapter.descriptor.id: adapter | Statement / continuation | Contributes adapter.descriptor.id: adapter to the surrounding expression, declaration or configuration. | Interpreted in RobotRegistry.__init__; effects depend on adjacent lines. | Enclosing construct |
| 35 | for adapter in adapters | Statement / continuation | Contributes for adapter in adapters to the surrounding expression, declaration or configuration. | Interpreted in RobotRegistry.__init__; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if DEFAULT_ROBOT_ID not in self._adapters: | Conditional | Checks DEFAULT_ROBOT_ID not in self._adapters. | Only the matching branch executes in RobotRegistry.__init__. | Branch body |
| 39 | raise ValueError(f"the registry needs the default robot {DEFAULT_ROBOT_ID}") | Exception | Raises ValueError(f'the registry needs the default robot {DEFAULT_ROBOT_ID}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 40 | self._active_robot_id = DEFAULT_ROBOT_ID | Assignment / annotation | Updates self._active_robot_id from DEFAULT_ROBOT_ID. | Evaluated in RobotRegistry.__init__; state changes may affect later calls. | self._active_robot_id |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in RobotRegistry; effects depend on adjacent lines. | Enclosing construct |
| 43 | def default_robot_id(self) -&gt; str: | Function definition | Binds default_robot_id with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | default_robot_id |
| 44 | """Robot whose runtime the backend attaches when none is injected.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 45 | return DEFAULT_ROBOT_ID | Return | Exits with DEFAULT_ROBOT_ID. | Control and any result return to the caller. | Caller |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | def list(self) -&gt; list[RobotDescriptor]: | Function definition | Binds list with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | list |
| 48 | return [ | Return | Exits with [adapter.descriptor for adapter in self._adapters.values()]. | Control and any result return to the caller. | Caller |
| 49 | adapter.descriptor | Statement / continuation | Contributes adapter.descriptor to the surrounding expression, declaration or configuration. | Interpreted in RobotRegistry.list; effects depend on adjacent lines. | Enclosing construct |
| 50 | for adapter in self._adapters.values() | Function or method call | Applies self._adapters.values to the configured arguments. | Runs when RobotRegistry.list reaches the expression. | self._adapters.values |
| 51 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def active(self) -&gt; RobotDescriptor: | Function definition | Binds active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | active |
| 54 | return self._adapters[ | Return | Exits with self._adapters[self._active_robot_id].descriptor. | Control and any result return to the caller. | Caller |
| 55 | self._active_robot_id | Statement / continuation | Contributes self._active_robot_id to the surrounding expression, declaration or configuration. | Interpreted in RobotRegistry.active; effects depend on adjacent lines. | Enclosing construct |
| 56 | ].descriptor | Statement / continuation | Contributes ].descriptor to the surrounding expression, declaration or configuration. | Interpreted in RobotRegistry.active; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def adapters(self) -&gt; tuple[RobotAdapter, ...]: | Function definition | Binds adapters with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | adapters |
| 59 | return tuple(self._adapters.values()) | Return | Exits with tuple(self._adapters.values()). | Control and any result return to the caller. | Caller |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def adapter(self, robot_id: str) -&gt; RobotAdapter \| None: | Function definition | Binds adapter with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | adapter |
| 62 | return self._adapters.get(robot_id) | Return | Exits with self._adapters.get(robot_id). | Control and any result return to the caller. | Caller |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def get(self, robot_id: str) -&gt; RobotDescriptor \| None: | Function definition | Binds get with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 65 | adapter = self._adapters.get(robot_id) | Assignment / annotation | Updates adapter from self._adapters.get(robot_id). | Evaluated in RobotRegistry.get; state changes may affect later calls. | adapter |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | if adapter is None: | Conditional | Checks adapter is None. | Only the matching branch executes in RobotRegistry.get. | Branch body |
| 68 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return adapter.descriptor | Return | Exits with adapter.descriptor. | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def select(self, robot_id: str) -&gt; RobotDescriptor: | Function definition | Binds select with arguments self, robot_id: str . | Defines the callable during module or class initialization; body runs on invocation. | select |
| 73 | adapter = self._adapters.get(robot_id) | Assignment / annotation | Updates adapter from self._adapters.get(robot_id). | Evaluated in RobotRegistry.select; state changes may affect later calls. | adapter |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | if adapter is None: | Conditional | Checks adapter is None. | Only the matching branch executes in RobotRegistry.select. | Branch body |
| 76 | raise KeyError(robot_id) | Exception | Raises KeyError(robot_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | if not adapter.selectable: | Conditional | Checks not adapter.selectable. | Only the matching branch executes in RobotRegistry.select. | Branch body |
| 79 | raise RuntimeError( | Exception | Raises RuntimeError(f'{adapter.descriptor.name} adapter is {adapter.descriptor.integration_state}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 80 | f"{adapter.descriptor.name} adapter is " | Statement / continuation | Contributes f"{adapter.descriptor.name} adapter is " to the surrounding expression, declaration or configuration. | Interpreted in RobotRegistry.select; effects depend on adjacent lines. | Enclosing construct |
| 81 | f"{adapter.descriptor.integration_state}" | Statement / continuation | Contributes f"{adapter.descriptor.integration_state}" to the surrounding expression, declaration or configuration. | Interpreted in RobotRegistry.select; effects depend on adjacent lines. | Enclosing construct |
| 82 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | self._active_robot_id = robot_id | Assignment / annotation | Updates self._active_robot_id from robot_id. | Evaluated in RobotRegistry.select; state changes may affect later calls. | self._active_robot_id |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | return adapter.descriptor | Return | Exits with adapter.descriptor. | Control and any result return to the caller. | Caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-2df10425849fde"></a>

#### 10.326 Booster_T2/dashboard/backend/app/robots/sensors.py

- Package and format — · python · dashboard Python service. 194 lines.
- Role Robot-neutral helpers to build a ``SensorSnapshot`` (Stage 23)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/audio.py](part_036.md#f-5b049c67ca26c3), [Booster_T2/dashboard/backend/app/models/cameras.py](part_036.md#f-a7e417b2c9e6ca), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/audio.py](part_037.md#f-2c0b4738934fe0), [Booster_T2/dashboard/backend/app/robots/booster_t2/cameras.py](part_038.md#f-abac149eb6bc3d), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](#f-4a2ee28d983b28).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/navigation.py](part_039.md#f-1006bbc96b99a3), [Booster_T2/dashboard/backend/app/robots/perception.py](#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions number L30, component L38, state_from L46, group L55, not_reported L89, snapshot L93, placeholder_snapshot L119, _age_freshness L137, camera_groups L143, audio_group L179.

**Original source with line numbers**

```python
    1  """Robot-neutral helpers to build a ``SensorSnapshot`` (Stage 23).
    2  
    3  Adapters translate their own data with these; nothing here knows a robot.
    4  Freshness is the Stage 11 ``Freshness`` each robot already computes (no
    5  second timer): a group's state comes from its source's freshness.
    6  """
    7  
    8  from __future__ import annotations
    9  
   10  import math
   11  import time
   12  from typing import Any, Iterable, Optional
   13  
   14  from app.models.audio import AudioStatus, AudioStreamState
   15  from app.models.cameras import CameraList, CameraStreamState
   16  from app.models.robots import CapabilitySupport, RobotId
   17  from app.models.sensors import (
   18      AVAILABLE_STATES,
   19      GROUP_LABELS,
   20      GROUP_MODELS,
   21      DeviceValues,
   22      SensorGroup,
   23      SensorOrigin,
   24      SensorSnapshot,
   25      SensorState,
   26  )
   27  from app.models.status import Freshness
   28  
   29  
   30  def number(value: Any) -> Optional[float]:
   31      """A finite number, or None. Booleans, strings and NaN are not readings."""
   32      if isinstance(value, bool) or not isinstance(value, (int, float)):
   33          return None
   34      value = float(value)
   35      return value if math.isfinite(value) else None
   36  
   37  
   38  def component(values: Any, index: int) -> Optional[float]:
   39      """``values[index]`` as a reading; None when missing (never padded with zeros)."""
   40      try:
   41          return number(values[index])
   42      except (IndexError, KeyError, TypeError):
   43          return None
   44  
   45  
   46  def state_from(freshness: Optional[Freshness], error: Optional[str] = None) -> SensorState:
   47      """A source's state from its Stage 11 freshness."""
   48      if error:
   49          return SensorState.ERROR
   50      if freshness is None or not freshness.received:
   51          return SensorState.NO_DATA
   52      return SensorState.STALE if freshness.stale else SensorState.LIVE
   53  
   54  
   55  def group(
   56      key: str,
   57      state: SensorState,
   58      *,
   59      values: Any = None,
   60      freshness: Optional[Freshness] = None,
   61      source: Optional[str] = None,
   62      origin: SensorOrigin = SensorOrigin.NONE,
   63      reason: str = "",
   64      devices: Iterable[str] = (),
   65      extensions: Optional[dict[str, Any]] = None,
   66  ) -> SensorGroup:
   67      """One group. Values are kept only for LIVE / STALE; without values a live source is NO_DATA."""
   68      if state in AVAILABLE_STATES and values is None:
   69          state, reason = SensorState.NO_DATA, reason or "The source reports no values for this group"
   70      if state not in AVAILABLE_STATES:
   71          values = None
   72      return GROUP_MODELS[key](
   73          key=key,
   74          label=GROUP_LABELS[key],
   75          supported=state not in (SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorState.UNSUPPORTED),
   76          available=values is not None,
   77          state=state,
   78          freshness=freshness,
   79          timestamp=freshness.last_update if freshness is not None and freshness.received else None,
   80          source=source,
   81          origin=origin,
   82          reason=reason,
   83          devices=list(devices),
   84          extensions=extensions or {},
   85          values=values,
   86      )
   87  
   88  
   89  def not_reported(key: str, reason: str, devices: Iterable[str] = ()) -> SensorGroup:
   90      return group(key, SensorState.NOT_REPORTED, reason=reason, devices=devices)
   91  
   92  
   93  def snapshot(
   94      robot_id: RobotId,
   95      capability: CapabilitySupport,
   96      origin: SensorOrigin,
   97      groups: dict[str, SensorGroup],
   98      *,
   99      detail: str = "",
  100      default_reason: str = "Not reported by this robot's dashboard integration",
  101      **extra: Any,
  102  ) -> SensorSnapshot:
  103      """The snapshot; every group not given is NOT_REPORTED with ``default_reason``."""
  104      unknown = set(groups) - set(GROUP_MODELS)
  105      if unknown:
  106          raise ValueError(f"unknown sensor groups {sorted(unknown)}")
  107      full = {key: groups.get(key) or not_reported(key, default_reason) for key in GROUP_MODELS}
  108      return SensorSnapshot(
  109          robot_id=robot_id,
  110          server_time=time.time() * 1000.0,
  111          capability=capability,
  112          origin=origin,
  113          detail=detail,
  114          **full,
  115          **extra,
  116      )
  117  
  118  
  119  def placeholder_snapshot(robot_id: RobotId, capability: CapabilitySupport, detail: str) -> SensorSnapshot:
  120      """A robot without a sensor source: every group says why, nothing else."""
  121      state = {
  122          "unsupported": SensorState.UNSUPPORTED,
  123          "integration_pending": SensorState.INTEGRATION_PENDING,
  124      }.get(capability, SensorState.NOT_REPORTED)
  125      return snapshot(
  126          robot_id,
  127          capability,
  128          SensorOrigin.NONE,
  129          {key: group(key, state, reason=detail) for key in GROUP_MODELS},
  130          detail=detail,
  131      )
  132  
  133  
  134  # ---- devices the dashboard already streams (cameras, depth, microphone) ----------------------
  135  
  136  
  137  def _age_freshness(age_ms: Optional[int], stale: bool, stale_after_ms: int) -> Freshness:
  138      now_ms = time.time() * 1000.0
  139      return Freshness(received=age_ms is not None, last_update=now_ms - age_ms if age_ms is not None else None, age_ms=age_ms,
  140                       stale=stale, stale_after_ms=stale_after_ms)
  141  
  142  
  143  def camera_groups(cameras: CameraList, origin: SensorOrigin, hardware: Iterable[str] = (),
  144                    stale_after_ms: int = 2000) -> dict[str, SensorGroup]:
  145      """``cameras`` (colour streams) and ``depth`` from the robot's camera streams (the Teleop / Perception streams)."""
  146      out: dict[str, SensorGroup] = {}
  147      for key, kind, what in (("cameras", "color", "colour"), ("depth", "depth", "depth")):
  148          known = list(hardware) if key == "cameras" else []
  149          streams = [c for c in cameras.cameras if c.kind == kind]
  150          if not cameras.available:
  151              out[key] = group(key, SensorState.UNAVAILABLE, reason=cameras.detail, devices=known)
  152              continue
  153          if not streams:
  154              out[key] = group(key, SensorState.NO_DATA, reason=f"No {what} camera stream on the ROS 2 graph", devices=known)
  155              continue
  156          source = ", ".join(c.topic for c in streams)
  157          names = [c.label for c in streams]
  158          receiving = [c for c in streams if c.state in (CameraStreamState.LIVE, CameraStreamState.STALE)]
  159          if not receiving:
  160              failed = all(c.state == CameraStreamState.ERROR for c in streams)
  161              out[key] = group(key, SensorState.ERROR if failed else SensorState.NO_DATA, source=source, origin=origin,
  162                               reason="; ".join(c.detail for c in streams), devices=names)
  163              continue
  164          live = [c for c in streams if c.state == CameraStreamState.LIVE]
  165          ages = [c.age_ms for c in receiving if c.age_ms is not None]
  166          devices = [
  167              {"name": c.label, "key": c.key, "topic": c.topic, "position": c.position, "state": c.state.value, "fps": c.fps,
  168               "width": c.width, "height": c.height, "encoding": c.encoding, "age_ms": c.age_ms, "detail": c.detail}
  169              for c in streams
  170          ]
  171          out[key] = group(
  172              key, SensorState.LIVE if live else SensorState.STALE, values=DeviceValues(devices=devices),
  173              freshness=_age_freshness(min(ages) if ages else None, not live, stale_after_ms), source=source, origin=origin,
  174              reason="" if len(live) == len(streams) else f"{len(live)} of {len(streams)} {what} streams live", devices=names,
  175          )
  176      return out
  177  
  178  
  179  def audio_group(audio: AudioStatus, origin: SensorOrigin, stale_after_ms: int = 2000) -> SensorGroup:
  180      """``audio`` from the robot's microphone status (read without opening a capture session)."""
  181      names = ["Microphone"]
  182      if not audio.available or audio.state == AudioStreamState.UNAVAILABLE:
  183          return group("audio", SensorState.UNAVAILABLE, reason=audio.detail, devices=names)
  184      source = audio.service or audio.topic or "robot audio service"
  185      if audio.state == AudioStreamState.ERROR:
  186          return group("audio", SensorState.ERROR, source=source, origin=origin, reason=audio.detail, devices=names)
  187      if audio.state in (AudioStreamState.IDLE, AudioStreamState.CONNECTING):
  188          return group("audio", SensorState.NO_DATA, source=source, origin=origin, devices=names,
  189                       reason=f"On demand: the microphone streams only while someone listens (Microphone panel). {audio.detail}".strip())
  190      device = {"name": "Microphone", "service": audio.service, "topic": audio.topic, "state": audio.state.value,
  191                "sample_rate": audio.sample_rate, "channels": audio.channels, "fps": audio.fps, "level_dbfs": audio.level_dbfs}
  192      stale = audio.state == AudioStreamState.STALE
  193      return group("audio", SensorState.STALE if stale else SensorState.LIVE, values=DeviceValues(devices=[device]),
  194                   freshness=_age_freshness(audio.age_ms, stale, stale_after_ms), source=source, origin=origin, devices=names)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Robot-neutral helpers to build a ``SensorSnapshot`` (Stage 23). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Adapters translate their own data with these; nothing here knows a robot. | Statement / continuation | Contributes Adapters translate their own data with these; nothing here knows a robot. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | Freshness is the Stage 11 ``Freshness`` each robot already computes (no | Statement / continuation | Contributes Freshness is the Stage 11 ``Freshness`` each robot already computes (no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | second timer): a group's state comes from its source's freshness. | Statement / continuation | Contributes second timer): a group's state comes from its source's freshness. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from typing import Any, Iterable, Optional | Python import | from typing import Any, Iterable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from app.models.audio import AudioStatus, AudioStreamState | Python import | from app.models.audio import AudioStatus, AudioStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from app.models.cameras import CameraList, CameraStreamState | Python import | from app.models.cameras import CameraList, CameraStreamState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.models.robots import CapabilitySupport, RobotId | Python import | from app.models.robots import CapabilitySupport, RobotId | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from app.models.sensors import ( | Python import | from app.models.sensors import AVAILABLE_STATES, GROUP_LABELS, GROUP_MODELS, DeviceValues, SensorGroup, SensorOrigin, SensorSnapshot, SensorState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | AVAILABLE_STATES, | Statement / continuation | Contributes AVAILABLE_STATES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | GROUP_LABELS, | Statement / continuation | Contributes GROUP_LABELS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | GROUP_MODELS, | Statement / continuation | Contributes GROUP_MODELS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | DeviceValues, | Statement / continuation | Contributes DeviceValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | SensorGroup, | Statement / continuation | Contributes SensorGroup, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | SensorOrigin, | Statement / continuation | Contributes SensorOrigin, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | SensorSnapshot, | Statement / continuation | Contributes SensorSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | SensorState, | Statement / continuation | Contributes SensorState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | from app.models.status import Freshness | Python import | from app.models.status import Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def number(value: Any) -&gt; Optional[float]: | Function definition | Binds number with arguments value: Any . | Defines the callable during module or class initialization; body runs on invocation. | number |
| 31 | """A finite number, or None. Booleans, strings and NaN are not readings.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 32 | if isinstance(value, bool) or not isinstance(value, (int, float)): | Conditional | Checks isinstance(value, bool) or not isinstance(value, (int, float)). | Only the matching branch executes in number. | Branch body |
| 33 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 34 | value = float(value) | Assignment / annotation | Updates value from float(value). | Evaluated in number; state changes may affect later calls. | value |
| 35 | return value if math.isfinite(value) else None | Return | Exits with value if math.isfinite(value) else None. | Control and any result return to the caller. | Caller |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | def component(values: Any, index: int) -&gt; Optional[float]: | Function definition | Binds component with arguments values: Any, index: int . | Defines the callable during module or class initialization; body runs on invocation. | component |
| 39 | """``values[index]`` as a reading; None when missing (never padded with zeros).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 40 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in component; effects depend on adjacent lines. | Enclosing construct |
| 41 | return number(values[index]) | Return | Exits with number(values[index]). | Control and any result return to the caller. | Caller |
| 42 | except (IndexError, KeyError, TypeError): | Statement / continuation | Contributes except (IndexError, KeyError, TypeError): to the surrounding expression, declaration or configuration. | Interpreted in component; effects depend on adjacent lines. | Enclosing construct |
| 43 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def state_from(freshness: Optional[Freshness], error: Optional[str] = None) -&gt; SensorState: | Function definition | Binds state_from with arguments freshness: Optional[Freshness], error: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | state_from |
| 47 | """A source's state from its Stage 11 freshness.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 48 | if error: | Conditional | Checks error. | Only the matching branch executes in state_from. | Branch body |
| 49 | return SensorState.ERROR | Return | Exits with SensorState.ERROR. | Control and any result return to the caller. | Caller |
| 50 | if freshness is None or not freshness.received: | Conditional | Checks freshness is None or not freshness.received. | Only the matching branch executes in state_from. | Branch body |
| 51 | return SensorState.NO_DATA | Return | Exits with SensorState.NO_DATA. | Control and any result return to the caller. | Caller |
| 52 | return SensorState.STALE if freshness.stale else SensorState.LIVE | Return | Exits with SensorState.STALE if freshness.stale else SensorState.LIVE. | Control and any result return to the caller. | Caller |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | def group( | Function definition | Binds group with arguments key: str, state: SensorState, *, values: Any=None, freshness: Optional[Freshness]=None, source: Optional[str]=None, origin: Senso… . | Defines the callable during module or class initialization; body runs on invocation. | group |
| 56 | key: str, | Statement / continuation | Contributes key: str, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 57 | state: SensorState, | Statement / continuation | Contributes state: SensorState, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 58 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 59 | values: Any = None, | Statement / continuation | Contributes values: Any = None, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 60 | freshness: Optional[Freshness] = None, | Statement / continuation | Contributes freshness: Optional[Freshness] = None, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 61 | source: Optional[str] = None, | Statement / continuation | Contributes source: Optional[str] = None, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 62 | origin: SensorOrigin = SensorOrigin.NONE, | Statement / continuation | Contributes origin: SensorOrigin = SensorOrigin.NONE, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 63 | reason: str = "", | Statement / continuation | Contributes reason: str = "", to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 64 | devices: Iterable[str] = (), | Statement / continuation | Contributes devices: Iterable[str] = (), to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 65 | extensions: Optional[dict[str, Any]] = None, | Statement / continuation | Contributes extensions: Optional[dict[str, Any]] = None, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 66 | ) -&gt; SensorGroup: | Statement / continuation | Contributes ) -&gt; SensorGroup: to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 67 | """One group. Values are kept only for LIVE / STALE; without values a live source is NO_DATA.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 68 | if state in AVAILABLE_STATES and values is None: | Conditional | Checks state in AVAILABLE_STATES and values is None. | Only the matching branch executes in group. | Branch body |
| 69 | state, reason = SensorState.NO_DATA, reason or "The source reports no values for this group" | Assignment / annotation | Updates (state, reason) from (SensorState.NO_DATA, reason or 'The source reports no values for this group'). | Evaluated in group; state changes may affect later calls. | (state, reason) |
| 70 | if state not in AVAILABLE_STATES: | Conditional | Checks state not in AVAILABLE_STATES. | Only the matching branch executes in group. | Branch body |
| 71 | values = None | Assignment / annotation | Updates values from None. | Evaluated in group; state changes may affect later calls. | values |
| 72 | return GROUP_MODELS[key]( | Return | Exits with GROUP_MODELS[key](key=key, label=GROUP_LABELS[key], supported=state not in (SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorSta…. | Control and any result return to the caller. | Caller |
| 73 | key=key, | Statement / continuation | Contributes key=key, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 74 | label=GROUP_LABELS[key], | Statement / continuation | Contributes label=GROUP_LABELS[key], to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 75 | supported=state not in (SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorState.UNSUPPORTED), | Statement / continuation | Contributes supported=state not in (SensorState.NOT_REPORTED, SensorState.INTEGRATION_PENDING, SensorState.UNSUPPORTED), to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 76 | available=values is not None, | Statement / continuation | Contributes available=values is not None, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 77 | state=state, | Statement / continuation | Contributes state=state, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 78 | freshness=freshness, | Statement / continuation | Contributes freshness=freshness, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 79 | timestamp=freshness.last_update if freshness is not None and freshness.received else None, | Statement / continuation | Contributes timestamp=freshness.last_update if freshness is not None and freshness.received else None, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 80 | source=source, | Statement / continuation | Contributes source=source, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 81 | origin=origin, | Statement / continuation | Contributes origin=origin, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 82 | reason=reason, | Statement / continuation | Contributes reason=reason, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 83 | devices=list(devices), | Function or method call | Applies list to devices. | Runs when group reaches the expression. | list |
| 84 | extensions=extensions or {}, | Statement / continuation | Contributes extensions=extensions or {}, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 85 | values=values, | Statement / continuation | Contributes values=values, to the surrounding expression, declaration or configuration. | Interpreted in group; effects depend on adjacent lines. | Enclosing construct |
| 86 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | def not_reported(key: str, reason: str, devices: Iterable[str] = ()) -&gt; SensorGroup: | Function definition | Binds not_reported with arguments key: str, reason: str, devices: Iterable[str]=() . | Defines the callable during module or class initialization; body runs on invocation. | not_reported |
| 90 | return group(key, SensorState.NOT_REPORTED, reason=reason, devices=devices) | Return | Exits with group(key, SensorState.NOT_REPORTED, reason=reason, devices=devices). | Control and any result return to the caller. | Caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def snapshot( | Function definition | Binds snapshot with arguments robot_id: RobotId, capability: CapabilitySupport, origin: SensorOrigin, groups: dict[str, SensorGroup], *, detail: str='', defaul… . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 94 | robot_id: RobotId, | Statement / continuation | Contributes robot_id: RobotId, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 95 | capability: CapabilitySupport, | Statement / continuation | Contributes capability: CapabilitySupport, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 96 | origin: SensorOrigin, | Statement / continuation | Contributes origin: SensorOrigin, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 97 | groups: dict[str, SensorGroup], | Statement / continuation | Contributes groups: dict[str, SensorGroup], to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 98 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 99 | detail: str = "", | Statement / continuation | Contributes detail: str = "", to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 100 | default_reason: str = "Not reported by this robot's dashboard integration", | Statement / continuation | Contributes default_reason: str = "Not reported by this robot's dashboard integration", to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 101 | **extra: Any, | Statement / continuation | Contributes **extra: Any, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 102 | ) -&gt; SensorSnapshot: | Statement / continuation | Contributes ) -&gt; SensorSnapshot: to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 103 | """The snapshot; every group not given is NOT_REPORTED with ``default_reason``.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 104 | unknown = set(groups) - set(GROUP_MODELS) | Assignment / annotation | Updates unknown from set(groups) - set(GROUP_MODELS). | Evaluated in snapshot; state changes may affect later calls. | unknown |
| 105 | if unknown: | Conditional | Checks unknown. | Only the matching branch executes in snapshot. | Branch body |
| 106 | raise ValueError(f"unknown sensor groups {sorted(unknown)}") | Exception | Raises ValueError(f'unknown sensor groups {sorted(unknown)}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 107 | full = {key: groups.get(key) or not_reported(key, default_reason) for key in GROUP_MODELS} | Assignment / annotation | Updates full from {key: groups.get(key) or not_reported(key, default_reason) for key in GROUP_MODELS}. | Evaluated in snapshot; state changes may affect later calls. | full |
| 108 | return SensorSnapshot( | Return | Exits with SensorSnapshot(robot_id=robot_id, server_time=time.time() * 1000.0, capability=capability, origin=origin, detail=detail, **full, **extra). | Control and any result return to the caller. | Caller |
| 109 | robot_id=robot_id, | Statement / continuation | Contributes robot_id=robot_id, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 110 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when snapshot reaches the expression. | time.time |
| 111 | capability=capability, | Statement / continuation | Contributes capability=capability, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 112 | origin=origin, | Statement / continuation | Contributes origin=origin, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 113 | detail=detail, | Statement / continuation | Contributes detail=detail, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 114 | **full, | Statement / continuation | Contributes **full, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 115 | **extra, | Statement / continuation | Contributes **extra, to the surrounding expression, declaration or configuration. | Interpreted in snapshot; effects depend on adjacent lines. | Enclosing construct |
| 116 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | def placeholder_snapshot(robot_id: RobotId, capability: CapabilitySupport, detail: str) -&gt; SensorSnapshot: | Function definition | Binds placeholder_snapshot with arguments robot_id: RobotId, capability: CapabilitySupport, detail: str . | Defines the callable during module or class initialization; body runs on invocation. | placeholder_snapshot |
| 120 | """A robot without a sensor source: every group says why, nothing else.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 121 | state = { | Assignment / annotation | Updates state from {'unsupported': SensorState.UNSUPPORTED, 'integration_pending': SensorState.INTEGRATION_PENDING}.get(capability, SensorState.NOT_REPORTED). | Evaluated in placeholder_snapshot; state changes may affect later calls. | state |
| 122 | "unsupported": SensorState.UNSUPPORTED, | Statement / continuation | Contributes "unsupported": SensorState.UNSUPPORTED, to the surrounding expression, declaration or configuration. | Interpreted in placeholder_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 123 | "integration_pending": SensorState.INTEGRATION_PENDING, | Statement / continuation | Contributes "integration_pending": SensorState.INTEGRATION_PENDING, to the surrounding expression, declaration or configuration. | Interpreted in placeholder_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 124 | }.get(capability, SensorState.NOT_REPORTED) | Statement / continuation | Contributes }.get(capability, SensorState.NOT_REPORTED) to the surrounding expression, declaration or configuration. | Interpreted in placeholder_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 125 | return snapshot( | Return | Exits with snapshot(robot_id, capability, SensorOrigin.NONE, {key: group(key, state, reason=detail) for key in GROUP_MODELS}, detail=detail). | Control and any result return to the caller. | Caller |
| 126 | robot_id, | Statement / continuation | Contributes robot_id, to the surrounding expression, declaration or configuration. | Interpreted in placeholder_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 127 | capability, | Statement / continuation | Contributes capability, to the surrounding expression, declaration or configuration. | Interpreted in placeholder_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 128 | SensorOrigin.NONE, | Statement / continuation | Contributes SensorOrigin.NONE, to the surrounding expression, declaration or configuration. | Interpreted in placeholder_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 129 | {key: group(key, state, reason=detail) for key in GROUP_MODELS}, | Function or method call | Applies group to key, state. | Runs when placeholder_snapshot reaches the expression. | group |
| 130 | detail=detail, | Statement / continuation | Contributes detail=detail, to the surrounding expression, declaration or configuration. | Interpreted in placeholder_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 131 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | # ---- devices the dashboard already streams (cameras, depth, microphone) ---------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | def _age_freshness(age_ms: Optional[int], stale: bool, stale_after_ms: int) -&gt; Freshness: | Function definition | Binds _age_freshness with arguments age_ms: Optional[int], stale: bool, stale_after_ms: int . | Defines the callable during module or class initialization; body runs on invocation. | _age_freshness |
| 138 | now_ms = time.time() * 1000.0 | Assignment / annotation | Updates now_ms from time.time() * 1000.0. | Evaluated in _age_freshness; state changes may affect later calls. | now_ms |
| 139 | return Freshness(received=age_ms is not None, last_update=now_ms - age_ms if age_ms is not None else None, age_ms=age_ms, | Return | Exits with Freshness(received=age_ms is not None, last_update=now_ms - age_ms if age_ms is not None else None, age_ms=age_ms, stale=stale, stale_after_ms=s…. | Control and any result return to the caller. | Caller |
| 140 | stale=stale, stale_after_ms=stale_after_ms) | Statement / continuation | Contributes stale=stale, stale_after_ms=stale_after_ms) to the surrounding expression, declaration or configuration. | Interpreted in _age_freshness; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | def camera_groups(cameras: CameraList, origin: SensorOrigin, hardware: Iterable[str] = (), | Function definition | Binds camera_groups with arguments cameras: CameraList, origin: SensorOrigin, hardware: Iterable[str]=(), stale_after_ms: int=2000 . | Defines the callable during module or class initialization; body runs on invocation. | camera_groups |
| 144 | stale_after_ms: int = 2000) -&gt; dict[str, SensorGroup]: | Statement / continuation | Contributes stale_after_ms: int = 2000) -&gt; dict[str, SensorGroup]: to the surrounding expression, declaration or configuration. | Interpreted in camera_groups; effects depend on adjacent lines. | Enclosing construct |
| 145 | """``cameras`` (colour streams) and ``depth`` from the robot's camera streams (the Teleop / Perception streams).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 146 | out: dict[str, SensorGroup] = {} | Assignment / annotation | Updates out from {}. | Evaluated in camera_groups; state changes may affect later calls. | out |
| 147 | for key, kind, what in (("cameras", "color", "colour"), ("depth", "depth", "depth")): | Iteration | Binds (key, kind, what) for members of (('cameras', 'color', 'colour'), ('depth', 'depth', 'depth')). | Repeats the enclosed operations in camera_groups. | Loop body |
| 148 | known = list(hardware) if key == "cameras" else [] | Assignment / annotation | Updates known from list(hardware) if key == 'cameras' else []. | Evaluated in camera_groups; state changes may affect later calls. | known |
| 149 | streams = [c for c in cameras.cameras if c.kind == kind] | Assignment / annotation | Updates streams from [c for c in cameras.cameras if c.kind == kind]. | Evaluated in camera_groups; state changes may affect later calls. | streams |
| 150 | if not cameras.available: | Conditional | Checks not cameras.available. | Only the matching branch executes in camera_groups. | Branch body |
| 151 | out[key] = group(key, SensorState.UNAVAILABLE, reason=cameras.detail, devices=known) | Assignment / annotation | Updates out[key] from group(key, SensorState.UNAVAILABLE, reason=cameras.detail, devices=known). | Evaluated in camera_groups; state changes may affect later calls. | out[key] |
| 152 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in camera_groups; effects depend on adjacent lines. | Enclosing construct |
| 153 | if not streams: | Conditional | Checks not streams. | Only the matching branch executes in camera_groups. | Branch body |
| 154 | out[key] = group(key, SensorState.NO_DATA, reason=f"No {what} camera stream on the ROS 2 graph", devices=known) | Assignment / annotation | Updates out[key] from group(key, SensorState.NO_DATA, reason=f'No {what} camera stream on the ROS 2 graph', devices=known). | Evaluated in camera_groups; state changes may affect later calls. | out[key] |
| 155 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in camera_groups; effects depend on adjacent lines. | Enclosing construct |
| 156 | source = ", ".join(c.topic for c in streams) | Assignment / annotation | Updates source from ', '.join((c.topic for c in streams)). | Evaluated in camera_groups; state changes may affect later calls. | source |
| 157 | names = [c.label for c in streams] | Assignment / annotation | Updates names from [c.label for c in streams]. | Evaluated in camera_groups; state changes may affect later calls. | names |
| 158 | receiving = [c for c in streams if c.state in (CameraStreamState.LIVE, CameraStreamState.STALE)] | Assignment / annotation | Updates receiving from [c for c in streams if c.state in (CameraStreamState.LIVE, CameraStreamState.STALE)]. | Evaluated in camera_groups; state changes may affect later calls. | receiving |
| 159 | if not receiving: | Conditional | Checks not receiving. | Only the matching branch executes in camera_groups. | Branch body |
| 160 | failed = all(c.state == CameraStreamState.ERROR for c in streams) | Assignment / annotation | Updates failed from all((c.state == CameraStreamState.ERROR for c in streams)). | Evaluated in camera_groups; state changes may affect later calls. | failed |
| 161 | out[key] = group(key, SensorState.ERROR if failed else SensorState.NO_DATA, source=source, origin=origin, | Assignment / annotation | Updates out[key] from group(key, SensorState.ERROR if failed else SensorState.NO_DATA, source=source, origin=origin, reason='; '.join((c.detail for c in streams)), devices=names). | Evaluated in camera_groups; state changes may affect later calls. | out[key] |
| 162 | reason="; ".join(c.detail for c in streams), devices=names) | Function or method call | Applies '; '.join to (c.detail for c in streams). | Runs when camera_groups reaches the expression. | '; '.join |
| 163 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in camera_groups; effects depend on adjacent lines. | Enclosing construct |
| 164 | live = [c for c in streams if c.state == CameraStreamState.LIVE] | Assignment / annotation | Updates live from [c for c in streams if c.state == CameraStreamState.LIVE]. | Evaluated in camera_groups; state changes may affect later calls. | live |
| 165 | ages = [c.age_ms for c in receiving if c.age_ms is not None] | Assignment / annotation | Updates ages from [c.age_ms for c in receiving if c.age_ms is not None]. | Evaluated in camera_groups; state changes may affect later calls. | ages |
| 166 | devices = [ | Assignment / annotation | Updates devices from [{'name': c.label, 'key': c.key, 'topic': c.topic, 'position': c.position, 'state': c.state.value, 'fps': c.fps, 'width': c.width, 'height': c.height, 'encodin…. | Evaluated in camera_groups; state changes may affect later calls. | devices |
| 167 | {"name": c.label, "key": c.key, "topic": c.topic, "position": c.position, "state": c.state.value, "fps": c.fps, | Statement / continuation | Contributes {"name": c.label, "key": c.key, "topic": c.topic, "position": c.position, "state": c.state.value, "fps": c.fps, to the surrounding expression, declaration or configuration. | Interpreted in camera_groups; effects depend on adjacent lines. | Enclosing construct |
| 168 | "width": c.width, "height": c.height, "encoding": c.encoding, "age_ms": c.age_ms, "detail": c.detail} | Statement / continuation | Contributes "width": c.width, "height": c.height, "encoding": c.encoding, "age_ms": c.age_ms, "detail": c.detail} to the surrounding expression, declaration or configuration. | Interpreted in camera_groups; effects depend on adjacent lines. | Enclosing construct |
| 169 | for c in streams | Statement / continuation | Contributes for c in streams to the surrounding expression, declaration or configuration. | Interpreted in camera_groups; effects depend on adjacent lines. | Enclosing construct |
| 170 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | out[key] = group( | Assignment / annotation | Updates out[key] from group(key, SensorState.LIVE if live else SensorState.STALE, values=DeviceValues(devices=devices), freshness=_age_freshness(min(ages) if ages else None, not liv…. | Evaluated in camera_groups; state changes may affect later calls. | out[key] |
| 172 | key, SensorState.LIVE if live else SensorState.STALE, values=DeviceValues(devices=devices), | Function or method call | Applies DeviceValues to the configured arguments. | Runs when camera_groups reaches the expression. | DeviceValues |
| 173 | freshness=_age_freshness(min(ages) if ages else None, not live, stale_after_ms), source=source, origin=origin, | Function or method call | Applies _age_freshness to min(ages) if ages else None, not live, stale_after_ms. | Runs when camera_groups reaches the expression. | _age_freshness |
| 174 | reason="" if len(live) == len(streams) else f"{len(live)} of {len(streams)} {what} streams live", devices=names, | Function or method call | Applies len to live. | Runs when camera_groups reaches the expression. | len |
| 175 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | return out | Return | Exits with out. | Control and any result return to the caller. | Caller |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | def audio_group(audio: AudioStatus, origin: SensorOrigin, stale_after_ms: int = 2000) -&gt; SensorGroup: | Function definition | Binds audio_group with arguments audio: AudioStatus, origin: SensorOrigin, stale_after_ms: int=2000 . | Defines the callable during module or class initialization; body runs on invocation. | audio_group |
| 180 | """``audio`` from the robot's microphone status (read without opening a capture session).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 181 | names = ["Microphone"] | Assignment / annotation | Updates names from ['Microphone']. | Evaluated in audio_group; state changes may affect later calls. | names |
| 182 | if not audio.available or audio.state == AudioStreamState.UNAVAILABLE: | Conditional | Checks not audio.available or audio.state == AudioStreamState.UNAVAILABLE. | Only the matching branch executes in audio_group. | Branch body |
| 183 | return group("audio", SensorState.UNAVAILABLE, reason=audio.detail, devices=names) | Return | Exits with group('audio', SensorState.UNAVAILABLE, reason=audio.detail, devices=names). | Control and any result return to the caller. | Caller |
| 184 | source = audio.service or audio.topic or "robot audio service" | Assignment / annotation | Updates source from audio.service or audio.topic or 'robot audio service'. | Evaluated in audio_group; state changes may affect later calls. | source |
| 185 | if audio.state == AudioStreamState.ERROR: | Conditional | Checks audio.state == AudioStreamState.ERROR. | Only the matching branch executes in audio_group. | Branch body |
| 186 | return group("audio", SensorState.ERROR, source=source, origin=origin, reason=audio.detail, devices=names) | Return | Exits with group('audio', SensorState.ERROR, source=source, origin=origin, reason=audio.detail, devices=names). | Control and any result return to the caller. | Caller |
| 187 | if audio.state in (AudioStreamState.IDLE, AudioStreamState.CONNECTING): | Conditional | Checks audio.state in (AudioStreamState.IDLE, AudioStreamState.CONNECTING). | Only the matching branch executes in audio_group. | Branch body |
| 188 | return group("audio", SensorState.NO_DATA, source=source, origin=origin, devices=names, | Return | Exits with group('audio', SensorState.NO_DATA, source=source, origin=origin, devices=names, reason=f'On demand: the microphone streams only while someone l…. | Control and any result return to the caller. | Caller |
| 189 | reason=f"On demand: the microphone streams only while someone listens (Microphone panel). {audio.detail}".strip()) | Function or method call | Applies f'On demand: the microphone streams only while someone listens (Microphone panel). {audio.detail}'.strip to the configured arguments. | Runs when audio_group reaches the expression. | f'On demand: the microphone streams only while someone listens (Microphone panel). {audio.detail}'.strip |
| 190 | device = {"name": "Microphone", "service": audio.service, "topic": audio.topic, "state": audio.state.value, | Assignment / annotation | Updates device from {'name': 'Microphone', 'service': audio.service, 'topic': audio.topic, 'state': audio.state.value, 'sample_rate': audio.sample_rate, 'channels': audio.channels…. | Evaluated in audio_group; state changes may affect later calls. | device |
| 191 | "sample_rate": audio.sample_rate, "channels": audio.channels, "fps": audio.fps, "level_dbfs": audio.level_dbfs} | Statement / continuation | Contributes "sample_rate": audio.sample_rate, "channels": audio.channels, "fps": audio.fps, "level_dbfs": audio.level_dbfs} to the surrounding expression, declaration or configuration. | Interpreted in audio_group; effects depend on adjacent lines. | Enclosing construct |
| 192 | stale = audio.state == AudioStreamState.STALE | Assignment / annotation | Updates stale from audio.state == AudioStreamState.STALE. | Evaluated in audio_group; state changes may affect later calls. | stale |
| 193 | return group("audio", SensorState.STALE if stale else SensorState.LIVE, values=DeviceValues(devices=[device]), | Return | Exits with group('audio', SensorState.STALE if stale else SensorState.LIVE, values=DeviceValues(devices=[device]), freshness=_age_freshness(audio.age_ms, s…. | Control and any result return to the caller. | Caller |
| 194 | freshness=_age_freshness(audio.age_ms, stale, stale_after_ms), source=source, origin=origin, devices=names) | Function or method call | Applies _age_freshness to audio.age_ms, stale, stale_after_ms. | Runs when audio_group reaches the expression. | _age_freshness |

<a id="f-6e07a18bb748c7"></a>

#### 10.327 Booster_T2/dashboard/backend/app/robots/unitree_r1/__init__.py

- Package and format — · python · dashboard Python service. 22 lines.
- Role Unitree R1 robot package (Stage 09)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](#f-283b9e3d572616).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  """Unitree R1 robot package (Stage 09).
    2  
    3  Dashboard-side integration only: ``UnitreeR1Adapter`` and the runtime
    4  configuration/factory that builds the existing ``R1Robot`` from
    5  ``~/robot_project/unitree_r1``. No Unitree runtime or SDK code is copied here,
    6  and importing this package imports neither.
    7  """
    8  
    9  from app.robots.unitree_r1.adapter import UNITREE_R1_SUPPORT, UnitreeR1Adapter
   10  from app.robots.unitree_r1.runtime import (
   11      UnitreeR1RuntimeConfig,
   12      UnitreeR1RuntimeFactory,
   13      UnitreeRuntimeUnavailable,
   14  )
   15  
   16  __all__ = [
   17      "UNITREE_R1_SUPPORT",
   18      "UnitreeR1Adapter",
   19      "UnitreeR1RuntimeConfig",
   20      "UnitreeR1RuntimeFactory",
   21      "UnitreeRuntimeUnavailable",
   22  ]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 robot package (Stage 09). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Dashboard-side integration only: ``UnitreeR1Adapter`` and the runtime | Statement / continuation | Contributes Dashboard-side integration only: ``UnitreeR1Adapter`` and the runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | configuration/factory that builds the existing ``R1Robot`` from | Statement / continuation | Contributes configuration/factory that builds the existing ``R1Robot`` from to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``~/robot_project/unitree_r1``. No Unitree runtime or SDK code is copied here, | Statement / continuation | Contributes ``~/robot_project/unitree_r1``. No Unitree runtime or SDK code is copied here, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | and importing this package imports neither. | Statement / continuation | Contributes and importing this package imports neither. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from app.robots.unitree_r1.adapter import UNITREE_R1_SUPPORT, UnitreeR1Adapter | Python import | from app.robots.unitree_r1.adapter import UNITREE_R1_SUPPORT, UnitreeR1Adapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from app.robots.unitree_r1.runtime import ( | Python import | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeConfig, UnitreeR1RuntimeFactory, UnitreeRuntimeUnavailable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | UnitreeR1RuntimeConfig, | Statement / continuation | Contributes UnitreeR1RuntimeConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | UnitreeR1RuntimeFactory, | Statement / continuation | Contributes UnitreeR1RuntimeFactory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | UnitreeRuntimeUnavailable, | Statement / continuation | Contributes UnitreeRuntimeUnavailable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | __all__ = [ | Assignment / annotation | Updates __all__ from ['UNITREE_R1_SUPPORT', 'UnitreeR1Adapter', 'UnitreeR1RuntimeConfig', 'UnitreeR1RuntimeFactory', 'UnitreeRuntimeUnavailable']. | Evaluated in module / file scope; state changes may affect later calls. | __all__ |
| 17 | "UNITREE_R1_SUPPORT", | Statement / continuation | Contributes "UNITREE_R1_SUPPORT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | "UnitreeR1Adapter", | Statement / continuation | Contributes "UnitreeR1Adapter", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | "UnitreeR1RuntimeConfig", | Statement / continuation | Contributes "UnitreeR1RuntimeConfig", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | "UnitreeR1RuntimeFactory", | Statement / continuation | Contributes "UnitreeR1RuntimeFactory", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | "UnitreeRuntimeUnavailable", | Statement / continuation | Contributes "UnitreeRuntimeUnavailable", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a3370c1f81bc17"></a>

#### 10.328 Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py

- Package and format — · python · dashboard Python service. 426 lines.
- Role Unitree R1 common-dashboard adapter..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/logs.py](part_035.md#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/config/schema.py](part_035.md#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/models/logs.py](part_036.md#f-3f25d6a8f44163), [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/robot_api.py](part_036.md#f-34ac90ae905cc3), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/capabilities.py](part_039.md#f-70efee9bb7f3bd), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/perception.py](#f-fff099de5fa7ff), [Booster_T2/dashboard/backend/app/robots/unitree_r1/audit.py](#f-f4d68c3a0cacf8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/config.py](#f-981096676fe3e9), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](#f-1899c265c24887), [Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py](#f-de85983446ee93), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](#f-6bb586a2303358), [Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py](#f-89571586d21aa8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py](#f-1894eefb235391), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/app/robots/unitree_r1/simulation.py](part_041.md#f-562652c5c75717), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/ros/ros_manager.py](part_039.md#f-1df37cda30938b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/__init__.py](#f-6e07a18bb748c7), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_unitree_r1_adapter.py](part_049.md#f-51439be2348cd7).
- Definitions UnitreeR1Adapter L106, __init__ L111, descriptor L141, simulated_runtime L158, mock_active L163, capability_support L166, attach L172, bind L182, physical_facts L196, motions L227, command_execution_enabled L233, runtime_loaded L237, get_runtime L240, _holds_process_resources L253, runtime_status L260, load_runtime L283, release_runtime L306, runtime_evidence L316, sensor_snapshot L326, safety_facts L331, config_fields L335, native_audit L341, manipulation_snapshot L347, get_runtime_status L354, execute_command L382, known L207.

**Original source with line numbers**

```python
    1  """Unitree R1 common-dashboard adapter.
    2  
    3  This adapter is the boundary between the shared browser dashboard and the
    4  already-developed Unitree R1 application runtime (``~/robot_project/unitree_r1``).
    5  
    6  Command chain (verified against the real source in Stage 09):
    7  
    8      UnitreeR1Adapter.execute_command(name, **kwargs)
    9          -> R1Robot                      (runtime.py factory, real signature)
   10          -> R1Robot.command              R1CommandManager.execute(): the single
   11                                          application-level command authority
   12          -> R1CommandManager.client      R1AuditedLocoClient (audit record per command)
   13          -> R1LocoClient                 execution gate: enable_commands ∧ initialized ∧ armed
   14          -> unitree_sdk2py LocoClient    official high-level RPC
   15          -> Unitree factory controller
   16  
   17  Rules:
   18  
   19  * No Unitree SDK is imported by the dashboard; ``R1Robot`` imports it.
   20  * No custom motion, gait or balance controller, no joint or LowCmd path, no
   21    second dispatcher: commands go to ``R1Robot.command.execute``.
   22  * Runtime creation is lazy and happens once (``get_runtime``). Identity,
   23    capability and status queries never construct ``R1Robot``.
   24  * Command execution is disabled by default and cannot be enabled from the
   25    environment. A disabled command is refused before any runtime exists.
   26  * ``R1Robot.start()`` is a robot command (locomotion start), not a lifecycle
   27    hook, and is never called. The runtime manager (Stage 10) loads the runtime
   28    with ``load_runtime()`` and starts only state reception
   29    (``lifecycle.UnitreeStateReception`` -> ``start_state_reader()``), and only
   30    when this process owns DDS. There is no shutdown: once DDS is initialized or
   31    the reader started, ``release_runtime()`` refuses (``RuntimeNotReleasable``).
   32  
   33  Stage 19: Unitree is selectable (``available``) for its motions path, which
   34  exists without a runtime (``bind``): catalog, status and dry runs; simulated
   35  commands run the real ``R1CommandManager`` chain with a simulated RPC
   36  (``motions.py``, ``simulation.py``). Physical commands stay disabled.
   37  Stage 23: sensors are read from a loaded runtime's state reader
   38  (``sensors.py``), never by building or starting one. Telemetry and teleop
   39  are still integration pending; ``attach()`` still refuses
   40  (no telemetry path), so a Booster-owned process never runs the Unitree
   41  runtime and the Stage 10 guard refuses Unitree commands there.
   42  Stage 27: manipulation is integration pending: the R1 project's arm action
   43  service is reached only through its own gates; the dashboard has no path to
   44  it (``manipulation.py``, no catalog, no requests).
   45  Mock mode (dual-robot dashboard): with ``DASHBOARD_MOCK_MODE`` and
   46  ``DASHBOARD_UNITREE_R1_MOCK`` the runtime manager loads a simulated R1
   47  (``mock_runtime.SimulatedR1Robot``) next to the Booster mock instead of
   48  ``R1Robot``: R1-shaped telemetry, sensors and safety facts, all labelled MOCK.
   49  No DDS, no SDK, no robot; teleop and manipulation stay integration pending and
   50  physical execution stays disabled. ROS mode never builds it.
   51  """
   52  
   53  from __future__ import annotations
   54  
   55  import threading
   56  from types import MappingProxyType
   57  from typing import Any, Optional
   58  
   59  from app.config.schema import FieldSpec
   60  from app.models.logs import NativeAudit
   61  from app.models.manipulation import ManipulationSnapshot
   62  from app.models.perception import PerceptionSnapshot
   63  from app.models.robot_api import RobotRuntimeStatus
   64  from app.models.runtime import RuntimeEvidence
   65  from app.models.safety import SafetyFact
   66  from app.models.sensors import SensorOrigin, SensorSnapshot
   67  from app.models.robots import (
   68      RobotDescriptor,
   69  )
   70  from app.robots.base import RobotAdapter
   71  from app.robots.capabilities import summary_from_support
   72  from app.robots.paths import NO_PATHS, AdapterAttachError, AdapterContext, RobotPaths, RuntimeNotReleasable
   73  from app.robots.unitree_r1.lifecycle import NO_SHUTDOWN_DETAIL, UnitreeStateReception, unitree_evidence, unitree_mock_evidence
   74  from app.robots.unitree_r1.mock_runtime import (
   75      SimulatedR1Robot,
   76      UnitreeMockReception,
   77      UnitreeMockTelemetry,
   78      load_joint_mapping,
   79  )
   80  from app.models.motions import PhysicalPrerequisite
   81  from app.robots.unitree_r1.motions import UnitreeMotionPath
   82  from app.services.physical_policy import PhysicalFacts
   83  from app.robots.unitree_r1.runtime import UnitreeR1RuntimeFactory
   84  from app.robots.unitree_r1.safety import unitree_safety_facts
   85  from app.robots.unitree_r1.sensors import unitree_sensor_snapshot
   86  from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig
   87  
   88  
   89  # The R1 runtime implements these areas; the dashboard does not use them yet.
   90  UNITREE_R1_SUPPORT = MappingProxyType({
   91      "telemetry": "integration_pending",
   92      "teleop": "integration_pending",
   93      # Implemented through R1CommandManager (simulation tested); hardware test later.
   94      "motions": "test_later",
   95      # Stage 23: mapped from a loaded runtime's state reader (contract tested); hardware test later.
   96      "sensors": "test_later",
   97      "perception": "unsupported",
   98      "navigation": "unsupported",
   99      # Stage 27: the R1 project has an arm action service (its own gates); no dashboard path yet.
  100      "manipulation": "integration_pending",
  101      "audio": "unsupported",
  102      "ai": "unsupported",
  103  })
  104  
  105  
  106  class UnitreeR1Adapter(RobotAdapter):
  107      """Shared-dashboard boundary for the Unitree R1 runtime."""
  108  
  109      capability_map = UNITREE_R1_SUPPORT
  110  
  111      def __init__(
  112          self,
  113          *,
  114          runtime_factory: Optional[UnitreeR1RuntimeFactory] = None,
  115          command_execution_enabled: bool = False,
  116          simulation: Optional[UnitreeSimulationConfig] = None,
  117          simulated_rpc: Optional[SimulatedR1Rpc] = None,
  118          mock: Optional[bool] = None,
  119      ) -> None:
  120          # Mock runtime allowed (mock mode only): by default for the production adapter, not for one
  121          # built around an injected runtime factory (those test the real R1Robot path).
  122          self._mock_allowed = (runtime_factory is None) if mock is None else bool(mock)
  123          self._simulation = simulation
  124          self._simulated_rpc = simulated_rpc
  125          # The motions path (Stage 19), built by bind() once the command guard exists.
  126          self._motions: Optional[UnitreeMotionPath] = None
  127          self._runtime_factory = runtime_factory if runtime_factory is not None else UnitreeR1RuntimeFactory()
  128          self._runtime: Any = None
  129          self._runtime_lock = threading.Lock()
  130  
  131          # Safety invariant:
  132          #
  133          # The registry creates this adapter with the default False value.
  134          # Merely selecting/loading the dashboard therefore cannot authorize
  135          # physical Unitree commands.
  136          self._command_execution_enabled = bool(
  137              command_execution_enabled
  138          )
  139  
  140      @property
  141      def descriptor(self) -> RobotDescriptor:
  142          return RobotDescriptor(
  143              id="unitree_r1",
  144              name="Unitree R1",
  145              manufacturer="Unitree Robotics",
  146              model="R1",
  147              workspace=str(self._runtime_factory.config().workspace),
  148              adapter="UnitreeR1Adapter",
  149  
  150              # Selectable for its motions path (Stage 19); other capabilities are pending.
  151              integration_state="available",
  152  
  153              capabilities=summary_from_support({key: self.capability_support(key) for key in self.capability_map}),
  154          )
  155  
  156      # ---- mock mode ---------------------------------------------------------
  157  
  158      def simulated_runtime(self, settings: Any) -> bool:
  159          """Mock mode hosts the simulated R1 (no process resources) next to the Booster mock."""
  160          return self._mock_allowed and bool(settings.mock_mode) and bool(getattr(settings, "unitree_r1_mock", False))
  161  
  162      @property
  163      def mock_active(self) -> bool:
  164          return isinstance(self._runtime, SimulatedR1Robot)
  165  
  166      def capability_support(self, key: str) -> Any:
  167          # The mock runtime provides a (simulated) telemetry path; every other area is unchanged.
  168          if key == "telemetry" and self.mock_active:
  169              return "supported"
  170          return super().capability_support(key)
  171  
  172      def attach(self, context: AdapterContext) -> RobotPaths:
  173          """Refused: Unitree has no dashboard paths, and this backend hosts one runtime.
  174  
  175          Never guesses a network interface and never constructs ``R1Robot``.
  176          """
  177          raise AdapterAttachError(
  178              "Unitree R1 cannot be attached: it has no dashboard telemetry or command paths yet, "
  179              "and a backend process attaches one robot runtime (Stage 01 gap G35, Stage 10)"
  180          )
  181  
  182      def bind(self, context: AdapterContext) -> None:
  183          """Build the motions path: it needs the command guard, not a runtime."""
  184          self._motions = UnitreeMotionPath(
  185              guard=context.active,
  186              source_dir=lambda: str(self._runtime_factory.config().source_dir),
  187              logs=context.logs,
  188              physical=context.physical,
  189              physical_facts=self.physical_facts,
  190              physical_dispatch=self.execute_command,
  191              simulation=self._simulation,
  192              rpc=self._simulated_rpc,
  193          )
  194          self._paths = RobotPaths(motions=self._motions, runtime=self._paths.runtime)
  195  
  196      def physical_facts(self) -> PhysicalFacts:
  197          """The R1 physical side from configuration and an already-loaded runtime only (never builds one)."""
  198          config = self._runtime_factory.config()
  199          configured = config.unavailable_reason() is None and config.initialize_dds
  200          status: dict[str, Any] = {}
  201          if self._runtime is not None:
  202              try:
  203                  status = dict(self._runtime.get_command_status())
  204              except Exception:  # noqa: BLE001 - unknown, never assumed met
  205                  status = {}
  206  
  207          def known(key: str) -> Optional[bool]:
  208              return bool(status[key]) if key in status else None
  209  
  210          return PhysicalFacts(
  211              supports_physical=True,
  212              backend_configured=configured,
  213              backend_detail=config.unavailable_reason() or ("DDS owned by this process" if config.initialize_dds else "DDS not owned by this process"),
  214              robot_prerequisites=(
  215                  PhysicalPrerequisite(key="commands_enabled", name="R1 commands enabled", ok=self.command_execution_enabled,
  216                                       detail="adapter command_execution_enabled (off in the registry)"),
  217                  PhysicalPrerequisite(key="runtime_loaded", name="R1Robot runtime loaded", ok=self.runtime_loaded),
  218                  PhysicalPrerequisite(key="initialized", name="R1 command client initialized", ok=known("initialized"),
  219                                       detail="from the loaded runtime" if status else "unknown: runtime not loaded"),
  220                  PhysicalPrerequisite(key="armed", name="R1 command session armed", ok=known("armed"),
  221                                       detail="from the loaded runtime" if status else "unknown: runtime not loaded"),
  222                  PhysicalPrerequisite(key="dds_owned", name="DDS owned by this process", ok=config.initialize_dds),
  223              ),
  224          )
  225  
  226      @property
  227      def motions(self) -> Optional[UnitreeMotionPath]:
  228          return self._motions
  229  
  230      # ---- runtime -----------------------------------------------------------
  231  
  232      @property
  233      def command_execution_enabled(self) -> bool:
  234          return self._command_execution_enabled
  235  
  236      @property
  237      def runtime_loaded(self) -> bool:
  238          return self._runtime is not None
  239  
  240      def get_runtime(self) -> Any:
  241          """Return the existing R1Robot facade, creating it once, lazily.
  242  
  243          Raises ``UnitreeRuntimeUnavailable`` (and stays unloaded) when no
  244          network interface is configured.
  245          """
  246          with self._runtime_lock:
  247              if self._runtime is None:
  248                  self._runtime = self._runtime_factory(
  249                      enable_commands=self._command_execution_enabled
  250                  )
  251              return self._runtime
  252  
  253      def _holds_process_resources(self) -> bool:
  254          """DDS initialized by this runtime's constructor, or the reader started."""
  255          runtime = self._runtime
  256          if runtime is None or self.mock_active:
  257              return False
  258          return bool(getattr(runtime, "initialize_dds", False) or getattr(runtime, "state_started", False))
  259  
  260      def runtime_status(self) -> RobotRuntimeStatus:
  261          """Typed status from adapter state and configuration only; never constructs R1Robot."""
  262          loaded = self.runtime_loaded
  263          config = self._runtime_factory.config()
  264          held = self._holds_process_resources()
  265          return RobotRuntimeStatus(
  266              loaded=loaded,
  267              attached=False,
  268              physical_commands_enabled=self.command_execution_enabled,
  269              detail=(
  270                  "Simulated R1 runtime loaded (mock mode; no DDS, no robot)"
  271                  if self.mock_active
  272                  else f"R1Robot runtime loaded ({config.describe()})"
  273                  if loaded
  274                  else f"R1Robot runtime not loaded (lazy; {config.describe()})"
  275              ),
  276              releasable=not held,
  277              release_detail=NO_SHUTDOWN_DETAIL if held else None,
  278              unavailable_reason=None if loaded else config.unavailable_reason(),
  279          )
  280  
  281      # ---- lifecycle (Stage 10; driven by RobotRuntimeManager only) ----------
  282  
  283      def load_runtime(self, context: AdapterContext) -> RobotPaths:
  284          """Build R1Robot once (factory, real signature) and expose state reception.
  285  
  286          No dashboard data or command path: telemetry, teleop and motions stay
  287          None (integration pending). ``paths.runtime`` starts state reception only.
  288  
  289          An injected data source (``context.feed``) asks for dashboard paths,
  290          which Unitree does not have: refused like ``attach()``, before any
  291          R1Robot is built.
  292          """
  293          if context.feed is not None:
  294              return self.attach(context)
  295          if self.simulated_runtime(context.settings):
  296              with self._runtime_lock:
  297                  runtime = SimulatedR1Robot(load_joint_mapping(self._runtime_factory.config().workspace))
  298                  self._runtime = runtime
  299                  self._paths = RobotPaths(telemetry=UnitreeMockTelemetry(runtime, self.capability_support),
  300                                           motions=self._motions, runtime=UnitreeMockReception(runtime))
  301              return self._paths
  302          runtime = self.get_runtime()
  303          self._paths = RobotPaths(motions=self._motions, runtime=UnitreeStateReception(runtime, self._runtime_factory.config()))
  304          return self._paths
  305  
  306      def release_runtime(self) -> None:
  307          """Drop an R1Robot that holds no DDS resources; refuse otherwise (G18)."""
  308          with self._runtime_lock:
  309              if self._runtime is None:
  310                  return
  311              if self._holds_process_resources():
  312                  raise RuntimeNotReleasable(NO_SHUTDOWN_DETAIL)
  313              self._runtime = None
  314              self._paths = RobotPaths(motions=self._motions) if self._motions is not None else NO_PATHS
  315  
  316      def runtime_evidence(self) -> RuntimeEvidence:
  317          """From the loaded runtime's own stream health, or configuration; never builds R1Robot."""
  318          if self.mock_active:
  319              return unitree_mock_evidence(self._runtime)
  320          return unitree_evidence(
  321              self._runtime,
  322              self._runtime_factory.config(),
  323              integration_pending=self.descriptor.integration_state == "integration_pending",
  324          )
  325  
  326      def sensor_snapshot(self) -> SensorSnapshot:
  327          """Sensors of an already loaded runtime with a started reader (Stage 23); never builds or starts one."""
  328          origin = SensorOrigin.MOCK if self.mock_active else SensorOrigin.ROBOT
  329          return unitree_sensor_snapshot(self._runtime, self.capability_support("sensors"), origin)
  330  
  331      def safety_facts(self) -> list[SafetyFact]:
  332          """R1 session facts of an already loaded runtime (Stage 24); never builds one."""
  333          return unitree_safety_facts(self._runtime)
  334  
  335      def config_fields(self) -> list[FieldSpec]:
  336          """Unitree-only configuration (Stage 31): environment-owned, read from the factory config; builds nothing."""
  337          from app.robots.unitree_r1.config import unitree_config_fields
  338  
  339          return unitree_config_fields(self._runtime_factory.config)
  340  
  341      def native_audit(self, limit: int = 200) -> NativeAudit:
  342          """The R1 project's own command audit files, read-only (Stage 30); no runtime, no DDS, nothing written."""
  343          from app.robots.unitree_r1.audit import read_unitree_audit
  344  
  345          return read_unitree_audit(self._runtime_factory.config().workspace, limit)
  346  
  347      def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -> ManipulationSnapshot:
  348          """R1 arm actions: integration pending (Stage 27); touches no runtime, DDS or arm action gate."""
  349          from app.robots.unitree_r1.manipulation import unitree_manipulation_snapshot
  350  
  351          return unitree_manipulation_snapshot(self.capability_support("manipulation"),
  352                                               perception if perception is not None else self.perception_snapshot())
  353  
  354      def get_runtime_status(self) -> dict[str, Any]:
  355          """Return dashboard-facing Unitree adapter status (dict form).
  356  
  357          This method deliberately does not instantiate R1Robot just to answer
  358          registry/status requests. The common backend uses ``runtime_status()``.
  359          """
  360  
  361          config = self._runtime_factory.config()
  362          status: dict[str, Any] = {
  363              "robot_id": "unitree_r1",
  364              "adapter": "UnitreeR1Adapter",
  365              "runtime_boundary": "R1Robot",
  366              "runtime_loaded": self.runtime_loaded,
  367              "command_execution_enabled": self.command_execution_enabled,
  368              "network_interface": config.network_interface,
  369              "initialize_dds": config.initialize_dds,
  370              "hardware_tested": False,
  371              "physical_execution": "test_later",
  372          }
  373  
  374          if not self.runtime_loaded:
  375              status["runtime_status"] = "not_loaded"
  376              return status
  377  
  378          status["runtime_status"] = "loaded"
  379          status["system"] = self._runtime.get_system_status()
  380          return status
  381  
  382      def execute_command(
  383          self,
  384          command: str,
  385          **kwargs: Any,
  386      ) -> Any:
  387          """Dispatch through the existing R1CommandManager (``R1Robot.command``).
  388  
  389          There is intentionally no SDK call and no dispatch table here.
  390  
  391          Commands are rejected before runtime creation unless this adapter was
  392          explicitly constructed with command_execution_enabled=True.
  393          """
  394  
  395          if not self.command_execution_enabled:
  396              raise PermissionError(
  397                  "Unitree R1 dashboard command execution "
  398                  "is disabled"
  399              )
  400  
  401          runtime = self.get_runtime()
  402  
  403          command_manager = getattr(
  404              runtime,
  405              "command",
  406              None,
  407          )
  408  
  409          execute = getattr(
  410              command_manager,
  411              "execute",
  412              None,
  413          )
  414  
  415          if not callable(
  416              execute
  417          ):
  418              raise RuntimeError(
  419                  "Unitree R1 runtime does not expose "
  420                  "R1CommandManager.execute() through runtime.command"
  421              )
  422  
  423          return execute(
  424              command,
  425              **kwargs,
  426          )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 common-dashboard adapter. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | This adapter is the boundary between the shared browser dashboard and the | Statement / continuation | Contributes This adapter is the boundary between the shared browser dashboard and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | already-developed Unitree R1 application runtime (``~/robot_project/unitree_r1``). | Statement / continuation | Contributes already-developed Unitree R1 application runtime (``~/robot_project/unitree_r1``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | Command chain (verified against the real source in Stage 09): | Statement / continuation | Contributes Command chain (verified against the real source in Stage 09): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | UnitreeR1Adapter.execute_command(name, **kwargs) | Statement / continuation | Contributes UnitreeR1Adapter.execute_command(name, **kwargs) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | -&gt; R1Robot                      (runtime.py factory, real signature) | Statement / continuation | Contributes -&gt; R1Robot (runtime.py factory, real signature) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | -&gt; R1Robot.command              R1CommandManager.execute(): the single | Statement / continuation | Contributes -&gt; R1Robot.command R1CommandManager.execute(): the single to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | application-level command authority | Statement / continuation | Contributes application-level command authority to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | -&gt; R1CommandManager.client      R1AuditedLocoClient (audit record per command) | Statement / continuation | Contributes -&gt; R1CommandManager.client R1AuditedLocoClient (audit record per command) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | -&gt; R1LocoClient                 execution gate: enable_commands ∧ initialized ∧ armed | Statement / continuation | Contributes -&gt; R1LocoClient execution gate: enable_commands ∧ initialized ∧ armed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | -&gt; unitree_sdk2py LocoClient    official high-level RPC | Statement / continuation | Contributes -&gt; unitree_sdk2py LocoClient official high-level RPC to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | -&gt; Unitree factory controller | Statement / continuation | Contributes -&gt; Unitree factory controller to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | Rules: | Statement / continuation | Contributes Rules: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | * No Unitree SDK is imported by the dashboard; ``R1Robot`` imports it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | * No custom motion, gait or balance controller, no joint or LowCmd path, no | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | second dispatcher: commands go to ``R1Robot.command.execute``. | Statement / continuation | Contributes second dispatcher: commands go to ``R1Robot.command.execute``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | * Runtime creation is lazy and happens once (``get_runtime``). Identity, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | capability and status queries never construct ``R1Robot``. | Statement / continuation | Contributes capability and status queries never construct ``R1Robot``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | * Command execution is disabled by default and cannot be enabled from the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | environment. A disabled command is refused before any runtime exists. | Statement / continuation | Contributes environment. A disabled command is refused before any runtime exists. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | * ``R1Robot.start()`` is a robot command (locomotion start), not a lifecycle | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | hook, and is never called. The runtime manager (Stage 10) loads the runtime | Statement / continuation | Contributes hook, and is never called. The runtime manager (Stage 10) loads the runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | with ``load_runtime()`` and starts only state reception | Statement / continuation | Contributes with ``load_runtime()`` and starts only state reception to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | (``lifecycle.UnitreeStateReception`` -&gt; ``start_state_reader()``), and only | Statement / continuation | Contributes (``lifecycle.UnitreeStateReception`` -&gt; ``start_state_reader()``), and only to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | when this process owns DDS. There is no shutdown: once DDS is initialized or | Statement / continuation | Contributes when this process owns DDS. There is no shutdown: once DDS is initialized or to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | the reader started, ``release_runtime()`` refuses (``RuntimeNotReleasable``). | Statement / continuation | Contributes the reader started, ``release_runtime()`` refuses (``RuntimeNotReleasable``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | Stage 19: Unitree is selectable (``available``) for its motions path, which | Statement / continuation | Contributes Stage 19: Unitree is selectable (``available``) for its motions path, which to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | exists without a runtime (``bind``): catalog, status and dry runs; simulated | Statement / continuation | Contributes exists without a runtime (``bind``): catalog, status and dry runs; simulated to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | commands run the real ``R1CommandManager`` chain with a simulated RPC | Statement / continuation | Contributes commands run the real ``R1CommandManager`` chain with a simulated RPC to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | (``motions.py``, ``simulation.py``). Physical commands stay disabled. | Statement / continuation | Contributes (``motions.py``, ``simulation.py``). Physical commands stay disabled. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | Stage 23: sensors are read from a loaded runtime's state reader | Statement / continuation | Contributes Stage 23: sensors are read from a loaded runtime's state reader to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | (``sensors.py``), never by building or starting one. Telemetry and teleop | Statement / continuation | Contributes (``sensors.py``), never by building or starting one. Telemetry and teleop to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | are still integration pending; ``attach()`` still refuses | Statement / continuation | Contributes are still integration pending; ``attach()`` still refuses to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | (no telemetry path), so a Booster-owned process never runs the Unitree | Statement / continuation | Contributes (no telemetry path), so a Booster-owned process never runs the Unitree to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | runtime and the Stage 10 guard refuses Unitree commands there. | Statement / continuation | Contributes runtime and the Stage 10 guard refuses Unitree commands there. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | Stage 27: manipulation is integration pending: the R1 project's arm action | Statement / continuation | Contributes Stage 27: manipulation is integration pending: the R1 project's arm action to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | service is reached only through its own gates; the dashboard has no path to | Statement / continuation | Contributes service is reached only through its own gates; the dashboard has no path to to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | it (``manipulation.py``, no catalog, no requests). | Statement / continuation | Contributes it (``manipulation.py``, no catalog, no requests). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | Mock mode (dual-robot dashboard): with ``DASHBOARD_MOCK_MODE`` and | Statement / continuation | Contributes Mock mode (dual-robot dashboard): with ``DASHBOARD_MOCK_MODE`` and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | ``DASHBOARD_UNITREE_R1_MOCK`` the runtime manager loads a simulated R1 | Statement / continuation | Contributes ``DASHBOARD_UNITREE_R1_MOCK`` the runtime manager loads a simulated R1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | (``mock_runtime.SimulatedR1Robot``) next to the Booster mock instead of | Statement / continuation | Contributes (``mock_runtime.SimulatedR1Robot``) next to the Booster mock instead of to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | ``R1Robot``: R1-shaped telemetry, sensors and safety facts, all labelled MOCK. | Statement / continuation | Contributes ``R1Robot``: R1-shaped telemetry, sensors and safety facts, all labelled MOCK. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | No DDS, no SDK, no robot; teleop and manipulation stay integration pending and | Statement / continuation | Contributes No DDS, no SDK, no robot; teleop and manipulation stay integration pending and to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | physical execution stays disabled. ROS mode never builds it. | Statement / continuation | Contributes physical execution stays disabled. ROS mode never builds it. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 56 | from types import MappingProxyType | Python import | from types import MappingProxyType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 57 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | from app.config.schema import FieldSpec | Python import | from app.config.schema import FieldSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 60 | from app.models.logs import NativeAudit | Python import | from app.models.logs import NativeAudit | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 61 | from app.models.manipulation import ManipulationSnapshot | Python import | from app.models.manipulation import ManipulationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 62 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 63 | from app.models.robot_api import RobotRuntimeStatus | Python import | from app.models.robot_api import RobotRuntimeStatus | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 64 | from app.models.runtime import RuntimeEvidence | Python import | from app.models.runtime import RuntimeEvidence | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 65 | from app.models.safety import SafetyFact | Python import | from app.models.safety import SafetyFact | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 66 | from app.models.sensors import SensorOrigin, SensorSnapshot | Python import | from app.models.sensors import SensorOrigin, SensorSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 67 | from app.models.robots import ( | Python import | from app.models.robots import RobotDescriptor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 68 | RobotDescriptor, | Statement / continuation | Contributes RobotDescriptor, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | from app.robots.base import RobotAdapter | Python import | from app.robots.base import RobotAdapter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 71 | from app.robots.capabilities import summary_from_support | Python import | from app.robots.capabilities import summary_from_support | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 72 | from app.robots.paths import NO_PATHS, AdapterAttachError, AdapterContext, RobotPaths, RuntimeNotReleasable | Python import | from app.robots.paths import NO_PATHS, AdapterAttachError, AdapterContext, RobotPaths, RuntimeNotReleasable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 73 | from app.robots.unitree_r1.lifecycle import NO_SHUTDOWN_DETAIL, UnitreeStateReception, unitree_evidence, unitree_mock_evidence | Python import | from app.robots.unitree_r1.lifecycle import NO_SHUTDOWN_DETAIL, UnitreeStateReception, unitree_evidence, unitree_mock_evidence | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 74 | from app.robots.unitree_r1.mock_runtime import ( | Python import | from app.robots.unitree_r1.mock_runtime import SimulatedR1Robot, UnitreeMockReception, UnitreeMockTelemetry, load_joint_mapping | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 75 | SimulatedR1Robot, | Statement / continuation | Contributes SimulatedR1Robot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | UnitreeMockReception, | Statement / continuation | Contributes UnitreeMockReception, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | UnitreeMockTelemetry, | Statement / continuation | Contributes UnitreeMockTelemetry, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | load_joint_mapping, | Statement / continuation | Contributes load_joint_mapping, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | from app.models.motions import PhysicalPrerequisite | Python import | from app.models.motions import PhysicalPrerequisite | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 81 | from app.robots.unitree_r1.motions import UnitreeMotionPath | Python import | from app.robots.unitree_r1.motions import UnitreeMotionPath | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 82 | from app.services.physical_policy import PhysicalFacts | Python import | from app.services.physical_policy import PhysicalFacts | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 83 | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeFactory | Python import | from app.robots.unitree_r1.runtime import UnitreeR1RuntimeFactory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 84 | from app.robots.unitree_r1.safety import unitree_safety_facts | Python import | from app.robots.unitree_r1.safety import unitree_safety_facts | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 85 | from app.robots.unitree_r1.sensors import unitree_sensor_snapshot | Python import | from app.robots.unitree_r1.sensors import unitree_sensor_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 86 | from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig | Python import | from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | # The R1 runtime implements these areas; the dashboard does not use them yet. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | UNITREE_R1_SUPPORT = MappingProxyType({ | Assignment / annotation | Updates UNITREE_R1_SUPPORT from MappingProxyType({'telemetry': 'integration_pending', 'teleop': 'integration_pending', 'motions': 'test_later', 'sensors': 'test_later', 'perception': 'unsuppo…. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_R1_SUPPORT |
| 91 | "telemetry": "integration_pending", | Statement / continuation | Contributes "telemetry": "integration_pending", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | "teleop": "integration_pending", | Statement / continuation | Contributes "teleop": "integration_pending", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | # Implemented through R1CommandManager (simulation tested); hardware test later. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | "motions": "test_later", | Statement / continuation | Contributes "motions": "test_later", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | # Stage 23: mapped from a loaded runtime's state reader (contract tested); hardware test later. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | "sensors": "test_later", | Statement / continuation | Contributes "sensors": "test_later", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | "perception": "unsupported", | Statement / continuation | Contributes "perception": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | "navigation": "unsupported", | Statement / continuation | Contributes "navigation": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | # Stage 27: the R1 project has an arm action service (its own gates); no dashboard path yet. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | "manipulation": "integration_pending", | Statement / continuation | Contributes "manipulation": "integration_pending", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | "audio": "unsupported", | Statement / continuation | Contributes "audio": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | "ai": "unsupported", | Statement / continuation | Contributes "ai": "unsupported", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | class UnitreeR1Adapter(RobotAdapter): | Class definition | Binds UnitreeR1Adapter with bases RobotAdapter. | Class body is evaluated when the definition is reached. | UnitreeR1Adapter |
| 107 | """Shared-dashboard boundary for the Unitree R1 runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | capability_map = UNITREE_R1_SUPPORT | Assignment / annotation | Updates capability_map from UNITREE_R1_SUPPORT. | Evaluated in UnitreeR1Adapter; state changes may affect later calls. | capability_map |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def __init__( | Function definition | Binds __init__ with arguments self, *, runtime_factory: Optional[UnitreeR1RuntimeFactory]=None, command_execution_enabled: bool=False, simulation: Optional[Uni… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 112 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 113 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 114 | runtime_factory: Optional[UnitreeR1RuntimeFactory] = None, | Statement / continuation | Contributes runtime_factory: Optional[UnitreeR1RuntimeFactory] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 115 | command_execution_enabled: bool = False, | Statement / continuation | Contributes command_execution_enabled: bool = False, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 116 | simulation: Optional[UnitreeSimulationConfig] = None, | Statement / continuation | Contributes simulation: Optional[UnitreeSimulationConfig] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 117 | simulated_rpc: Optional[SimulatedR1Rpc] = None, | Statement / continuation | Contributes simulated_rpc: Optional[SimulatedR1Rpc] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 118 | mock: Optional[bool] = None, | Statement / continuation | Contributes mock: Optional[bool] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 119 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 120 | # Mock runtime allowed (mock mode only): by default for the production adapter, not for one | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | # built around an injected runtime factory (those test the real R1Robot path). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | self._mock_allowed = (runtime_factory is None) if mock is None else bool(mock) | Assignment / annotation | Updates self._mock_allowed from runtime_factory is None if mock is None else bool(mock). | Evaluated in UnitreeR1Adapter.__init__; state changes may affect later calls. | self._mock_allowed |
| 123 | self._simulation = simulation | Assignment / annotation | Updates self._simulation from simulation. | Evaluated in UnitreeR1Adapter.__init__; state changes may affect later calls. | self._simulation |
| 124 | self._simulated_rpc = simulated_rpc | Assignment / annotation | Updates self._simulated_rpc from simulated_rpc. | Evaluated in UnitreeR1Adapter.__init__; state changes may affect later calls. | self._simulated_rpc |
| 125 | # The motions path (Stage 19), built by bind() once the command guard exists. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | self._motions: Optional[UnitreeMotionPath] = None | Assignment / annotation | Updates self._motions from None. | Evaluated in UnitreeR1Adapter.__init__; state changes may affect later calls. | self._motions |
| 127 | self._runtime_factory = runtime_factory if runtime_factory is not None else UnitreeR1RuntimeFactory() | Assignment / annotation | Updates self._runtime_factory from runtime_factory if runtime_factory is not None else UnitreeR1RuntimeFactory(). | Evaluated in UnitreeR1Adapter.__init__; state changes may affect later calls. | self._runtime_factory |
| 128 | self._runtime: Any = None | Assignment / annotation | Updates self._runtime from None. | Evaluated in UnitreeR1Adapter.__init__; state changes may affect later calls. | self._runtime |
| 129 | self._runtime_lock = threading.Lock() | Assignment / annotation | Updates self._runtime_lock from threading.Lock(). | Evaluated in UnitreeR1Adapter.__init__; state changes may affect later calls. | self._runtime_lock |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | # Safety invariant: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | # The registry creates this adapter with the default False value. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | # Merely selecting/loading the dashboard therefore cannot authorize | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | # physical Unitree commands. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 136 | self._command_execution_enabled = bool( | Assignment / annotation | Updates self._command_execution_enabled from bool(command_execution_enabled). | Evaluated in UnitreeR1Adapter.__init__; state changes may affect later calls. | self._command_execution_enabled |
| 137 | command_execution_enabled | Statement / continuation | Contributes command_execution_enabled to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.__init__; effects depend on adjacent lines. | Enclosing construct |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter; effects depend on adjacent lines. | Enclosing construct |
| 141 | def descriptor(self) -&gt; RobotDescriptor: | Function definition | Binds descriptor with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | descriptor |
| 142 | return RobotDescriptor( | Return | Exits with RobotDescriptor(id='unitree_r1', name='Unitree R1', manufacturer='Unitree Robotics', model='R1', workspace=str(self._runtime_factory.config().wo…. | Control and any result return to the caller. | Caller |
| 143 | id="unitree_r1", | Statement / continuation | Contributes id="unitree_r1", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 144 | name="Unitree R1", | Statement / continuation | Contributes name="Unitree R1", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 145 | manufacturer="Unitree Robotics", | Statement / continuation | Contributes manufacturer="Unitree Robotics", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 146 | model="R1", | Statement / continuation | Contributes model="R1", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 147 | workspace=str(self._runtime_factory.config().workspace), | Function or method call | Applies str to self._runtime_factory.config().workspace. | Runs when UnitreeR1Adapter.descriptor reaches the expression. | str |
| 148 | adapter="UnitreeR1Adapter", | Statement / continuation | Contributes adapter="UnitreeR1Adapter", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | # Selectable for its motions path (Stage 19); other capabilities are pending. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | integration_state="available", | Statement / continuation | Contributes integration_state="available", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.descriptor; effects depend on adjacent lines. | Enclosing construct |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | capabilities=summary_from_support({key: self.capability_support(key) for key in self.capability_map}), | Function or method call | Applies summary_from_support to {key: self.capability_support(key) for key in self.capability_map}. | Runs when UnitreeR1Adapter.descriptor reaches the expression. | summary_from_support |
| 154 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | # ---- mock mode --------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | def simulated_runtime(self, settings: Any) -&gt; bool: | Function definition | Binds simulated_runtime with arguments self, settings: Any . | Defines the callable during module or class initialization; body runs on invocation. | simulated_runtime |
| 159 | """Mock mode hosts the simulated R1 (no process resources) next to the Booster mock.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 160 | return self._mock_allowed and bool(settings.mock_mode) and bool(getattr(settings, "unitree_r1_mock", False)) | Return | Exits with self._mock_allowed and bool(settings.mock_mode) and bool(getattr(settings, 'unitree_r1_mock', False)). | Control and any result return to the caller. | Caller |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter; effects depend on adjacent lines. | Enclosing construct |
| 163 | def mock_active(self) -&gt; bool: | Function definition | Binds mock_active with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | mock_active |
| 164 | return isinstance(self._runtime, SimulatedR1Robot) | Return | Exits with isinstance(self._runtime, SimulatedR1Robot). | Control and any result return to the caller. | Caller |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | def capability_support(self, key: str) -&gt; Any: | Function definition | Binds capability_support with arguments self, key: str . | Defines the callable during module or class initialization; body runs on invocation. | capability_support |
| 167 | # The mock runtime provides a (simulated) telemetry path; every other area is unchanged. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 168 | if key == "telemetry" and self.mock_active: | Conditional | Checks key == 'telemetry' and self.mock_active. | Only the matching branch executes in UnitreeR1Adapter.capability_support. | Branch body |
| 169 | return "supported" | Return | Exits with 'supported'. | Control and any result return to the caller. | Caller |
| 170 | return super().capability_support(key) | Return | Exits with super().capability_support(key). | Control and any result return to the caller. | Caller |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | def attach(self, context: AdapterContext) -&gt; RobotPaths: | Function definition | Binds attach with arguments self, context: AdapterContext . | Defines the callable during module or class initialization; body runs on invocation. | attach |
| 173 | """Refused: Unitree has no dashboard paths, and this backend hosts one runtime. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | Never guesses a network interface and never constructs ``R1Robot``. | Statement / continuation | Contributes Never guesses a network interface and never constructs ``R1Robot``. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 176 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 177 | raise AdapterAttachError( | Exception | Raises AdapterAttachError('Unitree R1 cannot be attached: it has no dashboard telemetry or command paths yet, and a backend process attaches one robot …. | Unwinds until a compatible handler catches it. | Exception handlers |
| 178 | "Unitree R1 cannot be attached: it has no dashboard telemetry or command paths yet, " | Statement / continuation | Contributes "Unitree R1 cannot be attached: it has no dashboard telemetry or command paths yet, " to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 179 | "and a backend process attaches one robot runtime (Stage 01 gap G35, Stage 10)" | Statement / continuation | Contributes "and a backend process attaches one robot runtime (Stage 01 gap G35, Stage 10)" to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.attach; effects depend on adjacent lines. | Enclosing construct |
| 180 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | def bind(self, context: AdapterContext) -&gt; None: | Function definition | Binds bind with arguments self, context: AdapterContext . | Defines the callable during module or class initialization; body runs on invocation. | bind |
| 183 | """Build the motions path: it needs the command guard, not a runtime.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 184 | self._motions = UnitreeMotionPath( | Assignment / annotation | Updates self._motions from UnitreeMotionPath(guard=context.active, source_dir=lambda: str(self._runtime_factory.config().source_dir), logs=context.logs, physical=context.physical, physic…. | Evaluated in UnitreeR1Adapter.bind; state changes may affect later calls. | self._motions |
| 185 | guard=context.active, | Statement / continuation | Contributes guard=context.active, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 186 | source_dir=lambda: str(self._runtime_factory.config().source_dir), | Function or method call | Applies str to self._runtime_factory.config().source_dir. | Runs when UnitreeR1Adapter.bind reaches the expression. | str |
| 187 | logs=context.logs, | Statement / continuation | Contributes logs=context.logs, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 188 | physical=context.physical, | Statement / continuation | Contributes physical=context.physical, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 189 | physical_facts=self.physical_facts, | Statement / continuation | Contributes physical_facts=self.physical_facts, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 190 | physical_dispatch=self.execute_command, | Statement / continuation | Contributes physical_dispatch=self.execute_command, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 191 | simulation=self._simulation, | Statement / continuation | Contributes simulation=self._simulation, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 192 | rpc=self._simulated_rpc, | Statement / continuation | Contributes rpc=self._simulated_rpc, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.bind; effects depend on adjacent lines. | Enclosing construct |
| 193 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | self._paths = RobotPaths(motions=self._motions, runtime=self._paths.runtime) | Assignment / annotation | Updates self._paths from RobotPaths(motions=self._motions, runtime=self._paths.runtime). | Evaluated in UnitreeR1Adapter.bind; state changes may affect later calls. | self._paths |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | def physical_facts(self) -&gt; PhysicalFacts: | Function definition | Binds physical_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | physical_facts |
| 197 | """The R1 physical side from configuration and an already-loaded runtime only (never builds one).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 198 | config = self._runtime_factory.config() | Assignment / annotation | Updates config from self._runtime_factory.config(). | Evaluated in UnitreeR1Adapter.physical_facts; state changes may affect later calls. | config |
| 199 | configured = config.unavailable_reason() is None and config.initialize_dds | Assignment / annotation | Updates configured from config.unavailable_reason() is None and config.initialize_dds. | Evaluated in UnitreeR1Adapter.physical_facts; state changes may affect later calls. | configured |
| 200 | status: dict[str, Any] = {} | Assignment / annotation | Updates status from {}. | Evaluated in UnitreeR1Adapter.physical_facts; state changes may affect later calls. | status |
| 201 | if self._runtime is not None: | Conditional | Checks self._runtime is not None. | Only the matching branch executes in UnitreeR1Adapter.physical_facts. | Branch body |
| 202 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 203 | status = dict(self._runtime.get_command_status()) | Assignment / annotation | Updates status from dict(self._runtime.get_command_status()). | Evaluated in UnitreeR1Adapter.physical_facts; state changes may affect later calls. | status |
| 204 | except Exception:  # noqa: BLE001 - unknown, never assumed met | Statement / continuation | Contributes except Exception: # noqa: BLE001 - unknown, never assumed met to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 205 | status = {} | Assignment / annotation | Updates status from {}. | Evaluated in UnitreeR1Adapter.physical_facts; state changes may affect later calls. | status |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | def known(key: str) -&gt; Optional[bool]: | Function definition | Binds known with arguments key: str . | Defines the callable during module or class initialization; body runs on invocation. | known |
| 208 | return bool(status[key]) if key in status else None | Return | Exits with bool(status[key]) if key in status else None. | Control and any result return to the caller. | Caller |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | return PhysicalFacts( | Return | Exits with PhysicalFacts(supports_physical=True, backend_configured=configured, backend_detail=config.unavailable_reason() or ('DDS owned by this process' …. | Control and any result return to the caller. | Caller |
| 211 | supports_physical=True, | Statement / continuation | Contributes supports_physical=True, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 212 | backend_configured=configured, | Statement / continuation | Contributes backend_configured=configured, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 213 | backend_detail=config.unavailable_reason() or ("DDS owned by this process" if config.initialize_dds else "DDS not owned by this process"), | Function or method call | Applies config.unavailable_reason to the configured arguments. | Runs when UnitreeR1Adapter.physical_facts reaches the expression. | config.unavailable_reason |
| 214 | robot_prerequisites=( | Statement / continuation | Contributes robot_prerequisites=( to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 215 | PhysicalPrerequisite(key="commands_enabled", name="R1 commands enabled", ok=self.command_execution_enabled, | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when UnitreeR1Adapter.physical_facts reaches the expression. | PhysicalPrerequisite |
| 216 | detail="adapter command_execution_enabled (off in the registry)"), | Statement / continuation | Contributes detail="adapter command_execution_enabled (off in the registry)"), to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 217 | PhysicalPrerequisite(key="runtime_loaded", name="R1Robot runtime loaded", ok=self.runtime_loaded), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when UnitreeR1Adapter.physical_facts reaches the expression. | PhysicalPrerequisite |
| 218 | PhysicalPrerequisite(key="initialized", name="R1 command client initialized", ok=known("initialized"), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when UnitreeR1Adapter.physical_facts reaches the expression. | PhysicalPrerequisite |
| 219 | detail="from the loaded runtime" if status else "unknown: runtime not loaded"), | Statement / continuation | Contributes detail="from the loaded runtime" if status else "unknown: runtime not loaded"), to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 220 | PhysicalPrerequisite(key="armed", name="R1 command session armed", ok=known("armed"), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when UnitreeR1Adapter.physical_facts reaches the expression. | PhysicalPrerequisite |
| 221 | detail="from the loaded runtime" if status else "unknown: runtime not loaded"), | Statement / continuation | Contributes detail="from the loaded runtime" if status else "unknown: runtime not loaded"), to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.physical_facts; effects depend on adjacent lines. | Enclosing construct |
| 222 | PhysicalPrerequisite(key="dds_owned", name="DDS owned by this process", ok=config.initialize_dds), | Function or method call | Applies PhysicalPrerequisite to the configured arguments. | Runs when UnitreeR1Adapter.physical_facts reaches the expression. | PhysicalPrerequisite |
| 223 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter; effects depend on adjacent lines. | Enclosing construct |
| 227 | def motions(self) -&gt; Optional[UnitreeMotionPath]: | Function definition | Binds motions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | motions |
| 228 | return self._motions | Return | Exits with self._motions. | Control and any result return to the caller. | Caller |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | # ---- runtime ----------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter; effects depend on adjacent lines. | Enclosing construct |
| 233 | def command_execution_enabled(self) -&gt; bool: | Function definition | Binds command_execution_enabled with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | command_execution_enabled |
| 234 | return self._command_execution_enabled | Return | Exits with self._command_execution_enabled. | Control and any result return to the caller. | Caller |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter; effects depend on adjacent lines. | Enclosing construct |
| 237 | def runtime_loaded(self) -&gt; bool: | Function definition | Binds runtime_loaded with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | runtime_loaded |
| 238 | return self._runtime is not None | Return | Exits with self._runtime is not None. | Control and any result return to the caller. | Caller |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | def get_runtime(self) -&gt; Any: | Function definition | Binds get_runtime with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_runtime |
| 241 | """Return the existing R1Robot facade, creating it once, lazily. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | Raises ``UnitreeRuntimeUnavailable`` (and stays unloaded) when no | Statement / continuation | Contributes Raises ``UnitreeRuntimeUnavailable`` (and stays unloaded) when no to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime; effects depend on adjacent lines. | Enclosing construct |
| 244 | network interface is configured. | Statement / continuation | Contributes network interface is configured. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime; effects depend on adjacent lines. | Enclosing construct |
| 245 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime; effects depend on adjacent lines. | Enclosing construct |
| 246 | with self._runtime_lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 247 | if self._runtime is None: | Conditional | Checks self._runtime is None. | Only the matching branch executes in UnitreeR1Adapter.get_runtime. | Branch body |
| 248 | self._runtime = self._runtime_factory( | Assignment / annotation | Updates self._runtime from self._runtime_factory(enable_commands=self._command_execution_enabled). | Evaluated in UnitreeR1Adapter.get_runtime; state changes may affect later calls. | self._runtime |
| 249 | enable_commands=self._command_execution_enabled | Statement / continuation | Contributes enable_commands=self._command_execution_enabled to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime; effects depend on adjacent lines. | Enclosing construct |
| 250 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | return self._runtime | Return | Exits with self._runtime. | Control and any result return to the caller. | Caller |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | def _holds_process_resources(self) -&gt; bool: | Function definition | Binds _holds_process_resources with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _holds_process_resources |
| 254 | """DDS initialized by this runtime's constructor, or the reader started.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 255 | runtime = self._runtime | Assignment / annotation | Updates runtime from self._runtime. | Evaluated in UnitreeR1Adapter._holds_process_resources; state changes may affect later calls. | runtime |
| 256 | if runtime is None or self.mock_active: | Conditional | Checks runtime is None or self.mock_active. | Only the matching branch executes in UnitreeR1Adapter._holds_process_resources. | Branch body |
| 257 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 258 | return bool(getattr(runtime, "initialize_dds", False) or getattr(runtime, "state_started", False)) | Return | Exits with bool(getattr(runtime, 'initialize_dds', False) or getattr(runtime, 'state_started', False)). | Control and any result return to the caller. | Caller |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | def runtime_status(self) -&gt; RobotRuntimeStatus: | Function definition | Binds runtime_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | runtime_status |
| 261 | """Typed status from adapter state and configuration only; never constructs R1Robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 262 | loaded = self.runtime_loaded | Assignment / annotation | Updates loaded from self.runtime_loaded. | Evaluated in UnitreeR1Adapter.runtime_status; state changes may affect later calls. | loaded |
| 263 | config = self._runtime_factory.config() | Assignment / annotation | Updates config from self._runtime_factory.config(). | Evaluated in UnitreeR1Adapter.runtime_status; state changes may affect later calls. | config |
| 264 | held = self._holds_process_resources() | Assignment / annotation | Updates held from self._holds_process_resources(). | Evaluated in UnitreeR1Adapter.runtime_status; state changes may affect later calls. | held |
| 265 | return RobotRuntimeStatus( | Return | Exits with RobotRuntimeStatus(loaded=loaded, attached=False, physical_commands_enabled=self.command_execution_enabled, detail='Simulated R1 runtime loaded …. | Control and any result return to the caller. | Caller |
| 266 | loaded=loaded, | Statement / continuation | Contributes loaded=loaded, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 267 | attached=False, | Statement / continuation | Contributes attached=False, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 268 | physical_commands_enabled=self.command_execution_enabled, | Statement / continuation | Contributes physical_commands_enabled=self.command_execution_enabled, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 269 | detail=( | Statement / continuation | Contributes detail=( to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 270 | "Simulated R1 runtime loaded (mock mode; no DDS, no robot)" | Statement / continuation | Contributes "Simulated R1 runtime loaded (mock mode; no DDS, no robot)" to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 271 | if self.mock_active | Statement / continuation | Contributes if self.mock_active to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 272 | else f"R1Robot runtime loaded ({config.describe()})" | Function or method call | Applies config.describe to the configured arguments. | Runs when UnitreeR1Adapter.runtime_status reaches the expression. | config.describe |
| 273 | if loaded | Statement / continuation | Contributes if loaded to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 274 | else f"R1Robot runtime not loaded (lazy; {config.describe()})" | Function or method call | Applies config.describe to the configured arguments. | Runs when UnitreeR1Adapter.runtime_status reaches the expression. | config.describe |
| 275 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | releasable=not held, | Statement / continuation | Contributes releasable=not held, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 277 | release_detail=NO_SHUTDOWN_DETAIL if held else None, | Statement / continuation | Contributes release_detail=NO_SHUTDOWN_DETAIL if held else None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 278 | unavailable_reason=None if loaded else config.unavailable_reason(), | Function or method call | Applies config.unavailable_reason to the configured arguments. | Runs when UnitreeR1Adapter.runtime_status reaches the expression. | config.unavailable_reason |
| 279 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | # ---- lifecycle (Stage 10; driven by RobotRuntimeManager only) ---------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | def load_runtime(self, context: AdapterContext) -&gt; RobotPaths: | Function definition | Binds load_runtime with arguments self, context: AdapterContext . | Defines the callable during module or class initialization; body runs on invocation. | load_runtime |
| 284 | """Build R1Robot once (factory, real signature) and expose state reception. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | No dashboard data or command path: telemetry, teleop and motions stay | Statement / continuation | Contributes No dashboard data or command path: telemetry, teleop and motions stay to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 287 | None (integration pending). ``paths.runtime`` starts state reception only. | Statement / continuation | Contributes None (integration pending). ``paths.runtime`` starts state reception only. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | An injected data source (``context.feed``) asks for dashboard paths, | Statement / continuation | Contributes An injected data source (``context.feed``) asks for dashboard paths, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 290 | which Unitree does not have: refused like ``attach()``, before any | Statement / continuation | Contributes which Unitree does not have: refused like ``attach()``, before any to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 291 | R1Robot is built. | Statement / continuation | Contributes R1Robot is built. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 292 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.load_runtime; effects depend on adjacent lines. | Enclosing construct |
| 293 | if context.feed is not None: | Conditional | Checks context.feed is not None. | Only the matching branch executes in UnitreeR1Adapter.load_runtime. | Branch body |
| 294 | return self.attach(context) | Return | Exits with self.attach(context). | Control and any result return to the caller. | Caller |
| 295 | if self.simulated_runtime(context.settings): | Conditional | Checks self.simulated_runtime(context.settings). | Only the matching branch executes in UnitreeR1Adapter.load_runtime. | Branch body |
| 296 | with self._runtime_lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 297 | runtime = SimulatedR1Robot(load_joint_mapping(self._runtime_factory.config().workspace)) | Assignment / annotation | Updates runtime from SimulatedR1Robot(load_joint_mapping(self._runtime_factory.config().workspace)). | Evaluated in UnitreeR1Adapter.load_runtime; state changes may affect later calls. | runtime |
| 298 | self._runtime = runtime | Assignment / annotation | Updates self._runtime from runtime. | Evaluated in UnitreeR1Adapter.load_runtime; state changes may affect later calls. | self._runtime |
| 299 | self._paths = RobotPaths(telemetry=UnitreeMockTelemetry(runtime, self.capability_support), | Assignment / annotation | Updates self._paths from RobotPaths(telemetry=UnitreeMockTelemetry(runtime, self.capability_support), motions=self._motions, runtime=UnitreeMockReception(runtime)). | Evaluated in UnitreeR1Adapter.load_runtime; state changes may affect later calls. | self._paths |
| 300 | motions=self._motions, runtime=UnitreeMockReception(runtime)) | Function or method call | Applies UnitreeMockReception to runtime. | Runs when UnitreeR1Adapter.load_runtime reaches the expression. | UnitreeMockReception |
| 301 | return self._paths | Return | Exits with self._paths. | Control and any result return to the caller. | Caller |
| 302 | runtime = self.get_runtime() | Assignment / annotation | Updates runtime from self.get_runtime(). | Evaluated in UnitreeR1Adapter.load_runtime; state changes may affect later calls. | runtime |
| 303 | self._paths = RobotPaths(motions=self._motions, runtime=UnitreeStateReception(runtime, self._runtime_factory.config())) | Assignment / annotation | Updates self._paths from RobotPaths(motions=self._motions, runtime=UnitreeStateReception(runtime, self._runtime_factory.config())). | Evaluated in UnitreeR1Adapter.load_runtime; state changes may affect later calls. | self._paths |
| 304 | return self._paths | Return | Exits with self._paths. | Control and any result return to the caller. | Caller |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | def release_runtime(self) -&gt; None: | Function definition | Binds release_runtime with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | release_runtime |
| 307 | """Drop an R1Robot that holds no DDS resources; refuse otherwise (G18).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 308 | with self._runtime_lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 309 | if self._runtime is None: | Conditional | Checks self._runtime is None. | Only the matching branch executes in UnitreeR1Adapter.release_runtime. | Branch body |
| 310 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 311 | if self._holds_process_resources(): | Conditional | Checks self._holds_process_resources(). | Only the matching branch executes in UnitreeR1Adapter.release_runtime. | Branch body |
| 312 | raise RuntimeNotReleasable(NO_SHUTDOWN_DETAIL) | Exception | Raises RuntimeNotReleasable(NO_SHUTDOWN_DETAIL). | Unwinds until a compatible handler catches it. | Exception handlers |
| 313 | self._runtime = None | Assignment / annotation | Updates self._runtime from None. | Evaluated in UnitreeR1Adapter.release_runtime; state changes may affect later calls. | self._runtime |
| 314 | self._paths = RobotPaths(motions=self._motions) if self._motions is not None else NO_PATHS | Assignment / annotation | Updates self._paths from RobotPaths(motions=self._motions) if self._motions is not None else NO_PATHS. | Evaluated in UnitreeR1Adapter.release_runtime; state changes may affect later calls. | self._paths |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | def runtime_evidence(self) -&gt; RuntimeEvidence: | Function definition | Binds runtime_evidence with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | runtime_evidence |
| 317 | """From the loaded runtime's own stream health, or configuration; never builds R1Robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 318 | if self.mock_active: | Conditional | Checks self.mock_active. | Only the matching branch executes in UnitreeR1Adapter.runtime_evidence. | Branch body |
| 319 | return unitree_mock_evidence(self._runtime) | Return | Exits with unitree_mock_evidence(self._runtime). | Control and any result return to the caller. | Caller |
| 320 | return unitree_evidence( | Return | Exits with unitree_evidence(self._runtime, self._runtime_factory.config(), integration_pending=self.descriptor.integration_state == 'integration_pending'). | Control and any result return to the caller. | Caller |
| 321 | self._runtime, | Statement / continuation | Contributes self._runtime, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_evidence; effects depend on adjacent lines. | Enclosing construct |
| 322 | self._runtime_factory.config(), | Function or method call | Applies self._runtime_factory.config to the configured arguments. | Runs when UnitreeR1Adapter.runtime_evidence reaches the expression. | self._runtime_factory.config |
| 323 | integration_pending=self.descriptor.integration_state == "integration_pending", | Statement / continuation | Contributes integration_pending=self.descriptor.integration_state == "integration_pending", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.runtime_evidence; effects depend on adjacent lines. | Enclosing construct |
| 324 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | def sensor_snapshot(self) -&gt; SensorSnapshot: | Function definition | Binds sensor_snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sensor_snapshot |
| 327 | """Sensors of an already loaded runtime with a started reader (Stage 23); never builds or starts one.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 328 | origin = SensorOrigin.MOCK if self.mock_active else SensorOrigin.ROBOT | Assignment / annotation | Updates origin from SensorOrigin.MOCK if self.mock_active else SensorOrigin.ROBOT. | Evaluated in UnitreeR1Adapter.sensor_snapshot; state changes may affect later calls. | origin |
| 329 | return unitree_sensor_snapshot(self._runtime, self.capability_support("sensors"), origin) | Return | Exits with unitree_sensor_snapshot(self._runtime, self.capability_support('sensors'), origin). | Control and any result return to the caller. | Caller |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | def safety_facts(self) -&gt; list[SafetyFact]: | Function definition | Binds safety_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | safety_facts |
| 332 | """R1 session facts of an already loaded runtime (Stage 24); never builds one.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 333 | return unitree_safety_facts(self._runtime) | Return | Exits with unitree_safety_facts(self._runtime). | Control and any result return to the caller. | Caller |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | def config_fields(self) -&gt; list[FieldSpec]: | Function definition | Binds config_fields with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | config_fields |
| 336 | """Unitree-only configuration (Stage 31): environment-owned, read from the factory config; builds nothing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 337 | from app.robots.unitree_r1.config import unitree_config_fields | Python import | from app.robots.unitree_r1.config import unitree_config_fields | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 339 | return unitree_config_fields(self._runtime_factory.config) | Return | Exits with unitree_config_fields(self._runtime_factory.config). | Control and any result return to the caller. | Caller |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | def native_audit(self, limit: int = 200) -&gt; NativeAudit: | Function definition | Binds native_audit with arguments self, limit: int=200 . | Defines the callable during module or class initialization; body runs on invocation. | native_audit |
| 342 | """The R1 project's own command audit files, read-only (Stage 30); no runtime, no DDS, nothing written.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 343 | from app.robots.unitree_r1.audit import read_unitree_audit | Python import | from app.robots.unitree_r1.audit import read_unitree_audit | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | return read_unitree_audit(self._runtime_factory.config().workspace, limit) | Return | Exits with read_unitree_audit(self._runtime_factory.config().workspace, limit). | Control and any result return to the caller. | Caller |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | def manipulation_snapshot(self, perception: Optional[PerceptionSnapshot] = None) -&gt; ManipulationSnapshot: | Function definition | Binds manipulation_snapshot with arguments self, perception: Optional[PerceptionSnapshot]=None . | Defines the callable during module or class initialization; body runs on invocation. | manipulation_snapshot |
| 348 | """R1 arm actions: integration pending (Stage 27); touches no runtime, DDS or arm action gate.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 349 | from app.robots.unitree_r1.manipulation import unitree_manipulation_snapshot | Python import | from app.robots.unitree_r1.manipulation import unitree_manipulation_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 | return unitree_manipulation_snapshot(self.capability_support("manipulation"), | Return | Exits with unitree_manipulation_snapshot(self.capability_support('manipulation'), perception if perception is not None else self.perception_snapshot()). | Control and any result return to the caller. | Caller |
| 352 | perception if perception is not None else self.perception_snapshot()) | Function or method call | Applies self.perception_snapshot to the configured arguments. | Runs when UnitreeR1Adapter.manipulation_snapshot reaches the expression. | self.perception_snapshot |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | def get_runtime_status(self) -&gt; dict[str, Any]: | Function definition | Binds get_runtime_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_runtime_status |
| 355 | """Return dashboard-facing Unitree adapter status (dict form). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 | This method deliberately does not instantiate R1Robot just to answer | Statement / continuation | Contributes This method deliberately does not instantiate R1Robot just to answer to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 358 | registry/status requests. The common backend uses ``runtime_status()``. | Statement / continuation | Contributes registry/status requests. The common backend uses ``runtime_status()``. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 359 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | config = self._runtime_factory.config() | Assignment / annotation | Updates config from self._runtime_factory.config(). | Evaluated in UnitreeR1Adapter.get_runtime_status; state changes may affect later calls. | config |
| 362 | status: dict[str, Any] = { | Assignment / annotation | Updates status from {'robot_id': 'unitree_r1', 'adapter': 'UnitreeR1Adapter', 'runtime_boundary': 'R1Robot', 'runtime_loaded': self.runtime_loaded, 'command_execution_enabled': se…. | Evaluated in UnitreeR1Adapter.get_runtime_status; state changes may affect later calls. | status |
| 363 | "robot_id": "unitree_r1", | Statement / continuation | Contributes "robot_id": "unitree_r1", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 364 | "adapter": "UnitreeR1Adapter", | Statement / continuation | Contributes "adapter": "UnitreeR1Adapter", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 365 | "runtime_boundary": "R1Robot", | Statement / continuation | Contributes "runtime_boundary": "R1Robot", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 366 | "runtime_loaded": self.runtime_loaded, | Statement / continuation | Contributes "runtime_loaded": self.runtime_loaded, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 367 | "command_execution_enabled": self.command_execution_enabled, | Statement / continuation | Contributes "command_execution_enabled": self.command_execution_enabled, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 368 | "network_interface": config.network_interface, | Statement / continuation | Contributes "network_interface": config.network_interface, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 369 | "initialize_dds": config.initialize_dds, | Statement / continuation | Contributes "initialize_dds": config.initialize_dds, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 370 | "hardware_tested": False, | Statement / continuation | Contributes "hardware_tested": False, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 371 | "physical_execution": "test_later", | Statement / continuation | Contributes "physical_execution": "test_later", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.get_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 372 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | if not self.runtime_loaded: | Conditional | Checks not self.runtime_loaded. | Only the matching branch executes in UnitreeR1Adapter.get_runtime_status. | Branch body |
| 375 | status["runtime_status"] = "not_loaded" | Assignment / annotation | Updates status['runtime_status'] from 'not_loaded'. | Evaluated in UnitreeR1Adapter.get_runtime_status; state changes may affect later calls. | status['runtime_status'] |
| 376 | return status | Return | Exits with status. | Control and any result return to the caller. | Caller |
| 377 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 378 | status["runtime_status"] = "loaded" | Assignment / annotation | Updates status['runtime_status'] from 'loaded'. | Evaluated in UnitreeR1Adapter.get_runtime_status; state changes may affect later calls. | status['runtime_status'] |
| 379 | status["system"] = self._runtime.get_system_status() | Assignment / annotation | Updates status['system'] from self._runtime.get_system_status(). | Evaluated in UnitreeR1Adapter.get_runtime_status; state changes may affect later calls. | status['system'] |
| 380 | return status | Return | Exits with status. | Control and any result return to the caller. | Caller |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | def execute_command( | Function definition | Binds execute_command with arguments self, command: str, **kwargs: Any . | Defines the callable during module or class initialization; body runs on invocation. | execute_command |
| 383 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 384 | command: str, | Statement / continuation | Contributes command: str, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 385 | **kwargs: Any, | Statement / continuation | Contributes **kwargs: Any, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 386 | ) -&gt; Any: | Statement / continuation | Contributes ) -&gt; Any: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 387 | """Dispatch through the existing R1CommandManager (``R1Robot.command``). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 | There is intentionally no SDK call and no dispatch table here. | Statement / continuation | Contributes There is intentionally no SDK call and no dispatch table here. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 391 | Commands are rejected before runtime creation unless this adapter was | Statement / continuation | Contributes Commands are rejected before runtime creation unless this adapter was to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 392 | explicitly constructed with command_execution_enabled=True. | Statement / continuation | Contributes explicitly constructed with command_execution_enabled=True. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 393 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 | if not self.command_execution_enabled: | Conditional | Checks not self.command_execution_enabled. | Only the matching branch executes in UnitreeR1Adapter.execute_command. | Branch body |
| 396 | raise PermissionError( | Exception | Raises PermissionError('Unitree R1 dashboard command execution is disabled'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 397 | "Unitree R1 dashboard command execution " | Statement / continuation | Contributes "Unitree R1 dashboard command execution " to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 398 | "is disabled" | Statement / continuation | Contributes "is disabled" to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 399 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | runtime = self.get_runtime() | Assignment / annotation | Updates runtime from self.get_runtime(). | Evaluated in UnitreeR1Adapter.execute_command; state changes may affect later calls. | runtime |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 | command_manager = getattr( | Assignment / annotation | Updates command_manager from getattr(runtime, 'command', None). | Evaluated in UnitreeR1Adapter.execute_command; state changes may affect later calls. | command_manager |
| 404 | runtime, | Statement / continuation | Contributes runtime, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 405 | "command", | Statement / continuation | Contributes "command", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 406 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 407 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 | execute = getattr( | Assignment / annotation | Updates execute from getattr(command_manager, 'execute', None). | Evaluated in UnitreeR1Adapter.execute_command; state changes may affect later calls. | execute |
| 410 | command_manager, | Statement / continuation | Contributes command_manager, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 411 | "execute", | Statement / continuation | Contributes "execute", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 412 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 414 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 415 | if not callable( | Conditional | Checks not callable(execute). | Only the matching branch executes in UnitreeR1Adapter.execute_command. | Branch body |
| 416 | execute | Statement / continuation | Contributes execute to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 417 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 418 | raise RuntimeError( | Exception | Raises RuntimeError('Unitree R1 runtime does not expose R1CommandManager.execute() through runtime.command'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 419 | "Unitree R1 runtime does not expose " | Statement / continuation | Contributes "Unitree R1 runtime does not expose " to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 420 | "R1CommandManager.execute() through runtime.command" | Statement / continuation | Contributes "R1CommandManager.execute() through runtime.command" to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 421 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | return execute( | Return | Exits with execute(command, **kwargs). | Control and any result return to the caller. | Caller |
| 424 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 425 | **kwargs, | Statement / continuation | Contributes **kwargs, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1Adapter.execute_command; effects depend on adjacent lines. | Enclosing construct |
| 426 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f4d68c3a0cacf8"></a>

#### 10.329 Booster_T2/dashboard/backend/app/robots/unitree_r1/audit.py

- Package and format — · python · dashboard Python service. 85 lines.
- Role The Unitree R1 project's own command audit, read-only (Stage 30)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/logs.py](part_035.md#f-b520422061b48a), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/api.py](part_036.md#f-6852b624744493), [Booster_T2/dashboard/backend/app/models/logs.py](part_036.md#f-3f25d6a8f44163), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/services/redaction.py](part_042.md#f-a1968bc3de98d2).
- Referenced by [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17).
- Definitions _severity L32, _entry L41, read_unitree_audit L54.

**Original source with line numbers**

```python
    1  """The Unitree R1 project's own command audit, read-only (Stage 30).
    2  
    3  ``R1CommandAudit`` (Unitree R1 project, ``command_audit.py``) appends JSON
    4  lines to ``<workspace>/logs/command_sessions/r1_command_session_<time>.jsonl``:
    5  ``timestamp_unix``, ``event``, ``command``, ``arguments``, ``result``,
    6  ``reason``, ``armed``, ``initialized``, ``enable_commands``, ``posture_state``.
    7  This module reads those files (newest first, bounded) and maps each line to a
    8  common log entry. It never writes, moves or copies them, and never loads the
    9  R1 runtime or DDS. The severity is the record's own outcome; nothing is
   10  promoted to ERROR because a robot was offline.
   11  """
   12  
   13  from __future__ import annotations
   14  
   15  import json
   16  from pathlib import Path
   17  from typing import Any, Optional
   18  
   19  from app.models.api import LogEntry
   20  from app.models.logs import NativeAudit
   21  from app.models.status import Severity
   22  from app.services.redaction import redact, redact_text
   23  
   24  UNITREE_R1_ID = "unitree_r1"
   25  AUDIT_DIR = Path("logs") / "command_sessions"
   26  PATTERN = "r1_command_session_*.jsonl"
   27  MAX_FILES = 20
   28  MAX_FILE_BYTES = 16 * 1024 * 1024
   29  MAX_LINE_BYTES = 64 * 1024
   30  
   31  
   32  def _severity(record: dict[str, Any]) -> Severity:
   33      text = f"{record.get('event', '')} {record.get('result', '')}".lower()
   34      if any(w in text for w in ("error", "exception", "fail")):
   35          return Severity.ERROR
   36      if any(w in text for w in ("refus", "reject", "block", "denied", "disabled")):
   37          return Severity.WARN
   38      return Severity.INFO
   39  
   40  
   41  def _entry(seq: int, record: dict[str, Any], session: str) -> Optional[LogEntry]:
   42      ts = record.get("timestamp_unix")
   43      if isinstance(ts, bool) or not isinstance(ts, (int, float)):
   44          return None
   45      event, command = str(record.get("event", "")), record.get("command")
   46      outcome = record.get("reason") or record.get("result")
   47      message = redact_text(f"{event}{f' {command}' if command else ''}{f': {outcome}' if outcome not in (None, '') else ''}")[:500]
   48      details = redact({k: record.get(k) for k in ("arguments", "result", "armed", "initialized", "enable_commands", "posture_state")})
   49      return LogEntry(seq=seq, timestamp=float(ts) * 1000.0, severity=_severity(record), subsystem="unitree_audit", message=message,
   50                      robot_id=UNITREE_R1_ID, category="audit", code=event[:64] or None, session_id=session[:96],
   51                      source="unitree_r1_audit", details=json.loads(json.dumps(details, default=str)))
   52  
   53  
   54  def read_unitree_audit(workspace: Path, limit: int) -> NativeAudit:
   55      directory = workspace / AUDIT_DIR
   56      if not directory.is_dir():
   57          return NativeAudit(robot_id=UNITREE_R1_ID, available=True, location=str(AUDIT_DIR),
   58                             detail="No R1 command audit recorded yet (the R1 project writes it when its runtime runs)")
   59      files = sorted((p for p in directory.glob(PATTERN) if p.is_file() and not p.is_symlink()), key=lambda p: p.name, reverse=True)
   60      records: list[tuple[dict[str, Any], str]] = []
   61      truncated = len(files) > MAX_FILES
   62      for path in files[:MAX_FILES]:
   63          if path.stat().st_size > MAX_FILE_BYTES:
   64              truncated = True
   65              continue
   66          session = path.stem.removeprefix("r1_command_session_")
   67          lines = path.read_bytes().splitlines()
   68          for raw in reversed(lines):
   69              if len(records) >= limit:
   70                  truncated = True
   71                  break
   72              if len(raw) > MAX_LINE_BYTES:
   73                  continue
   74              try:
   75                  obj = json.loads(raw)
   76              except ValueError:
   77                  continue
   78              if isinstance(obj, dict):
   79                  records.append((obj, session))
   80          if len(records) >= limit:
   81              break
   82      entries = [e for e in (_entry(i, r, s) for i, (r, s) in enumerate(reversed(records), start=1)) if e is not None]
   83      entries.sort(key=lambda e: (e.timestamp, e.seq))
   84      return NativeAudit(robot_id=UNITREE_R1_ID, available=True, location=str(AUDIT_DIR), entries=entries, truncated=truncated,
   85                         detail=f"{len(entries)} R1 command audit record(s), read-only")
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """The Unitree R1 project's own command audit, read-only (Stage 30). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``R1CommandAudit`` (Unitree R1 project, ``command_audit.py``) appends JSON | Statement / continuation | Contributes ``R1CommandAudit`` (Unitree R1 project, ``command_audit.py``) appends JSON to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | lines to ``&lt;workspace&gt;/logs/command_sessions/r1_command_session_&lt;time&gt;.jsonl``: | Statement / continuation | Contributes lines to ``&lt;workspace&gt;/logs/command_sessions/r1_command_session_&lt;time&gt;.jsonl``: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ``timestamp_unix``, ``event``, ``command``, ``arguments``, ``result``, | Statement / continuation | Contributes ``timestamp_unix``, ``event``, ``command``, ``arguments``, ``result``, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ``reason``, ``armed``, ``initialized``, ``enable_commands``, ``posture_state``. | Statement / continuation | Contributes ``reason``, ``armed``, ``initialized``, ``enable_commands``, ``posture_state``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | This module reads those files (newest first, bounded) and maps each line to a | Statement / continuation | Contributes This module reads those files (newest first, bounded) and maps each line to a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | common log entry. It never writes, moves or copies them, and never loads the | Statement / continuation | Contributes common log entry. It never writes, moves or copies them, and never loads the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | R1 runtime or DDS. The severity is the record's own outcome; nothing is | Statement / continuation | Contributes R1 runtime or DDS. The severity is the record's own outcome; nothing is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | promoted to ERROR because a robot was offline. | Statement / continuation | Contributes promoted to ERROR because a robot was offline. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from app.models.api import LogEntry | Python import | from app.models.api import LogEntry | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from app.models.logs import NativeAudit | Python import | from app.models.logs import NativeAudit | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from app.models.status import Severity | Python import | from app.models.status import Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from app.services.redaction import redact, redact_text | Python import | from app.services.redaction import redact, redact_text | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | UNITREE_R1_ID = "unitree_r1" | Assignment / annotation | Updates UNITREE_R1_ID from 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_R1_ID |
| 25 | AUDIT_DIR = Path("logs") / "command_sessions" | Assignment / annotation | Updates AUDIT_DIR from Path('logs') / 'command_sessions'. | Evaluated in module / file scope; state changes may affect later calls. | AUDIT_DIR |
| 26 | PATTERN = "r1_command_session_*.jsonl" | Assignment / annotation | Updates PATTERN from 'r1_command_session_*.jsonl'. | Evaluated in module / file scope; state changes may affect later calls. | PATTERN |
| 27 | MAX_FILES = 20 | Assignment / annotation | Updates MAX_FILES from 20. | Evaluated in module / file scope; state changes may affect later calls. | MAX_FILES |
| 28 | MAX_FILE_BYTES = 16 * 1024 * 1024 | Assignment / annotation | Updates MAX_FILE_BYTES from 16 * 1024 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_FILE_BYTES |
| 29 | MAX_LINE_BYTES = 64 * 1024 | Assignment / annotation | Updates MAX_LINE_BYTES from 64 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_LINE_BYTES |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def _severity(record: dict[str, Any]) -&gt; Severity: | Function definition | Binds _severity with arguments record: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _severity |
| 33 | text = f"{record.get('event', '')} {record.get('result', '')}".lower() | Assignment / annotation | Updates text from f'{record.get('event', '')} {record.get('result', '')}'.lower(). | Evaluated in _severity; state changes may affect later calls. | text |
| 34 | if any(w in text for w in ("error", "exception", "fail")): | Conditional | Checks any((w in text for w in ('error', 'exception', 'fail'))). | Only the matching branch executes in _severity. | Branch body |
| 35 | return Severity.ERROR | Return | Exits with Severity.ERROR. | Control and any result return to the caller. | Caller |
| 36 | if any(w in text for w in ("refus", "reject", "block", "denied", "disabled")): | Conditional | Checks any((w in text for w in ('refus', 'reject', 'block', 'denied', 'disabled'))). | Only the matching branch executes in _severity. | Branch body |
| 37 | return Severity.WARN | Return | Exits with Severity.WARN. | Control and any result return to the caller. | Caller |
| 38 | return Severity.INFO | Return | Exits with Severity.INFO. | Control and any result return to the caller. | Caller |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def _entry(seq: int, record: dict[str, Any], session: str) -&gt; Optional[LogEntry]: | Function definition | Binds _entry with arguments seq: int, record: dict[str, Any], session: str . | Defines the callable during module or class initialization; body runs on invocation. | _entry |
| 42 | ts = record.get("timestamp_unix") | Assignment / annotation | Updates ts from record.get('timestamp_unix'). | Evaluated in _entry; state changes may affect later calls. | ts |
| 43 | if isinstance(ts, bool) or not isinstance(ts, (int, float)): | Conditional | Checks isinstance(ts, bool) or not isinstance(ts, (int, float)). | Only the matching branch executes in _entry. | Branch body |
| 44 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 45 | event, command = str(record.get("event", "")), record.get("command") | Assignment / annotation | Updates (event, command) from (str(record.get('event', '')), record.get('command')). | Evaluated in _entry; state changes may affect later calls. | (event, command) |
| 46 | outcome = record.get("reason") or record.get("result") | Assignment / annotation | Updates outcome from record.get('reason') or record.get('result'). | Evaluated in _entry; state changes may affect later calls. | outcome |
| 47 | message = redact_text(f"{event}{f' {command}' if command else ''}{f': {outcome}' if outcome not in (None, '') else ''}")[:500] | Assignment / annotation | Updates message from redact_text(f'{event}{(f' {command}' if command else '')}{(f': {outcome}' if outcome not in (None, '') else '')}')[:500]. | Evaluated in _entry; state changes may affect later calls. | message |
| 48 | details = redact({k: record.get(k) for k in ("arguments", "result", "armed", "initialized", "enable_commands", "posture_state")}) | Assignment / annotation | Updates details from redact({k: record.get(k) for k in ('arguments', 'result', 'armed', 'initialized', 'enable_commands', 'posture_state')}). | Evaluated in _entry; state changes may affect later calls. | details |
| 49 | return LogEntry(seq=seq, timestamp=float(ts) * 1000.0, severity=_severity(record), subsystem="unitree_audit", message=message, | Return | Exits with LogEntry(seq=seq, timestamp=float(ts) * 1000.0, severity=_severity(record), subsystem='unitree_audit', message=message, robot_id=UNITREE_R1_ID, …. | Control and any result return to the caller. | Caller |
| 50 | robot_id=UNITREE_R1_ID, category="audit", code=event[:64] or None, session_id=session[:96], | Statement / continuation | Contributes robot_id=UNITREE_R1_ID, category="audit", code=event[:64] or None, session_id=session[:96], to the surrounding expression, declaration or configuration. | Interpreted in _entry; effects depend on adjacent lines. | Enclosing construct |
| 51 | source="unitree_r1_audit", details=json.loads(json.dumps(details, default=str))) | Function or method call | Applies json.loads to json.dumps(details, default=str). | Runs when _entry reaches the expression. | json.loads |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | def read_unitree_audit(workspace: Path, limit: int) -&gt; NativeAudit: | Function definition | Binds read_unitree_audit with arguments workspace: Path, limit: int . | Defines the callable during module or class initialization; body runs on invocation. | read_unitree_audit |
| 55 | directory = workspace / AUDIT_DIR | Assignment / annotation | Updates directory from workspace / AUDIT_DIR. | Evaluated in read_unitree_audit; state changes may affect later calls. | directory |
| 56 | if not directory.is_dir(): | Conditional | Checks not directory.is_dir(). | Only the matching branch executes in read_unitree_audit. | Branch body |
| 57 | return NativeAudit(robot_id=UNITREE_R1_ID, available=True, location=str(AUDIT_DIR), | Return | Exits with NativeAudit(robot_id=UNITREE_R1_ID, available=True, location=str(AUDIT_DIR), detail='No R1 command audit recorded yet (the R1 project writes it …. | Control and any result return to the caller. | Caller |
| 58 | detail="No R1 command audit recorded yet (the R1 project writes it when its runtime runs)") | Statement / continuation | Contributes detail="No R1 command audit recorded yet (the R1 project writes it when its runtime runs)") to the surrounding expression, declaration or configuration. | Interpreted in read_unitree_audit; effects depend on adjacent lines. | Enclosing construct |
| 59 | files = sorted((p for p in directory.glob(PATTERN) if p.is_file() and not p.is_symlink()), key=lambda p: p.name, reverse=True) | Assignment / annotation | Updates files from sorted((p for p in directory.glob(PATTERN) if p.is_file() and (not p.is_symlink())), key=lambda p: p.name, reverse=True). | Evaluated in read_unitree_audit; state changes may affect later calls. | files |
| 60 | records: list[tuple[dict[str, Any], str]] = [] | Assignment / annotation | Updates records from []. | Evaluated in read_unitree_audit; state changes may affect later calls. | records |
| 61 | truncated = len(files) &gt; MAX_FILES | Assignment / annotation | Updates truncated from len(files) &gt; MAX_FILES. | Evaluated in read_unitree_audit; state changes may affect later calls. | truncated |
| 62 | for path in files[:MAX_FILES]: | Iteration | Binds path for members of files[:MAX_FILES]. | Repeats the enclosed operations in read_unitree_audit. | Loop body |
| 63 | if path.stat().st_size &gt; MAX_FILE_BYTES: | Conditional | Checks path.stat().st_size &gt; MAX_FILE_BYTES. | Only the matching branch executes in read_unitree_audit. | Branch body |
| 64 | truncated = True | Assignment / annotation | Updates truncated from True. | Evaluated in read_unitree_audit; state changes may affect later calls. | truncated |
| 65 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in read_unitree_audit; effects depend on adjacent lines. | Enclosing construct |
| 66 | session = path.stem.removeprefix("r1_command_session_") | Assignment / annotation | Updates session from path.stem.removeprefix('r1_command_session_'). | Evaluated in read_unitree_audit; state changes may affect later calls. | session |
| 67 | lines = path.read_bytes().splitlines() | Assignment / annotation | Updates lines from path.read_bytes().splitlines(). | Evaluated in read_unitree_audit; state changes may affect later calls. | lines |
| 68 | for raw in reversed(lines): | Iteration | Binds raw for members of reversed(lines). | Repeats the enclosed operations in read_unitree_audit. | Loop body |
| 69 | if len(records) &gt;= limit: | Conditional | Checks len(records) &gt;= limit. | Only the matching branch executes in read_unitree_audit. | Branch body |
| 70 | truncated = True | Assignment / annotation | Updates truncated from True. | Evaluated in read_unitree_audit; state changes may affect later calls. | truncated |
| 71 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in read_unitree_audit; effects depend on adjacent lines. | Enclosing construct |
| 72 | if len(raw) &gt; MAX_LINE_BYTES: | Conditional | Checks len(raw) &gt; MAX_LINE_BYTES. | Only the matching branch executes in read_unitree_audit. | Branch body |
| 73 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in read_unitree_audit; effects depend on adjacent lines. | Enclosing construct |
| 74 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in read_unitree_audit; effects depend on adjacent lines. | Enclosing construct |
| 75 | obj = json.loads(raw) | Assignment / annotation | Updates obj from json.loads(raw). | Evaluated in read_unitree_audit; state changes may affect later calls. | obj |
| 76 | except ValueError: | Statement / continuation | Contributes except ValueError: to the surrounding expression, declaration or configuration. | Interpreted in read_unitree_audit; effects depend on adjacent lines. | Enclosing construct |
| 77 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in read_unitree_audit; effects depend on adjacent lines. | Enclosing construct |
| 78 | if isinstance(obj, dict): | Conditional | Checks isinstance(obj, dict). | Only the matching branch executes in read_unitree_audit. | Branch body |
| 79 | records.append((obj, session)) | Function or method call | Applies records.append to (obj, session). | Runs when read_unitree_audit reaches the expression. | records.append |
| 80 | if len(records) &gt;= limit: | Conditional | Checks len(records) &gt;= limit. | Only the matching branch executes in read_unitree_audit. | Branch body |
| 81 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in read_unitree_audit; effects depend on adjacent lines. | Enclosing construct |
| 82 | entries = [e for e in (_entry(i, r, s) for i, (r, s) in enumerate(reversed(records), start=1)) if e is not None] | Assignment / annotation | Updates entries from [e for e in (_entry(i, r, s) for i, (r, s) in enumerate(reversed(records), start=1)) if e is not None]. | Evaluated in read_unitree_audit; state changes may affect later calls. | entries |
| 83 | entries.sort(key=lambda e: (e.timestamp, e.seq)) | Function or method call | Applies entries.sort to the configured arguments. | Runs when read_unitree_audit reaches the expression. | entries.sort |
| 84 | return NativeAudit(robot_id=UNITREE_R1_ID, available=True, location=str(AUDIT_DIR), entries=entries, truncated=truncated, | Return | Exits with NativeAudit(robot_id=UNITREE_R1_ID, available=True, location=str(AUDIT_DIR), entries=entries, truncated=truncated, detail=f'{len(entries)} R1 co…. | Control and any result return to the caller. | Caller |
| 85 | detail=f"{len(entries)} R1 command audit record(s), read-only") | Function or method call | Applies len to entries. | Runs when read_unitree_audit reaches the expression. | len |

<a id="f-981096676fe3e9"></a>

#### 10.330 Booster_T2/dashboard/backend/app/robots/unitree_r1/config.py

- Package and format — · python · dashboard Python service. 34 lines.
- Role Unitree R1 configuration fields (Stage 31): declared by the Unitree adapter, read-only..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/config/schema.py](part_035.md#f-c19f91981537a1), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](#f-283b9e3d572616).
- Referenced by [Booster_T2/dashboard/backend/app/api/config.py](part_035.md#f-a7c0d68f6a4d1c), [Booster_T2/dashboard/backend/app/config/persistence.py](part_035.md#f-64e6a33bdae023), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/services/config_service.py](part_041.md#f-21f8990901bad7), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3).
- Definitions unitree_config_fields L21, spec L22.

**Original source with line numbers**

```python
    1  """Unitree R1 configuration fields (Stage 31): declared by the Unitree adapter, read-only.
    2  
    3  The network interface, the "initialize DDS" request, the project root and the
    4  audit switch come from the R1 runtime factory's configuration, which reads
    5  the environment only: reading them never builds ``R1Robot`` or touches DDS.
    6  They are environment-owned (set when the backend starts); whether DDS is
    7  actually owned, and the R1 session's initialized / armed state, are runtime
    8  facts in the protected section.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  from typing import Callable
   14  
   15  from app.config.schema import ENV_OWNED, FieldSpec
   16  from app.robots.unitree_r1.runtime import INITIALIZE_DDS_ENV, INTERFACE_ENV, WORKSPACE_ENV, UnitreeR1RuntimeConfig
   17  
   18  UNITREE_R1_ID = "unitree_r1"
   19  
   20  
   21  def unitree_config_fields(config: Callable[[], UnitreeR1RuntimeConfig]) -> list[FieldSpec]:
   22      def spec(key: str, label: str, type_: str, read, default, **kw) -> FieldSpec:  # type: ignore[no-untyped-def]
   23          return FieldSpec(f"{UNITREE_R1_ID}.{key}", UNITREE_R1_ID, label, type_, lambda s: read(), default, robot_id=UNITREE_R1_ID, **kw)
   24  
   25      return [
   26          spec("network_interface", "Network interface", "str", lambda: config().network_interface or "", "", env=INTERFACE_ENV,
   27               read_only_reason=ENV_OWNED, description="The NIC connected to the R1 (empty = not configured)"),
   28          spec("initialize_dds", "Initialize DDS (requested)", "bool", lambda: config().initialize_dds, False, env=INITIALIZE_DDS_ENV,
   29               read_only_reason=ENV_OWNED, description="Whether this process may initialize DDS for that interface"),
   30          spec("workspace", "Unitree R1 project", "path", lambda: str(config().workspace), "", env=WORKSPACE_ENV,
   31               read_only_reason=ENV_OWNED),
   32          spec("audit_enabled", "R1 command audit", "bool", lambda: config().audit_enabled, True,
   33               read_only_reason="The R1 project's own audit (read-only in the dashboard)"),
   34      ]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 configuration fields (Stage 31): declared by the Unitree adapter, read-only. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The network interface, the "initialize DDS" request, the project root and the | Statement / continuation | Contributes The network interface, the "initialize DDS" request, the project root and the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | audit switch come from the R1 runtime factory's configuration, which reads | Statement / continuation | Contributes audit switch come from the R1 runtime factory's configuration, which reads to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | the environment only: reading them never builds ``R1Robot`` or touches DDS. | Statement / continuation | Contributes the environment only: reading them never builds ``R1Robot`` or touches DDS. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | They are environment-owned (set when the backend starts); whether DDS is | Statement / continuation | Contributes They are environment-owned (set when the backend starts); whether DDS is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | actually owned, and the R1 session's initialized / armed state, are runtime | Statement / continuation | Contributes actually owned, and the R1 session's initialized / armed state, are runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | facts in the protected section. | Statement / continuation | Contributes facts in the protected section. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from typing import Callable | Python import | from typing import Callable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.config.schema import ENV_OWNED, FieldSpec | Python import | from app.config.schema import ENV_OWNED, FieldSpec | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from app.robots.unitree_r1.runtime import INITIALIZE_DDS_ENV, INTERFACE_ENV, WORKSPACE_ENV, UnitreeR1RuntimeConfig | Python import | from app.robots.unitree_r1.runtime import INITIALIZE_DDS_ENV, INTERFACE_ENV, WORKSPACE_ENV, UnitreeR1RuntimeConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | UNITREE_R1_ID = "unitree_r1" | Assignment / annotation | Updates UNITREE_R1_ID from 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_R1_ID |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def unitree_config_fields(config: Callable[[], UnitreeR1RuntimeConfig]) -&gt; list[FieldSpec]: | Function definition | Binds unitree_config_fields with arguments config: Callable[[], UnitreeR1RuntimeConfig] . | Defines the callable during module or class initialization; body runs on invocation. | unitree_config_fields |
| 22 | def spec(key: str, label: str, type_: str, read, default, **kw) -&gt; FieldSpec:  # type: ignore[no-untyped-def] | Function definition | Binds spec with arguments key: str, label: str, type_: str, read, default, **kw . | Defines the callable during module or class initialization; body runs on invocation. | spec |
| 23 | return FieldSpec(f"{UNITREE_R1_ID}.{key}", UNITREE_R1_ID, label, type_, lambda s: read(), default, robot_id=UNITREE_R1_ID, **kw) | Return | Exits with FieldSpec(f'{UNITREE_R1_ID}.{key}', UNITREE_R1_ID, label, type_, lambda s: read(), default, robot_id=UNITREE_R1_ID, **kw). | Control and any result return to the caller. | Caller |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | return [ | Return | Exits with [spec('network_interface', 'Network interface', 'str', lambda: config().network_interface or '', '', env=INTERFACE_ENV, read_only_reason=ENV_OWN…. | Control and any result return to the caller. | Caller |
| 26 | spec("network_interface", "Network interface", "str", lambda: config().network_interface or "", "", env=INTERFACE_ENV, | Function or method call | Applies spec to 'network_interface', 'Network interface', 'str', lambda: config().network_interface or '', ''. | Runs when unitree_config_fields reaches the expression. | spec |
| 27 | read_only_reason=ENV_OWNED, description="The NIC connected to the R1 (empty = not configured)"), | Statement / continuation | Contributes read_only_reason=ENV_OWNED, description="The NIC connected to the R1 (empty = not configured)"), to the surrounding expression, declaration or configuration. | Interpreted in unitree_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 28 | spec("initialize_dds", "Initialize DDS (requested)", "bool", lambda: config().initialize_dds, False, env=INITIALIZE_DDS_ENV, | Function or method call | Applies spec to 'initialize_dds', 'Initialize DDS (requested)', 'bool', lambda: config().initialize_dds, False. | Runs when unitree_config_fields reaches the expression. | spec |
| 29 | read_only_reason=ENV_OWNED, description="Whether this process may initialize DDS for that interface"), | Statement / continuation | Contributes read_only_reason=ENV_OWNED, description="Whether this process may initialize DDS for that interface"), to the surrounding expression, declaration or configuration. | Interpreted in unitree_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 30 | spec("workspace", "Unitree R1 project", "path", lambda: str(config().workspace), "", env=WORKSPACE_ENV, | Function or method call | Applies spec to 'workspace', 'Unitree R1 project', 'path', lambda: str(config().workspace), ''. | Runs when unitree_config_fields reaches the expression. | spec |
| 31 | read_only_reason=ENV_OWNED), | Statement / continuation | Contributes read_only_reason=ENV_OWNED), to the surrounding expression, declaration or configuration. | Interpreted in unitree_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 32 | spec("audit_enabled", "R1 command audit", "bool", lambda: config().audit_enabled, True, | Function or method call | Applies spec to 'audit_enabled', 'R1 command audit', 'bool', lambda: config().audit_enabled, True. | Runs when unitree_config_fields reaches the expression. | spec |
| 33 | read_only_reason="The R1 project's own audit (read-only in the dashboard)"), | Statement / continuation | Contributes read_only_reason="The R1 project's own audit (read-only in the dashboard)"), to the surrounding expression, declaration or configuration. | Interpreted in unitree_config_fields; effects depend on adjacent lines. | Enclosing construct |
| 34 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1899c265c24887"></a>

#### 10.331 Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py

- Package and format — · python · dashboard Python service. 184 lines.
- Role Unitree R1 lifecycle boundary (Stage 10) and evidence (Stage 11)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](#f-283b9e3d572616), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py](#f-6bb586a2303358), [Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py](#f-4a2ee28d983b28), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/python/tests/test_lifecycle.py](part_077.md#f-42928a4f3cd8d8).
- Definitions UnitreeStateReception L43, _issue L62, stream_freshness L66, unitree_evidence L80, unitree_mock_evidence L167, __init__ L46, start L50, stop L57.

**Original source with line numbers**

```python
    1  """Unitree R1 lifecycle boundary (Stage 10) and evidence (Stage 11).
    2  
    3  ``R1Robot`` has no lifecycle methods of its own: ``R1Robot.start()`` is a
    4  locomotion command, and nothing stops the state reader or DDS. This module is
    5  the one place that turns the runtime into something the dashboard's runtime
    6  manager can start:
    7  
    8  * ``UnitreeStateReception.start()`` calls ``R1Robot.start_state_reader()``
    9    (DDS subscriptions to rt/lowstate and rt/secondary_imu) and nothing else,
   10    and only when this process owns DDS (``DASHBOARD_UNITREE_R1_INITIALIZE_DDS``).
   11    Without DDS ownership there is no participant to subscribe on; it refuses.
   12  * ``UnitreeStateReception.stop()`` raises ``RuntimeNotReleasable``: there is
   13    no reader or DDS shutdown, and the dashboard does not invent one.
   14  
   15  ``unitree_evidence()`` reads ``R1Robot.get_stream_health()`` (the runtime's own
   16  per-stream freshness, 1.0 s timeout) of an already loaded runtime. It never
   17  builds one.
   18  """
   19  
   20  from __future__ import annotations
   21  
   22  import time
   23  from typing import Any, Optional
   24  
   25  from app.models.runtime import ConnectionHop, ConnectionState, RobotIssue, RuntimeEvidence, worst_connection
   26  from app.models.status import Freshness, Severity
   27  from app.robots.paths import RuntimeNotReleasable, RuntimeUnavailable
   28  from app.robots.unitree_r1.runtime import INITIALIZE_DDS_ENV, UnitreeR1RuntimeConfig
   29  
   30  NO_SHUTDOWN_DETAIL = (
   31      "R1Robot has no state-reader or DDS shutdown, and ChannelFactoryInitialize is process-global: "
   32      "this backend process keeps them until it exits"
   33  )
   34  
   35  # Status of one stream in R1StateReader.get_stream_health() -> connection state.
   36  _STREAM = {
   37      "OK": ConnectionState.CONNECTED,
   38      "STALE": ConnectionState.STALE,
   39      "WAITING": ConnectionState.CONNECTING,
   40  }
   41  
   42  
   43  class UnitreeStateReception:
   44      """RuntimeHandle for a loaded R1Robot: starts state reception only."""
   45  
   46      def __init__(self, runtime: Any, config: UnitreeR1RuntimeConfig) -> None:
   47          self._runtime = runtime
   48          self._config = config
   49  
   50      async def start(self) -> None:
   51          if not self._config.initialize_dds:
   52              raise RuntimeUnavailable(
   53                  f"state reception needs DDS owned by this process ({INITIALIZE_DDS_ENV}=true)"
   54              )
   55          self._runtime.start_state_reader()
   56  
   57      async def stop(self) -> None:
   58          if self._config.initialize_dds or getattr(self._runtime, "state_started", False):
   59              raise RuntimeNotReleasable(NO_SHUTDOWN_DETAIL)
   60  
   61  
   62  def _issue(code: str, severity: Severity, message: str, subsystem: str, now: float, retryable: bool = False) -> RobotIssue:
   63      return RobotIssue(code=code, severity=severity, message=message, subsystem=subsystem, retryable=retryable, timestamp=now)
   64  
   65  
   66  def stream_freshness(stream: dict[str, Any]) -> Freshness:
   67      """Stage 11 freshness of one R1 stream from the runtime's own health (status, age, timeout)."""
   68      age = stream.get("age_sec")
   69      timeout_ms = int(round(float(stream.get("timeout_sec") or 0.0) * 1000))
   70      return Freshness(
   71          received=int(stream.get("count") or 0) > 0,
   72          # The runtime keeps monotonic times only; no wall-clock receive time.
   73          last_update=None,
   74          age_ms=int(round(age * 1000)) if age is not None else None,
   75          stale=stream.get("status") != "OK",
   76          stale_after_ms=timeout_ms,
   77      )
   78  
   79  
   80  def unitree_evidence(runtime: Optional[Any], config: UnitreeR1RuntimeConfig, integration_pending: bool) -> RuntimeEvidence:
   81      """Evidence from adapter state and configuration; ``runtime`` None = not loaded."""
   82      now = time.time() * 1000.0
   83      issues: list[RobotIssue] = []
   84      if integration_pending:
   85          issues.append(_issue(
   86              "INTEGRATION_PENDING", Severity.INFO,
   87              "Unitree R1 has no dashboard telemetry or command paths yet", "dashboard", now,
   88          ))
   89      reason = config.unavailable_reason()
   90      if reason:
   91          issues.append(_issue("INTERFACE_NOT_CONFIGURED", Severity.INFO, f"R1 runtime unavailable: {reason}", "runtime", now))
   92      elif not config.initialize_dds:
   93          issues.append(_issue(
   94              "DDS_NOT_OWNED", Severity.INFO,
   95              f"This backend does not initialize DDS for the R1 ({INITIALIZE_DDS_ENV} not set); state reception cannot start",
   96              "runtime", now,
   97          ))
   98      extensions: dict[str, Any] = {
   99          "network_interface": config.network_interface,
  100          "initialize_dds": config.initialize_dds,
  101          "hardware_tested": False,
  102          "physical_state_reception": "test_later",
  103      }
  104  
  105      if runtime is None:
  106          issues.append(_issue("RUNTIME_NOT_LOADED", Severity.INFO, "R1Robot runtime not loaded in this backend process", "runtime", now))
  107          return RuntimeEvidence(
  108              connection=ConnectionState.OFFLINE,
  109              detail=f"R1Robot runtime not loaded ({config.describe()})",
  110              hops=[
  111                  ConnectionHop(key="runtime", label="R1 runtime", state=ConnectionState.OFFLINE, detail="Not loaded"),
  112                  ConnectionHop(key="dds", label="DDS", state=ConnectionState.OFFLINE, detail="Not initialized by this process"),
  113              ],
  114              telemetry=None,
  115              transport_initialized=False,
  116              state_reception_started=False,
  117              issues=issues,
  118              extensions=extensions,
  119          )
  120  
  121      started = bool(getattr(runtime, "state_started", False))
  122      transport = bool(config.initialize_dds)
  123      extensions["state_reader_started"] = started
  124      runtime_hop = ConnectionHop(key="runtime", label="R1 runtime", state=ConnectionState.CONNECTED, detail="R1Robot loaded")
  125      if not started:
  126          issues.append(_issue(
  127              "STATE_READER_NOT_STARTED", Severity.INFO, "R1 state reader not started: no robot data", "runtime", now,
  128          ))
  129          return RuntimeEvidence(
  130              connection=ConnectionState.OFFLINE,
  131              detail="R1Robot loaded; state reader not started",
  132              hops=[runtime_hop, ConnectionHop(key="dds", label="DDS", state=ConnectionState.OFFLINE, detail="No subscriptions")],
  133              telemetry=None,
  134              transport_initialized=transport,
  135              state_reception_started=False,
  136              issues=issues,
  137              extensions=extensions,
  138          )
  139  
  140      streams = runtime.get_stream_health()
  141      states = []
  142      for key in ("lowstate", "secondary_imu"):
  143          stream = streams.get(key) or {}
  144          state = _STREAM.get(stream.get("status"), ConnectionState.CONNECTING)
  145          states.append(state)
  146          if state == ConnectionState.STALE:
  147              issues.append(_issue(
  148                  "TELEMETRY_STALE", Severity.WARN, f"{stream.get('topic', key)} stale", "telemetry", now, retryable=True,
  149              ))
  150      dds_state = worst_connection(states)
  151      issues.append(_issue(
  152          "PHYSICAL_TEST_LATER", Severity.INFO, "R1 state reception is implemented; hardware test later", "runtime", now,
  153      ))
  154      summary = ", ".join(f"{k} {(streams.get(k) or {}).get('status', 'UNKNOWN')}" for k in ("lowstate", "secondary_imu"))
  155      return RuntimeEvidence(
  156          connection=worst_connection([runtime_hop.state, dds_state]),
  157          detail=f"R1 streams: {summary}",
  158          hops=[runtime_hop, ConnectionHop(key="dds", label="DDS", state=dds_state, detail="rt/lowstate, rt/secondary_imu")],
  159          telemetry=stream_freshness(streams.get("lowstate") or {}),
  160          transport_initialized=transport,
  161          state_reception_started=True,
  162          issues=issues,
  163          extensions=extensions,
  164      )
  165  
  166  
  167  def unitree_mock_evidence(runtime: Any) -> RuntimeEvidence:
  168      """Evidence of the dashboard's simulated R1 (mock mode, ``mock_runtime.SimulatedR1Robot``)."""
  169      now = time.time() * 1000.0
  170      started = runtime.state_started
  171      hop = ConnectionHop(key="feed", label="Mock feed", state=ConnectionState.CONNECTED if started else ConnectionState.CONNECTING,
  172                          detail="Simulated R1 state reader; DDS and the robot are not used")
  173      issues = [RobotIssue(code="DATA_SIMULATED", severity=Severity.INFO, message="Mock mode: all R1 data is simulated",
  174                           subsystem="dashboard", retryable=False, timestamp=now)]
  175      return RuntimeEvidence(
  176          connection=hop.state,
  177          detail="Mock feed: simulated R1 data",
  178          hops=[hop],
  179          telemetry=stream_freshness(runtime.get_stream_health()["lowstate"]) if started else None,
  180          transport_initialized=None,
  181          state_reception_started=None,
  182          issues=issues,
  183          extensions={"network_interface": "simulation", "initialize_dds": False, "hardware_tested": False, "simulated": True},
  184      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 lifecycle boundary (Stage 10) and evidence (Stage 11). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | ``R1Robot`` has no lifecycle methods of its own: ``R1Robot.start()`` is a | Statement / continuation | Contributes ``R1Robot`` has no lifecycle methods of its own: ``R1Robot.start()`` is a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | locomotion command, and nothing stops the state reader or DDS. This module is | Statement / continuation | Contributes locomotion command, and nothing stops the state reader or DDS. This module is to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | the one place that turns the runtime into something the dashboard's runtime | Statement / continuation | Contributes the one place that turns the runtime into something the dashboard's runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | manager can start: | Statement / continuation | Contributes manager can start: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | * ``UnitreeStateReception.start()`` calls ``R1Robot.start_state_reader()`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | (DDS subscriptions to rt/lowstate and rt/secondary_imu) and nothing else, | Statement / continuation | Contributes (DDS subscriptions to rt/lowstate and rt/secondary_imu) and nothing else, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | and only when this process owns DDS (``DASHBOARD_UNITREE_R1_INITIALIZE_DDS``). | Statement / continuation | Contributes and only when this process owns DDS (``DASHBOARD_UNITREE_R1_INITIALIZE_DDS``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | Without DDS ownership there is no participant to subscribe on; it refuses. | Statement / continuation | Contributes Without DDS ownership there is no participant to subscribe on; it refuses. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * ``UnitreeStateReception.stop()`` raises ``RuntimeNotReleasable``: there is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | no reader or DDS shutdown, and the dashboard does not invent one. | Statement / continuation | Contributes no reader or DDS shutdown, and the dashboard does not invent one. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | ``unitree_evidence()`` reads ``R1Robot.get_stream_health()`` (the runtime's own | Statement / continuation | Contributes ``unitree_evidence()`` reads ``R1Robot.get_stream_health()`` (the runtime's own to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | per-stream freshness, 1.0 s timeout) of an already loaded runtime. It never | Statement / continuation | Contributes per-stream freshness, 1.0 s timeout) of an already loaded runtime. It never to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | builds one. | Statement / continuation | Contributes builds one. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from app.models.runtime import ConnectionHop, ConnectionState, RobotIssue, RuntimeEvidence, worst_connection | Python import | from app.models.runtime import ConnectionHop, ConnectionState, RobotIssue, RuntimeEvidence, worst_connection | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | from app.models.status import Freshness, Severity | Python import | from app.models.status import Freshness, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.robots.paths import RuntimeNotReleasable, RuntimeUnavailable | Python import | from app.robots.paths import RuntimeNotReleasable, RuntimeUnavailable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.robots.unitree_r1.runtime import INITIALIZE_DDS_ENV, UnitreeR1RuntimeConfig | Python import | from app.robots.unitree_r1.runtime import INITIALIZE_DDS_ENV, UnitreeR1RuntimeConfig | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | NO_SHUTDOWN_DETAIL = ( | Assignment / annotation | Updates NO_SHUTDOWN_DETAIL from 'R1Robot has no state-reader or DDS shutdown, and ChannelFactoryInitialize is process-global: this backend process keeps them until it exits'. | Evaluated in module / file scope; state changes may affect later calls. | NO_SHUTDOWN_DETAIL |
| 31 | "R1Robot has no state-reader or DDS shutdown, and ChannelFactoryInitialize is process-global: " | Statement / continuation | Contributes "R1Robot has no state-reader or DDS shutdown, and ChannelFactoryInitialize is process-global: " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | "this backend process keeps them until it exits" | Statement / continuation | Contributes "this backend process keeps them until it exits" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | # Status of one stream in R1StateReader.get_stream_health() -&gt; connection state. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | _STREAM = { | Assignment / annotation | Updates _STREAM from {'OK': ConnectionState.CONNECTED, 'STALE': ConnectionState.STALE, 'WAITING': ConnectionState.CONNECTING}. | Evaluated in module / file scope; state changes may affect later calls. | _STREAM |
| 37 | "OK": ConnectionState.CONNECTED, | Statement / continuation | Contributes "OK": ConnectionState.CONNECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "STALE": ConnectionState.STALE, | Statement / continuation | Contributes "STALE": ConnectionState.STALE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "WAITING": ConnectionState.CONNECTING, | Statement / continuation | Contributes "WAITING": ConnectionState.CONNECTING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | class UnitreeStateReception: | Class definition | Binds UnitreeStateReception with bases object. | Class body is evaluated when the definition is reached. | UnitreeStateReception |
| 44 | """RuntimeHandle for a loaded R1Robot: starts state reception only.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def __init__(self, runtime: Any, config: UnitreeR1RuntimeConfig) -&gt; None: | Function definition | Binds __init__ with arguments self, runtime: Any, config: UnitreeR1RuntimeConfig . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 47 | self._runtime = runtime | Assignment / annotation | Updates self._runtime from runtime. | Evaluated in UnitreeStateReception.__init__; state changes may affect later calls. | self._runtime |
| 48 | self._config = config | Assignment / annotation | Updates self._config from config. | Evaluated in UnitreeStateReception.__init__; state changes may affect later calls. | self._config |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | async def start(self) -&gt; None: | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 51 | if not self._config.initialize_dds: | Conditional | Checks not self._config.initialize_dds. | Only the matching branch executes in UnitreeStateReception.start. | Branch body |
| 52 | raise RuntimeUnavailable( | Exception | Raises RuntimeUnavailable(f'state reception needs DDS owned by this process ({INITIALIZE_DDS_ENV}=true)'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 53 | f"state reception needs DDS owned by this process ({INITIALIZE_DDS_ENV}=true)" | Statement / continuation | Contributes f"state reception needs DDS owned by this process ({INITIALIZE_DDS_ENV}=true)" to the surrounding expression, declaration or configuration. | Interpreted in UnitreeStateReception.start; effects depend on adjacent lines. | Enclosing construct |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | self._runtime.start_state_reader() | Function or method call | Applies self._runtime.start_state_reader to the configured arguments. | Runs when UnitreeStateReception.start reaches the expression. | self._runtime.start_state_reader |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | async def stop(self) -&gt; None: | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 58 | if self._config.initialize_dds or getattr(self._runtime, "state_started", False): | Conditional | Checks self._config.initialize_dds or getattr(self._runtime, 'state_started', False). | Only the matching branch executes in UnitreeStateReception.stop. | Branch body |
| 59 | raise RuntimeNotReleasable(NO_SHUTDOWN_DETAIL) | Exception | Raises RuntimeNotReleasable(NO_SHUTDOWN_DETAIL). | Unwinds until a compatible handler catches it. | Exception handlers |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def _issue(code: str, severity: Severity, message: str, subsystem: str, now: float, retryable: bool = False) -&gt; RobotIssue: | Function definition | Binds _issue with arguments code: str, severity: Severity, message: str, subsystem: str, now: float, retryable: bool=False . | Defines the callable during module or class initialization; body runs on invocation. | _issue |
| 63 | return RobotIssue(code=code, severity=severity, message=message, subsystem=subsystem, retryable=retryable, timestamp=now) | Return | Exits with RobotIssue(code=code, severity=severity, message=message, subsystem=subsystem, retryable=retryable, timestamp=now). | Control and any result return to the caller. | Caller |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def stream_freshness(stream: dict[str, Any]) -&gt; Freshness: | Function definition | Binds stream_freshness with arguments stream: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | stream_freshness |
| 67 | """Stage 11 freshness of one R1 stream from the runtime's own health (status, age, timeout).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 68 | age = stream.get("age_sec") | Assignment / annotation | Updates age from stream.get('age_sec'). | Evaluated in stream_freshness; state changes may affect later calls. | age |
| 69 | timeout_ms = int(round(float(stream.get("timeout_sec") or 0.0) * 1000)) | Assignment / annotation | Updates timeout_ms from int(round(float(stream.get('timeout_sec') or 0.0) * 1000)). | Evaluated in stream_freshness; state changes may affect later calls. | timeout_ms |
| 70 | return Freshness( | Return | Exits with Freshness(received=int(stream.get('count') or 0) &gt; 0, last_update=None, age_ms=int(round(age * 1000)) if age is not None else None, stale=stream…. | Control and any result return to the caller. | Caller |
| 71 | received=int(stream.get("count") or 0) &gt; 0, | Function or method call | Applies int to stream.get('count') or 0. | Runs when stream_freshness reaches the expression. | int |
| 72 | # The runtime keeps monotonic times only; no wall-clock receive time. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | last_update=None, | Statement / continuation | Contributes last_update=None, to the surrounding expression, declaration or configuration. | Interpreted in stream_freshness; effects depend on adjacent lines. | Enclosing construct |
| 74 | age_ms=int(round(age * 1000)) if age is not None else None, | Function or method call | Applies int to round(age * 1000). | Runs when stream_freshness reaches the expression. | int |
| 75 | stale=stream.get("status") != "OK", | Function or method call | Applies stream.get to 'status'. | Runs when stream_freshness reaches the expression. | stream.get |
| 76 | stale_after_ms=timeout_ms, | Statement / continuation | Contributes stale_after_ms=timeout_ms, to the surrounding expression, declaration or configuration. | Interpreted in stream_freshness; effects depend on adjacent lines. | Enclosing construct |
| 77 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def unitree_evidence(runtime: Optional[Any], config: UnitreeR1RuntimeConfig, integration_pending: bool) -&gt; RuntimeEvidence: | Function definition | Binds unitree_evidence with arguments runtime: Optional[Any], config: UnitreeR1RuntimeConfig, integration_pending: bool . | Defines the callable during module or class initialization; body runs on invocation. | unitree_evidence |
| 81 | """Evidence from adapter state and configuration; ``runtime`` None = not loaded.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 82 | now = time.time() * 1000.0 | Assignment / annotation | Updates now from time.time() * 1000.0. | Evaluated in unitree_evidence; state changes may affect later calls. | now |
| 83 | issues: list[RobotIssue] = [] | Assignment / annotation | Updates issues from []. | Evaluated in unitree_evidence; state changes may affect later calls. | issues |
| 84 | if integration_pending: | Conditional | Checks integration_pending. | Only the matching branch executes in unitree_evidence. | Branch body |
| 85 | issues.append(_issue( | Function or method call | Applies issues.append to _issue('INTEGRATION_PENDING', Severity.INFO, 'Unitree R1 has no dashboard telemetry or command paths yet', 'dashboard', now). | Runs when unitree_evidence reaches the expression. | issues.append |
| 86 | "INTEGRATION_PENDING", Severity.INFO, | Statement / continuation | Contributes "INTEGRATION_PENDING", Severity.INFO, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 87 | "Unitree R1 has no dashboard telemetry or command paths yet", "dashboard", now, | Statement / continuation | Contributes "Unitree R1 has no dashboard telemetry or command paths yet", "dashboard", now, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 88 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 89 | reason = config.unavailable_reason() | Assignment / annotation | Updates reason from config.unavailable_reason(). | Evaluated in unitree_evidence; state changes may affect later calls. | reason |
| 90 | if reason: | Conditional | Checks reason. | Only the matching branch executes in unitree_evidence. | Branch body |
| 91 | issues.append(_issue("INTERFACE_NOT_CONFIGURED", Severity.INFO, f"R1 runtime unavailable: {reason}", "runtime", now)) | Function or method call | Applies issues.append to _issue('INTERFACE_NOT_CONFIGURED', Severity.INFO, f'R1 runtime unavailable: {reason}', 'runtime', now). | Runs when unitree_evidence reaches the expression. | issues.append |
| 92 | elif not config.initialize_dds: | Conditional | Checks not config.initialize_dds. | Only the matching branch executes in unitree_evidence. | Branch body |
| 93 | issues.append(_issue( | Function or method call | Applies issues.append to _issue('DDS_NOT_OWNED', Severity.INFO, f'This backend does not initialize DDS for the R1 ({INITIALIZE_DDS_ENV} not set); state reception cannot …. | Runs when unitree_evidence reaches the expression. | issues.append |
| 94 | "DDS_NOT_OWNED", Severity.INFO, | Statement / continuation | Contributes "DDS_NOT_OWNED", Severity.INFO, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 95 | f"This backend does not initialize DDS for the R1 ({INITIALIZE_DDS_ENV} not set); state reception cannot start", | Statement / continuation | Contributes f"This backend does not initialize DDS for the R1 ({INITIALIZE_DDS_ENV} not set); state reception cannot start", to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 96 | "runtime", now, | Statement / continuation | Contributes "runtime", now, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 97 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 98 | extensions: dict[str, Any] = { | Assignment / annotation | Updates extensions from {'network_interface': config.network_interface, 'initialize_dds': config.initialize_dds, 'hardware_tested': False, 'physical_state_reception': 'test_later'}. | Evaluated in unitree_evidence; state changes may affect later calls. | extensions |
| 99 | "network_interface": config.network_interface, | Statement / continuation | Contributes "network_interface": config.network_interface, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 100 | "initialize_dds": config.initialize_dds, | Statement / continuation | Contributes "initialize_dds": config.initialize_dds, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 101 | "hardware_tested": False, | Statement / continuation | Contributes "hardware_tested": False, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 102 | "physical_state_reception": "test_later", | Statement / continuation | Contributes "physical_state_reception": "test_later", to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | if runtime is None: | Conditional | Checks runtime is None. | Only the matching branch executes in unitree_evidence. | Branch body |
| 106 | issues.append(_issue("RUNTIME_NOT_LOADED", Severity.INFO, "R1Robot runtime not loaded in this backend process", "runtime", now)) | Function or method call | Applies issues.append to _issue('RUNTIME_NOT_LOADED', Severity.INFO, 'R1Robot runtime not loaded in this backend process', 'runtime', now). | Runs when unitree_evidence reaches the expression. | issues.append |
| 107 | return RuntimeEvidence( | Return | Exits with RuntimeEvidence(connection=ConnectionState.OFFLINE, detail=f'R1Robot runtime not loaded ({config.describe()})', hops=[ConnectionHop(key='runtime…. | Control and any result return to the caller. | Caller |
| 108 | connection=ConnectionState.OFFLINE, | Statement / continuation | Contributes connection=ConnectionState.OFFLINE, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 109 | detail=f"R1Robot runtime not loaded ({config.describe()})", | Function or method call | Applies config.describe to the configured arguments. | Runs when unitree_evidence reaches the expression. | config.describe |
| 110 | hops=[ | Statement / continuation | Contributes hops=[ to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 111 | ConnectionHop(key="runtime", label="R1 runtime", state=ConnectionState.OFFLINE, detail="Not loaded"), | Function or method call | Applies ConnectionHop to the configured arguments. | Runs when unitree_evidence reaches the expression. | ConnectionHop |
| 112 | ConnectionHop(key="dds", label="DDS", state=ConnectionState.OFFLINE, detail="Not initialized by this process"), | Function or method call | Applies ConnectionHop to the configured arguments. | Runs when unitree_evidence reaches the expression. | ConnectionHop |
| 113 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | telemetry=None, | Statement / continuation | Contributes telemetry=None, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 115 | transport_initialized=False, | Statement / continuation | Contributes transport_initialized=False, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 116 | state_reception_started=False, | Statement / continuation | Contributes state_reception_started=False, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 117 | issues=issues, | Statement / continuation | Contributes issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 118 | extensions=extensions, | Statement / continuation | Contributes extensions=extensions, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 119 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | started = bool(getattr(runtime, "state_started", False)) | Assignment / annotation | Updates started from bool(getattr(runtime, 'state_started', False)). | Evaluated in unitree_evidence; state changes may affect later calls. | started |
| 122 | transport = bool(config.initialize_dds) | Assignment / annotation | Updates transport from bool(config.initialize_dds). | Evaluated in unitree_evidence; state changes may affect later calls. | transport |
| 123 | extensions["state_reader_started"] = started | Assignment / annotation | Updates extensions['state_reader_started'] from started. | Evaluated in unitree_evidence; state changes may affect later calls. | extensions['state_reader_started'] |
| 124 | runtime_hop = ConnectionHop(key="runtime", label="R1 runtime", state=ConnectionState.CONNECTED, detail="R1Robot loaded") | Assignment / annotation | Updates runtime_hop from ConnectionHop(key='runtime', label='R1 runtime', state=ConnectionState.CONNECTED, detail='R1Robot loaded'). | Evaluated in unitree_evidence; state changes may affect later calls. | runtime_hop |
| 125 | if not started: | Conditional | Checks not started. | Only the matching branch executes in unitree_evidence. | Branch body |
| 126 | issues.append(_issue( | Function or method call | Applies issues.append to _issue('STATE_READER_NOT_STARTED', Severity.INFO, 'R1 state reader not started: no robot data', 'runtime', now). | Runs when unitree_evidence reaches the expression. | issues.append |
| 127 | "STATE_READER_NOT_STARTED", Severity.INFO, "R1 state reader not started: no robot data", "runtime", now, | Statement / continuation | Contributes "STATE_READER_NOT_STARTED", Severity.INFO, "R1 state reader not started: no robot data", "runtime", now, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 128 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 129 | return RuntimeEvidence( | Return | Exits with RuntimeEvidence(connection=ConnectionState.OFFLINE, detail='R1Robot loaded; state reader not started', hops=[runtime_hop, ConnectionHop(key='dds…. | Control and any result return to the caller. | Caller |
| 130 | connection=ConnectionState.OFFLINE, | Statement / continuation | Contributes connection=ConnectionState.OFFLINE, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 131 | detail="R1Robot loaded; state reader not started", | Statement / continuation | Contributes detail="R1Robot loaded; state reader not started", to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 132 | hops=[runtime_hop, ConnectionHop(key="dds", label="DDS", state=ConnectionState.OFFLINE, detail="No subscriptions")], | Function or method call | Applies ConnectionHop to the configured arguments. | Runs when unitree_evidence reaches the expression. | ConnectionHop |
| 133 | telemetry=None, | Statement / continuation | Contributes telemetry=None, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 134 | transport_initialized=transport, | Statement / continuation | Contributes transport_initialized=transport, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 135 | state_reception_started=False, | Statement / continuation | Contributes state_reception_started=False, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 136 | issues=issues, | Statement / continuation | Contributes issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 137 | extensions=extensions, | Statement / continuation | Contributes extensions=extensions, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | streams = runtime.get_stream_health() | Assignment / annotation | Updates streams from runtime.get_stream_health(). | Evaluated in unitree_evidence; state changes may affect later calls. | streams |
| 141 | states = [] | Assignment / annotation | Updates states from []. | Evaluated in unitree_evidence; state changes may affect later calls. | states |
| 142 | for key in ("lowstate", "secondary_imu"): | Iteration | Binds key for members of ('lowstate', 'secondary_imu'). | Repeats the enclosed operations in unitree_evidence. | Loop body |
| 143 | stream = streams.get(key) or {} | Assignment / annotation | Updates stream from streams.get(key) or {}. | Evaluated in unitree_evidence; state changes may affect later calls. | stream |
| 144 | state = _STREAM.get(stream.get("status"), ConnectionState.CONNECTING) | Assignment / annotation | Updates state from _STREAM.get(stream.get('status'), ConnectionState.CONNECTING). | Evaluated in unitree_evidence; state changes may affect later calls. | state |
| 145 | states.append(state) | Function or method call | Applies states.append to state. | Runs when unitree_evidence reaches the expression. | states.append |
| 146 | if state == ConnectionState.STALE: | Conditional | Checks state == ConnectionState.STALE. | Only the matching branch executes in unitree_evidence. | Branch body |
| 147 | issues.append(_issue( | Function or method call | Applies issues.append to _issue('TELEMETRY_STALE', Severity.WARN, f'{stream.get('topic', key)} stale', 'telemetry', now, retryable=True). | Runs when unitree_evidence reaches the expression. | issues.append |
| 148 | "TELEMETRY_STALE", Severity.WARN, f"{stream.get('topic', key)} stale", "telemetry", now, retryable=True, | Function or method call | Applies stream.get to 'topic', key. | Runs when unitree_evidence reaches the expression. | stream.get |
| 149 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 150 | dds_state = worst_connection(states) | Assignment / annotation | Updates dds_state from worst_connection(states). | Evaluated in unitree_evidence; state changes may affect later calls. | dds_state |
| 151 | issues.append(_issue( | Function or method call | Applies issues.append to _issue('PHYSICAL_TEST_LATER', Severity.INFO, 'R1 state reception is implemented; hardware test later', 'runtime', now). | Runs when unitree_evidence reaches the expression. | issues.append |
| 152 | "PHYSICAL_TEST_LATER", Severity.INFO, "R1 state reception is implemented; hardware test later", "runtime", now, | Statement / continuation | Contributes "PHYSICAL_TEST_LATER", Severity.INFO, "R1 state reception is implemented; hardware test later", "runtime", now, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 153 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 154 | summary = ", ".join(f"{k} {(streams.get(k) or {}).get('status', 'UNKNOWN')}" for k in ("lowstate", "secondary_imu")) | Assignment / annotation | Updates summary from ', '.join((f'{k} {(streams.get(k) or {}).get('status', 'UNKNOWN')}' for k in ('lowstate', 'secondary_imu'))). | Evaluated in unitree_evidence; state changes may affect later calls. | summary |
| 155 | return RuntimeEvidence( | Return | Exits with RuntimeEvidence(connection=worst_connection([runtime_hop.state, dds_state]), detail=f'R1 streams: {summary}', hops=[runtime_hop, ConnectionHop(k…. | Control and any result return to the caller. | Caller |
| 156 | connection=worst_connection([runtime_hop.state, dds_state]), | Function or method call | Applies worst_connection to [runtime_hop.state, dds_state]. | Runs when unitree_evidence reaches the expression. | worst_connection |
| 157 | detail=f"R1 streams: {summary}", | Statement / continuation | Contributes detail=f"R1 streams: {summary}", to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 158 | hops=[runtime_hop, ConnectionHop(key="dds", label="DDS", state=dds_state, detail="rt/lowstate, rt/secondary_imu")], | Function or method call | Applies ConnectionHop to the configured arguments. | Runs when unitree_evidence reaches the expression. | ConnectionHop |
| 159 | telemetry=stream_freshness(streams.get("lowstate") or {}), | Function or method call | Applies stream_freshness to streams.get('lowstate') or {}. | Runs when unitree_evidence reaches the expression. | stream_freshness |
| 160 | transport_initialized=transport, | Statement / continuation | Contributes transport_initialized=transport, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 161 | state_reception_started=True, | Statement / continuation | Contributes state_reception_started=True, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 162 | issues=issues, | Statement / continuation | Contributes issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 163 | extensions=extensions, | Statement / continuation | Contributes extensions=extensions, to the surrounding expression, declaration or configuration. | Interpreted in unitree_evidence; effects depend on adjacent lines. | Enclosing construct |
| 164 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | def unitree_mock_evidence(runtime: Any) -&gt; RuntimeEvidence: | Function definition | Binds unitree_mock_evidence with arguments runtime: Any . | Defines the callable during module or class initialization; body runs on invocation. | unitree_mock_evidence |
| 168 | """Evidence of the dashboard's simulated R1 (mock mode, ``mock_runtime.SimulatedR1Robot``).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 169 | now = time.time() * 1000.0 | Assignment / annotation | Updates now from time.time() * 1000.0. | Evaluated in unitree_mock_evidence; state changes may affect later calls. | now |
| 170 | started = runtime.state_started | Assignment / annotation | Updates started from runtime.state_started. | Evaluated in unitree_mock_evidence; state changes may affect later calls. | started |
| 171 | hop = ConnectionHop(key="feed", label="Mock feed", state=ConnectionState.CONNECTED if started else ConnectionState.CONNECTING, | Assignment / annotation | Updates hop from ConnectionHop(key='feed', label='Mock feed', state=ConnectionState.CONNECTED if started else ConnectionState.CONNECTING, detail='Simulated R1 state reader; DDS…. | Evaluated in unitree_mock_evidence; state changes may affect later calls. | hop |
| 172 | detail="Simulated R1 state reader; DDS and the robot are not used") | Statement / continuation | Contributes detail="Simulated R1 state reader; DDS and the robot are not used") to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 173 | issues = [RobotIssue(code="DATA_SIMULATED", severity=Severity.INFO, message="Mock mode: all R1 data is simulated", | Assignment / annotation | Updates issues from [RobotIssue(code='DATA_SIMULATED', severity=Severity.INFO, message='Mock mode: all R1 data is simulated', subsystem='dashboard', retryable=False, timestamp=now…. | Evaluated in unitree_mock_evidence; state changes may affect later calls. | issues |
| 174 | subsystem="dashboard", retryable=False, timestamp=now)] | Statement / continuation | Contributes subsystem="dashboard", retryable=False, timestamp=now)] to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 175 | return RuntimeEvidence( | Return | Exits with RuntimeEvidence(connection=hop.state, detail='Mock feed: simulated R1 data', hops=[hop], telemetry=stream_freshness(runtime.get_stream_health()[…. | Control and any result return to the caller. | Caller |
| 176 | connection=hop.state, | Statement / continuation | Contributes connection=hop.state, to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 177 | detail="Mock feed: simulated R1 data", | Statement / continuation | Contributes detail="Mock feed: simulated R1 data", to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 178 | hops=[hop], | Statement / continuation | Contributes hops=[hop], to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 179 | telemetry=stream_freshness(runtime.get_stream_health()["lowstate"]) if started else None, | Function or method call | Applies stream_freshness to runtime.get_stream_health()['lowstate']. | Runs when unitree_mock_evidence reaches the expression. | stream_freshness |
| 180 | transport_initialized=None, | Statement / continuation | Contributes transport_initialized=None, to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 181 | state_reception_started=None, | Statement / continuation | Contributes state_reception_started=None, to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 182 | issues=issues, | Statement / continuation | Contributes issues=issues, to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 183 | extensions={"network_interface": "simulation", "initialize_dds": False, "hardware_tested": False, "simulated": True}, | Statement / continuation | Contributes extensions={"network_interface": "simulation", "initialize_dds": False, "hardware_tested": False, "simulated": True}, to the surrounding expression, declaration or configuration. | Interpreted in unitree_mock_evidence; effects depend on adjacent lines. | Enclosing construct |
| 184 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-de85983446ee93"></a>

#### 10.332 Booster_T2/dashboard/backend/app/robots/unitree_r1/manipulation.py

- Package and format — · python · dashboard Python service. 52 lines.
- Role Unitree R1 manipulation in the common model (Stage 27): integration pending..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/models/manipulation.py](part_036.md#f-acaae012c00999), [Booster_T2/dashboard/backend/app/models/perception.py](part_036.md#f-a79f79f80fa5cc), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/perception.py](part_038.md#f-4f07d1c6e7f195), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/perception.py](#f-fff099de5fa7ff).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/manipulation.py](part_039.md#f-c29e30fc7763a8), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60).
- Definitions unitree_manipulation_snapshot L41.

**Original source with line numbers**

```python
    1  """Unitree R1 manipulation in the common model (Stage 27): integration pending.
    2  
    3  What the Unitree R1 project has (audited read-only, not modified):
    4  
    5  * an arm action service contract (``data/arm_action_inventory``: preset
    6    ``ExecuteAction(id)``, custom ``ExecuteAction(name)``, ``StopCustomAction``,
    7    ``GetActionList``) reached through the project's own C++ arm action gates,
    8    with commands disabled by default and direct ``rt/arm_sdk`` / LowCmd use
    9    forbidden by its policy;
   10  * an arm action state contract (``rt/arm/action/state``: holding, id, name)
   11    whose DDS type is unresolved and whose subscriber the project does not
   12    allow yet;
   13  * no arm action path through ``R1CommandManager`` (the dashboard's Unitree
   14    command authority for motions).
   15  
   16  So the dashboard shows the R1's manipulation as integration pending: no
   17  action catalog (the robot reports it through ``GetActionList``; a sample file
   18  is not the robot's catalog), no requests, no arm state. Nothing here loads,
   19  builds or starts the R1 runtime, reads DDS or calls the arm action gates.
   20  """
   21  
   22  from __future__ import annotations
   23  
   24  from typing import Optional
   25  
   26  from app.models.manipulation import ManipulationIssue, ManipulationSnapshot
   27  from app.models.perception import PerceptionSnapshot
   28  from app.models.robots import CapabilitySupport
   29  from app.robots.manipulation import no_manipulation_snapshot
   30  
   31  UNITREE_R1_ID = "unitree_r1"
   32  
   33  DETAIL = ("R1 arm actions run through the Unitree R1 project's arm action service (its own gates); "
   34            "the dashboard has no path to it yet: integration pending")
   35  ACTIVITY_REASON = ("R1 arm action state (rt/arm/action/state: holding, id, name) is documented by the Unitree R1 project; "
   36                     "its DDS type is unresolved and no subscriber is allowed yet")
   37  ARMS_REASON = "No per-arm state is integrated; the R1's joints are on the Sensors page"
   38  ACTIONS_REASON = "The R1 arm action list is reported by the robot's arm service (GetActionList); not read by the dashboard"
   39  
   40  
   41  def unitree_manipulation_snapshot(support: CapabilitySupport, perception: Optional[PerceptionSnapshot]) -> ManipulationSnapshot:
   42      return no_manipulation_snapshot(
   43          UNITREE_R1_ID,
   44          support,
   45          DETAIL if support == "integration_pending" else "Unitree R1: no manipulation in the dashboard",
   46          perception,
   47          activity_reason=ACTIVITY_REASON,
   48          arms_reason=ARMS_REASON,
   49          actions_reason=ACTIONS_REASON,
   50          issues=[ManipulationIssue(code="arm_action_integration_pending", severity="info", message=DETAIL)],
   51          extensions={UNITREE_R1_ID: {"arm_action_service": "integration_pending", "hardware_tested": False}},
   52      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 manipulation in the common model (Stage 27): integration pending. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | What the Unitree R1 project has (audited read-only, not modified): | Statement / continuation | Contributes What the Unitree R1 project has (audited read-only, not modified): to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | * an arm action service contract (``data/arm_action_inventory``: preset | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | ``ExecuteAction(id)``, custom ``ExecuteAction(name)``, ``StopCustomAction``, | Statement / continuation | Contributes ``ExecuteAction(id)``, custom ``ExecuteAction(name)``, ``StopCustomAction``, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ``GetActionList``) reached through the project's own C++ arm action gates, | Statement / continuation | Contributes ``GetActionList``) reached through the project's own C++ arm action gates, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | with commands disabled by default and direct ``rt/arm_sdk`` / LowCmd use | Statement / continuation | Contributes with commands disabled by default and direct ``rt/arm_sdk`` / LowCmd use to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | forbidden by its policy; | Statement / continuation | Contributes forbidden by its policy; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | * an arm action state contract (``rt/arm/action/state``: holding, id, name) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | whose DDS type is unresolved and whose subscriber the project does not | Statement / continuation | Contributes whose DDS type is unresolved and whose subscriber the project does not to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | allow yet; | Statement / continuation | Contributes allow yet; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | * no arm action path through ``R1CommandManager`` (the dashboard's Unitree | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | command authority for motions). | Statement / continuation | Contributes command authority for motions). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | So the dashboard shows the R1's manipulation as integration pending: no | Statement / continuation | Contributes So the dashboard shows the R1's manipulation as integration pending: no to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | action catalog (the robot reports it through ``GetActionList``; a sample file | Statement / continuation | Contributes action catalog (the robot reports it through ``GetActionList``; a sample file to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | is not the robot's catalog), no requests, no arm state. Nothing here loads, | Statement / continuation | Contributes is not the robot's catalog), no requests, no arm state. Nothing here loads, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | builds or starts the R1 runtime, reads DDS or calls the arm action gates. | Statement / continuation | Contributes builds or starts the R1 runtime, reads DDS or calls the arm action gates. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from app.models.manipulation import ManipulationIssue, ManipulationSnapshot | Python import | from app.models.manipulation import ManipulationIssue, ManipulationSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.perception import PerceptionSnapshot | Python import | from app.models.perception import PerceptionSnapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from app.models.robots import CapabilitySupport | Python import | from app.models.robots import CapabilitySupport | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from app.robots.manipulation import no_manipulation_snapshot | Python import | from app.robots.manipulation import no_manipulation_snapshot | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | UNITREE_R1_ID = "unitree_r1" | Assignment / annotation | Updates UNITREE_R1_ID from 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_R1_ID |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | DETAIL = ("R1 arm actions run through the Unitree R1 project's arm action service (its own gates); " | Assignment / annotation | Updates DETAIL from "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending". | Evaluated in module / file scope; state changes may affect later calls. | DETAIL |
| 34 | "the dashboard has no path to it yet: integration pending") | Statement / continuation | Contributes "the dashboard has no path to it yet: integration pending") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ACTIVITY_REASON = ("R1 arm action state (rt/arm/action/state: holding, id, name) is documented by the Unitree R1 project; " | Assignment / annotation | Updates ACTIVITY_REASON from 'R1 arm action state (rt/arm/action/state: holding, id, name) is documented by the Unitree R1 project; its DDS type is unresolved and no subscriber is allowed …. | Evaluated in module / file scope; state changes may affect later calls. | ACTIVITY_REASON |
| 36 | "its DDS type is unresolved and no subscriber is allowed yet") | Statement / continuation | Contributes "its DDS type is unresolved and no subscriber is allowed yet") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ARMS_REASON = "No per-arm state is integrated; the R1's joints are on the Sensors page" | Assignment / annotation | Updates ARMS_REASON from "No per-arm state is integrated; the R1's joints are on the Sensors page". | Evaluated in module / file scope; state changes may affect later calls. | ARMS_REASON |
| 38 | ACTIONS_REASON = "The R1 arm action list is reported by the robot's arm service (GetActionList); not read by the dashboard" | Assignment / annotation | Updates ACTIONS_REASON from "The R1 arm action list is reported by the robot's arm service (GetActionList); not read by the dashboard". | Evaluated in module / file scope; state changes may affect later calls. | ACTIONS_REASON |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def unitree_manipulation_snapshot(support: CapabilitySupport, perception: Optional[PerceptionSnapshot]) -&gt; ManipulationSnapshot: | Function definition | Binds unitree_manipulation_snapshot with arguments support: CapabilitySupport, perception: Optional[PerceptionSnapshot] . | Defines the callable during module or class initialization; body runs on invocation. | unitree_manipulation_snapshot |
| 42 | return no_manipulation_snapshot( | Return | Exits with no_manipulation_snapshot(UNITREE_R1_ID, support, DETAIL if support == 'integration_pending' else 'Unitree R1: no manipulation in the dashboard',…. | Control and any result return to the caller. | Caller |
| 43 | UNITREE_R1_ID, | Statement / continuation | Contributes UNITREE_R1_ID, to the surrounding expression, declaration or configuration. | Interpreted in unitree_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 44 | support, | Statement / continuation | Contributes support, to the surrounding expression, declaration or configuration. | Interpreted in unitree_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 45 | DETAIL if support == "integration_pending" else "Unitree R1: no manipulation in the dashboard", | Statement / continuation | Contributes DETAIL if support == "integration_pending" else "Unitree R1: no manipulation in the dashboard", to the surrounding expression, declaration or configuration. | Interpreted in unitree_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 46 | perception, | Statement / continuation | Contributes perception, to the surrounding expression, declaration or configuration. | Interpreted in unitree_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 47 | activity_reason=ACTIVITY_REASON, | Statement / continuation | Contributes activity_reason=ACTIVITY_REASON, to the surrounding expression, declaration or configuration. | Interpreted in unitree_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 48 | arms_reason=ARMS_REASON, | Statement / continuation | Contributes arms_reason=ARMS_REASON, to the surrounding expression, declaration or configuration. | Interpreted in unitree_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 49 | actions_reason=ACTIONS_REASON, | Statement / continuation | Contributes actions_reason=ACTIONS_REASON, to the surrounding expression, declaration or configuration. | Interpreted in unitree_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 50 | issues=[ManipulationIssue(code="arm_action_integration_pending", severity="info", message=DETAIL)], | Function or method call | Applies ManipulationIssue to the configured arguments. | Runs when unitree_manipulation_snapshot reaches the expression. | ManipulationIssue |
| 51 | extensions={UNITREE_R1_ID: {"arm_action_service": "integration_pending", "hardware_tested": False}}, | Statement / continuation | Contributes extensions={UNITREE_R1_ID: {"arm_action_service": "integration_pending", "hardware_tested": False}}, to the surrounding expression, declaration or configuration. | Interpreted in unitree_manipulation_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 52 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6bb586a2303358"></a>

#### 10.333 Booster_T2/dashboard/backend/app/robots/unitree_r1/mock_runtime.py

- Package and format — · python · dashboard Python service. 278 lines.
- Role Unitree R1 mock runtime: simulated R1 data for the dashboard's mock mode..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/ai.py](part_035.md#f-d3f68ac7172edc), [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/ai.py](part_036.md#f-4aee6b9d0e4589), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](#f-1899c265c24887).
- Referenced by [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70).
- Definitions load_joint_mapping L76, SimulatedR1Robot L94, UnitreeMockReception L182, UnitreeMockTelemetry L203, __init__ L101, start_state_reader L107, _t L112, _stream L115, get_stream_health L122, get_joint_states L125, get_imu_state L144, get_diagnostics L160, get_command_status L172, get_system_status L177, __init__ L185, start L188, stop L191, __init__ L208, source L214, ai_state L217, snapshot L221.

**Original source with line numbers**

```python
    1  """Unitree R1 mock runtime: simulated R1 data for the dashboard's mock mode.
    2  
    3  In mock mode (``DASHBOARD_MOCK_MODE`` and ``DASHBOARD_UNITREE_R1_MOCK``) the
    4  backend hosts this simulation next to the Booster mock feed, so selecting the
    5  R1 shows R1-shaped data. Nothing here is connected to a robot:
    6  
    7  * ``SimulatedR1Robot`` answers the read-only part of ``R1Robot``'s interface
    8    (``start_state_reader``, ``get_stream_health``, ``get_joint_states``,
    9    ``get_imu_state``, ``get_diagnostics``, ``get_command_status``,
   10    ``get_system_status``) in the real reader's formats, so the existing R1
   11    mapping code (sensors, safety, motions facts) runs unchanged on it. Joint
   12    names come from the R1 project's ``config/r1_joint_mapping.json`` (read-only).
   13    It imports no Unitree module or SDK, initializes no DDS and writes nothing.
   14  * ``UnitreeMockTelemetry`` turns it into the common ``DashboardSnapshot``
   15    (``source = MOCK``). The R1 has no bridge and no dashboard teleop path:
   16    those blocks say so (no stream, teleop UNAVAILABLE, zero velocity limits).
   17  * Its runtime evidence (one "Mock feed" hop) is ``lifecycle.unitree_mock_evidence``.
   18  
   19  Every snapshot, sensor group and evidence item is labelled MOCK; physical
   20  execution stays disabled (the command session is never enabled or armed).
   21  """
   22  
   23  from __future__ import annotations
   24  
   25  import json
   26  import math
   27  import time
   28  from pathlib import Path
   29  from typing import Any, Callable, Optional
   30  
   31  from app import __version__
   32  from app.models.ai import AiState
   33  from app.models.robots import CAPABILITY_KEYS
   34  from app.models.status import (
   35      Alert,
   36      ApplicationState,
   37      BackendInfo,
   38      BridgeStatus,
   39      CapabilityState,
   40      CapabilityStatus,
   41      Connections,
   42      DashboardSnapshot,
   43      DataSource,
   44      ExecutionState,
   45      Freshness,
   46      ImuSummary,
   47      JointState,
   48      Link,
   49      LinkState,
   50      LocomotionLimitsModel,
   51      MotorSummary,
   52      RobotLiveState,
   53      RobotStatus,
   54      RobotTopicStatus,
   55      Severity,
   56      SubsystemState,
   57      SystemHealth,
   58      TeleopState,
   59      TeleopStatus,
   60  )
   61  from app.robots.unitree_r1.lifecycle import stream_freshness
   62  
   63  UNITREE_R1_ID = "unitree_r1"
   64  JOINT_MAPPING = Path("config") / "r1_joint_mapping.json"
   65  JOINT_LAYOUT = "R1 (config/r1_joint_mapping.json)"
   66  MAX_MAPPING_BYTES = 64 * 1024
   67  # Rates of the simulated streams (display only).
   68  LOWSTATE_HZ = 500.0
   69  IMU_HZ = 200.0
   70  STREAM_TIMEOUT_S = 1.0
   71  SIMULATED = "simulated by the dashboard's mock mode; no DDS, no robot"
   72  # "No such stream for this robot" (the R1 has no bridge / dashboard teleop status).
   73  NO_STREAM = Freshness(received=False, stale=True, stale_after_ms=0)
   74  
   75  
   76  def load_joint_mapping(workspace: Path) -> list[dict[str, Any]]:
   77      """The R1 joint layout from the R1 project (read-only), or 26 generic joints without it."""
   78      path = workspace / JOINT_MAPPING
   79      try:
   80          if path.is_file() and path.stat().st_size <= MAX_MAPPING_BYTES:
   81              items = json.loads(path.read_text(encoding="utf-8"))
   82              mapping = [
   83                  {"logical_index": int(i["logical_index"]), "idl_index": int(i["idl_index"]), "name": str(i["name"])}
   84                  for i in items
   85                  if isinstance(i, dict) and {"logical_index", "idl_index", "name"} <= set(i)
   86              ]
   87              if mapping:
   88                  return mapping
   89      except (OSError, ValueError, TypeError):
   90          pass
   91      return [{"logical_index": i, "idl_index": i, "name": f"joint_{i:02d}"} for i in range(26)]
   92  
   93  
   94  class SimulatedR1Robot:
   95      """The read-only surface of ``R1Robot`` with simulated values (mock mode only)."""
   96  
   97      network_interface = "simulation"
   98      initialize_dds = False
   99      simulated = True
  100  
  101      def __init__(self, joints: list[dict[str, Any]], clock: Callable[[], float] = time.monotonic) -> None:
  102          self._joints = joints
  103          self._clock = clock
  104          self._started_at: Optional[float] = None
  105          self.state_started = False
  106  
  107      def start_state_reader(self) -> None:
  108          if not self.state_started:
  109              self._started_at = self._clock()
  110              self.state_started = True
  111  
  112      def _t(self) -> float:
  113          return 0.0 if self._started_at is None else self._clock() - self._started_at
  114  
  115      def _stream(self, topic: str, rate_hz: float) -> dict[str, Any]:
  116          if not self.state_started:
  117              return {"topic": topic, "count": 0, "status": "WAITING", "age_sec": None, "timeout_sec": STREAM_TIMEOUT_S,
  118                      "average_hz": 0.0, "rolling_hz": 0.0}
  119          return {"topic": topic, "count": max(1, int(self._t() * rate_hz)), "status": "OK", "age_sec": 1.0 / rate_hz,
  120                  "timeout_sec": STREAM_TIMEOUT_S, "average_hz": rate_hz, "rolling_hz": rate_hz}
  121  
  122      def get_stream_health(self) -> dict[str, Any]:
  123          return {"lowstate": self._stream("rt/lowstate", LOWSTATE_HZ), "secondary_imu": self._stream("rt/secondary_imu", IMU_HZ)}
  124  
  125      def get_joint_states(self) -> list[dict[str, Any]]:
  126          if not self.state_started:
  127              return []
  128          t = self._t()
  129          joints = []
  130          for item in self._joints:
  131              i = item["logical_index"]
  132              phase = 0.6 * t + 0.45 * i
  133              joints.append({
  134                  **item,
  135                  "available": True,
  136                  "mode": 1,
  137                  "q": round(0.12 * math.sin(phase), 4),
  138                  "dq": round(0.072 * math.cos(phase), 4),
  139                  "tau_est": round(0.9 * math.sin(phase + 0.7), 3),
  140                  "temperature": [34 + i % 6 + round(math.sin(0.02 * t + i), 1), 33 + i % 5],
  141              })
  142          return joints
  143  
  144      def get_imu_state(self) -> dict[str, Any]:
  145          if not self.state_started:
  146              return {"available": False, "quaternion": [], "gyroscope": [], "accelerometer": [], "rpy": []}
  147          t = self._t()
  148          roll, pitch, yaw = 0.02 * math.sin(0.8 * t), 0.015 * math.cos(0.5 * t), 0.2 * math.sin(0.05 * t)
  149          cr, sr, cp, sp, cy, sy = (math.cos(roll / 2), math.sin(roll / 2), math.cos(pitch / 2), math.sin(pitch / 2),
  150                                    math.cos(yaw / 2), math.sin(yaw / 2))
  151          return {
  152              "available": True,
  153              "quaternion": [round(v, 5) for v in (cr * cp * cy + sr * sp * sy, sr * cp * cy - cr * sp * sy,
  154                                                   cr * sp * cy + sr * cp * sy, cr * cp * sy - sr * sp * cy)],
  155              "gyroscope": [round(0.016 * math.cos(0.8 * t), 4), round(-0.0075 * math.sin(0.5 * t), 4), round(0.01 * math.cos(0.05 * t), 4)],
  156              "accelerometer": [round(0.05 * math.sin(0.3 * t), 3), round(0.04 * math.cos(0.4 * t), 3), 9.81],
  157              "rpy": [round(roll, 5), round(pitch, 5), round(yaw, 5)],
  158          }
  159  
  160      def get_diagnostics(self) -> dict[str, Any]:
  161          joints = self.get_joint_states()
  162          available = sum(1 for j in joints if j["available"])
  163          return {
  164              "overall_status": "OK" if self.state_started else "WAITING",
  165              "streams": self.get_stream_health(),
  166              "joint_state": {"expected_joint_count": len(self._joints), "available_joint_count": available,
  167                              "all_available": available == len(self._joints), "decoder_ok": True, "decoder_error": None},
  168              "imu_state": {"available": self.state_started},
  169              "safety": {"read_only": True, "publisher": False, "lowcmd_used": False, "robot_command_sent": False},
  170          }
  171  
  172      def get_command_status(self) -> dict[str, Any]:
  173          # The simulated session is never enabled, initialized or armed: physical execution stays disabled.
  174          return {"enable_commands": False, "initialized": False, "armed": False, "accepted_posture": "UNKNOWN",
  175                  "last_command": None, "last_result": None, "last_error": None, "audit_enabled": False, "audit_log_path": None}
  176  
  177      def get_system_status(self) -> dict[str, Any]:
  178          return {"network_interface": self.network_interface, "state_reader_started": self.state_started,
  179                  "command": self.get_command_status(), "simulated": True}
  180  
  181  
  182  class UnitreeMockReception:
  183      """RuntimeHandle of the mock runtime: starts the simulated reader; stopping holds nothing."""
  184  
  185      def __init__(self, runtime: SimulatedR1Robot) -> None:
  186          self._runtime = runtime
  187  
  188      async def start(self) -> None:
  189          self._runtime.start_state_reader()
  190  
  191      async def stop(self) -> None:
  192          return None
  193  
  194  
  195  _CAPABILITY_STATE = {
  196      "supported": (CapabilityState.AVAILABLE, "Simulated (mock mode)"),
  197      "test_later": (CapabilityState.TEST_LATER, "Implemented; hardware test later"),
  198      "integration_pending": (CapabilityState.UNAVAILABLE, "Integration pending"),
  199      "unsupported": (CapabilityState.UNAVAILABLE, "Not supported"),
  200  }
  201  
  202  
  203  class UnitreeMockTelemetry:
  204      """TelemetryPath for the mock R1: the common snapshot from ``SimulatedR1Robot``."""
  205  
  206      robot_id = UNITREE_R1_ID
  207  
  208      def __init__(self, runtime: SimulatedR1Robot, support: Callable[[str], str], started: Optional[float] = None) -> None:
  209          self._runtime = runtime
  210          self._support = support
  211          self._started = time.monotonic() if started is None else started
  212  
  213      @property
  214      def source(self) -> DataSource:
  215          return DataSource.MOCK
  216  
  217      def ai_state(self, limit: int = 100) -> AiState:
  218          return AiState(robot_id=UNITREE_R1_ID, source=DataSource.MOCK, subtitle_topic="", messages=0, entries=[],
  219                         control_available=False, control_detail="The R1 runtime has no AI conversation interface")
  220  
  221      def snapshot(self) -> DashboardSnapshot:
  222          uptime = time.monotonic() - self._started
  223          streams = self._runtime.get_stream_health()
  224          low, imu_fresh = stream_freshness(streams["lowstate"]), stream_freshness(streams["secondary_imu"])
  225          raw = [j for j in self._runtime.get_joint_states() if j.get("available")]
  226          joints = [JointState(index=j["logical_index"], name=j["name"], q=j["q"], dq=j["dq"], tau=j["tau_est"],
  227                               temp_c=max(j["temperature"])) for j in raw]
  228          motors = None
  229          if joints:
  230              hottest = max(joints, key=lambda j: j.temp_c or 0.0)
  231              motors = MotorSummary(count=len(joints), max_temp_c=hottest.temp_c,
  232                                    mean_temp_c=round(sum(j.temp_c or 0.0 for j in joints) / len(joints), 2),
  233                                    hottest_index=hottest.index)
  234          imu = self._runtime.get_imu_state()
  235          imu_summary = None
  236          if imu["available"]:
  237              roll, pitch, yaw = imu["rpy"]
  238              imu_summary = ImuSummary(roll=roll, pitch=pitch, yaw=yaw, gyro=imu["gyroscope"], acc=imu["accelerometer"])
  239          mock_link = Link(state=LinkState.MOCK, detail=f"R1 data {SIMULATED}")
  240          capabilities = []
  241          for key in CAPABILITY_KEYS:
  242              state, detail = _CAPABILITY_STATE.get(self._support(key), (CapabilityState.UNAVAILABLE, ""))
  243              capabilities.append(CapabilityStatus(key=key, label=key.capitalize(), state=state, detail=detail))
  244          return DashboardSnapshot(
  245              robot_id=UNITREE_R1_ID,
  246              source=DataSource.MOCK,
  247              server_time=time.time() * 1000.0,
  248              backend=BackendInfo(version=__version__, uptime_s=uptime, mode=DataSource.MOCK),
  249              connections=Connections(backend_ros=Link(state=LinkState.MOCK, detail="Mock feed: no DDS participant"), ros_robot=mock_link),
  250              robot=RobotStatus(link=mock_link, sdk=SubsystemState.MOCK, sdk_detail="Unitree SDK not used (mock mode)",
  251                                application_state=ApplicationState.UNKNOWN, robot_mode=None,
  252                                execution=ExecutionState.DRY_RUN, uptime_s=uptime),
  253              # The R1 has no dashboard bridge and no dashboard teleop path: no such streams.
  254              bridge=BridgeStatus(freshness=NO_STREAM),
  255              teleop=TeleopStatus(state=TeleopState.UNAVAILABLE, reason="R1 teleop integration pending", freshness=NO_STREAM),
  256              robot_state=RobotLiveState(
  257                  link=mock_link,
  258                  imu=imu_summary,
  259                  motors=motors,
  260                  joints=joints,
  261                  joint_layout=JOINT_LAYOUT,
  262                  topics=[
  263                      RobotTopicStatus(key="lowstate", topic="rt/lowstate (simulated)", rate_hz=streams["lowstate"]["rolling_hz"], freshness=low),
  264                      RobotTopicStatus(key="secondary_imu", topic="rt/secondary_imu (simulated)",
  265                                       rate_hz=streams["secondary_imu"]["rolling_hz"], freshness=imu_fresh),
  266                  ],
  267              ),
  268              capabilities=capabilities,
  269              health=[
  270                  SystemHealth(key="runtime", label="R1 runtime", state=SubsystemState.MOCK, detail="Simulated R1 runtime"),
  271                  SystemHealth(key="state_reader", label="R1 state reader", state=SubsystemState.MOCK,
  272                               detail="rt/lowstate, rt/secondary_imu simulated"),
  273              ],
  274              alerts=[Alert(severity=Severity.INFO, subsystem="dashboard", message="Mock mode: all R1 data is simulated (no DDS, no robot)")],
  275              # No dashboard teleop path for the R1: no velocity is accepted.
  276              limits=LocomotionLimitsModel(vx_max=0.0, vy_max=0.0, vyaw_max=0.0),
  277          )
  278  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 mock runtime: simulated R1 data for the dashboard's mock mode. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | In mock mode (``DASHBOARD_MOCK_MODE`` and ``DASHBOARD_UNITREE_R1_MOCK``) the | Statement / continuation | Contributes In mock mode (``DASHBOARD_MOCK_MODE`` and ``DASHBOARD_UNITREE_R1_MOCK``) the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | backend hosts this simulation next to the Booster mock feed, so selecting the | Statement / continuation | Contributes backend hosts this simulation next to the Booster mock feed, so selecting the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | R1 shows R1-shaped data. Nothing here is connected to a robot: | Statement / continuation | Contributes R1 shows R1-shaped data. Nothing here is connected to a robot: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | * ``SimulatedR1Robot`` answers the read-only part of ``R1Robot``'s interface | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | (``start_state_reader``, ``get_stream_health``, ``get_joint_states``, | Statement / continuation | Contributes (``start_state_reader``, ``get_stream_health``, ``get_joint_states``, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ``get_imu_state``, ``get_diagnostics``, ``get_command_status``, | Statement / continuation | Contributes ``get_imu_state``, ``get_diagnostics``, ``get_command_status``, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ``get_system_status``) in the real reader's formats, so the existing R1 | Statement / continuation | Contributes ``get_system_status``) in the real reader's formats, so the existing R1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | mapping code (sensors, safety, motions facts) runs unchanged on it. Joint | Statement / continuation | Contributes mapping code (sensors, safety, motions facts) runs unchanged on it. Joint to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | names come from the R1 project's ``config/r1_joint_mapping.json`` (read-only). | Statement / continuation | Contributes names come from the R1 project's ``config/r1_joint_mapping.json`` (read-only). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | It imports no Unitree module or SDK, initializes no DDS and writes nothing. | Statement / continuation | Contributes It imports no Unitree module or SDK, initializes no DDS and writes nothing. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | * ``UnitreeMockTelemetry`` turns it into the common ``DashboardSnapshot`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | (``source = MOCK``). The R1 has no bridge and no dashboard teleop path: | Statement / continuation | Contributes (``source = MOCK``). The R1 has no bridge and no dashboard teleop path: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | those blocks say so (no stream, teleop UNAVAILABLE, zero velocity limits). | Statement / continuation | Contributes those blocks say so (no stream, teleop UNAVAILABLE, zero velocity limits). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | * Its runtime evidence (one "Mock feed" hop) is ``lifecycle.unitree_mock_evidence``. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | Every snapshot, sensor group and evidence item is labelled MOCK; physical | Statement / continuation | Contributes Every snapshot, sensor group and evidence item is labelled MOCK; physical to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | execution stays disabled (the command session is never enabled or armed). | Statement / continuation | Contributes execution stays disabled (the command session is never enabled or armed). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | from app import __version__ | Python import | from app import __version__ | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 | from app.models.ai import AiState | Python import | from app.models.ai import AiState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | from app.models.robots import CAPABILITY_KEYS | Python import | from app.models.robots import CAPABILITY_KEYS | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.models.status import ( | Python import | from app.models.status import Alert, ApplicationState, BackendInfo, BridgeStatus, CapabilityState, CapabilityStatus, Connections, DashboardSnapshot, DataSource, ExecutionStat… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | Alert, | Statement / continuation | Contributes Alert, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ApplicationState, | Statement / continuation | Contributes ApplicationState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | BackendInfo, | Statement / continuation | Contributes BackendInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | BridgeStatus, | Statement / continuation | Contributes BridgeStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | CapabilityState, | Statement / continuation | Contributes CapabilityState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | CapabilityStatus, | Statement / continuation | Contributes CapabilityStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | Connections, | Statement / continuation | Contributes Connections, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | DashboardSnapshot, | Statement / continuation | Contributes DashboardSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | DataSource, | Statement / continuation | Contributes DataSource, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | ExecutionState, | Statement / continuation | Contributes ExecutionState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | Freshness, | Statement / continuation | Contributes Freshness, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | ImuSummary, | Statement / continuation | Contributes ImuSummary, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | JointState, | Statement / continuation | Contributes JointState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | Link, | Statement / continuation | Contributes Link, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | LinkState, | Statement / continuation | Contributes LinkState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | LocomotionLimitsModel, | Statement / continuation | Contributes LocomotionLimitsModel, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | MotorSummary, | Statement / continuation | Contributes MotorSummary, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | RobotLiveState, | Statement / continuation | Contributes RobotLiveState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | RobotStatus, | Statement / continuation | Contributes RobotStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | RobotTopicStatus, | Statement / continuation | Contributes RobotTopicStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | Severity, | Statement / continuation | Contributes Severity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | SubsystemState, | Statement / continuation | Contributes SubsystemState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | SystemHealth, | Statement / continuation | Contributes SystemHealth, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | TeleopState, | Statement / continuation | Contributes TeleopState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | TeleopStatus, | Statement / continuation | Contributes TeleopStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | from app.robots.unitree_r1.lifecycle import stream_freshness | Python import | from app.robots.unitree_r1.lifecycle import stream_freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | UNITREE_R1_ID = "unitree_r1" | Assignment / annotation | Updates UNITREE_R1_ID from 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_R1_ID |
| 64 | JOINT_MAPPING = Path("config") / "r1_joint_mapping.json" | Assignment / annotation | Updates JOINT_MAPPING from Path('config') / 'r1_joint_mapping.json'. | Evaluated in module / file scope; state changes may affect later calls. | JOINT_MAPPING |
| 65 | JOINT_LAYOUT = "R1 (config/r1_joint_mapping.json)" | Assignment / annotation | Updates JOINT_LAYOUT from 'R1 (config/r1_joint_mapping.json)'. | Evaluated in module / file scope; state changes may affect later calls. | JOINT_LAYOUT |
| 66 | MAX_MAPPING_BYTES = 64 * 1024 | Assignment / annotation | Updates MAX_MAPPING_BYTES from 64 * 1024. | Evaluated in module / file scope; state changes may affect later calls. | MAX_MAPPING_BYTES |
| 67 | # Rates of the simulated streams (display only). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | LOWSTATE_HZ = 500.0 | Assignment / annotation | Updates LOWSTATE_HZ from 500.0. | Evaluated in module / file scope; state changes may affect later calls. | LOWSTATE_HZ |
| 69 | IMU_HZ = 200.0 | Assignment / annotation | Updates IMU_HZ from 200.0. | Evaluated in module / file scope; state changes may affect later calls. | IMU_HZ |
| 70 | STREAM_TIMEOUT_S = 1.0 | Assignment / annotation | Updates STREAM_TIMEOUT_S from 1.0. | Evaluated in module / file scope; state changes may affect later calls. | STREAM_TIMEOUT_S |
| 71 | SIMULATED = "simulated by the dashboard's mock mode; no DDS, no robot" | Assignment / annotation | Updates SIMULATED from "simulated by the dashboard's mock mode; no DDS, no robot". | Evaluated in module / file scope; state changes may affect later calls. | SIMULATED |
| 72 | # "No such stream for this robot" (the R1 has no bridge / dashboard teleop status). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | NO_STREAM = Freshness(received=False, stale=True, stale_after_ms=0) | Assignment / annotation | Updates NO_STREAM from Freshness(received=False, stale=True, stale_after_ms=0). | Evaluated in module / file scope; state changes may affect later calls. | NO_STREAM |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | def load_joint_mapping(workspace: Path) -&gt; list[dict[str, Any]]: | Function definition | Binds load_joint_mapping with arguments workspace: Path . | Defines the callable during module or class initialization; body runs on invocation. | load_joint_mapping |
| 77 | """The R1 joint layout from the R1 project (read-only), or 26 generic joints without it.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 78 | path = workspace / JOINT_MAPPING | Assignment / annotation | Updates path from workspace / JOINT_MAPPING. | Evaluated in load_joint_mapping; state changes may affect later calls. | path |
| 79 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in load_joint_mapping; effects depend on adjacent lines. | Enclosing construct |
| 80 | if path.is_file() and path.stat().st_size &lt;= MAX_MAPPING_BYTES: | Conditional | Checks path.is_file() and path.stat().st_size &lt;= MAX_MAPPING_BYTES. | Only the matching branch executes in load_joint_mapping. | Branch body |
| 81 | items = json.loads(path.read_text(encoding="utf-8")) | API call | Invokes path.read_text with the resolved arguments. | encoding='utf-8'. Runs in load_joint_mapping. | path.read_text |
| 82 | mapping = [ | Assignment / annotation | Updates mapping from [{'logical_index': int(i['logical_index']), 'idl_index': int(i['idl_index']), 'name': str(i['name'])} for i in items if isinstance(i, dict) and {'logical_index…. | Evaluated in load_joint_mapping; state changes may affect later calls. | mapping |
| 83 | {"logical_index": int(i["logical_index"]), "idl_index": int(i["idl_index"]), "name": str(i["name"])} | Function or method call | Applies int to i['logical_index']. | Runs when load_joint_mapping reaches the expression. | int |
| 84 | for i in items | Statement / continuation | Contributes for i in items to the surrounding expression, declaration or configuration. | Interpreted in load_joint_mapping; effects depend on adjacent lines. | Enclosing construct |
| 85 | if isinstance(i, dict) and {"logical_index", "idl_index", "name"} &lt;= set(i) | Function or method call | Applies isinstance to i, dict. | Runs when load_joint_mapping reaches the expression. | isinstance |
| 86 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | if mapping: | Conditional | Checks mapping. | Only the matching branch executes in load_joint_mapping. | Branch body |
| 88 | return mapping | Return | Exits with mapping. | Control and any result return to the caller. | Caller |
| 89 | except (OSError, ValueError, TypeError): | Statement / continuation | Contributes except (OSError, ValueError, TypeError): to the surrounding expression, declaration or configuration. | Interpreted in load_joint_mapping; effects depend on adjacent lines. | Enclosing construct |
| 90 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | return [{"logical_index": i, "idl_index": i, "name": f"joint_{i:02d}"} for i in range(26)] | Return | Exits with [{'logical_index': i, 'idl_index': i, 'name': f'joint_{i:02d}'} for i in range(26)]. | Control and any result return to the caller. | Caller |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | class SimulatedR1Robot: | Class definition | Binds SimulatedR1Robot with bases object. | Class body is evaluated when the definition is reached. | SimulatedR1Robot |
| 95 | """The read-only surface of ``R1Robot`` with simulated values (mock mode only).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | network_interface = "simulation" | Assignment / annotation | Updates network_interface from 'simulation'. | Evaluated in SimulatedR1Robot; state changes may affect later calls. | network_interface |
| 98 | initialize_dds = False | Assignment / annotation | Updates initialize_dds from False. | Evaluated in SimulatedR1Robot; state changes may affect later calls. | initialize_dds |
| 99 | simulated = True | Assignment / annotation | Updates simulated from True. | Evaluated in SimulatedR1Robot; state changes may affect later calls. | simulated |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | def __init__(self, joints: list[dict[str, Any]], clock: Callable[[], float] = time.monotonic) -&gt; None: | Function definition | Binds __init__ with arguments self, joints: list[dict[str, Any]], clock: Callable[[], float]=time.monotonic . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 102 | self._joints = joints | Assignment / annotation | Updates self._joints from joints. | Evaluated in SimulatedR1Robot.__init__; state changes may affect later calls. | self._joints |
| 103 | self._clock = clock | Assignment / annotation | Updates self._clock from clock. | Evaluated in SimulatedR1Robot.__init__; state changes may affect later calls. | self._clock |
| 104 | self._started_at: Optional[float] = None | Assignment / annotation | Updates self._started_at from None. | Evaluated in SimulatedR1Robot.__init__; state changes may affect later calls. | self._started_at |
| 105 | self.state_started = False | Assignment / annotation | Updates self.state_started from False. | Evaluated in SimulatedR1Robot.__init__; state changes may affect later calls. | self.state_started |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | def start_state_reader(self) -&gt; None: | Function definition | Binds start_state_reader with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | start_state_reader |
| 108 | if not self.state_started: | Conditional | Checks not self.state_started. | Only the matching branch executes in SimulatedR1Robot.start_state_reader. | Branch body |
| 109 | self._started_at = self._clock() | Assignment / annotation | Updates self._started_at from self._clock(). | Evaluated in SimulatedR1Robot.start_state_reader; state changes may affect later calls. | self._started_at |
| 110 | self.state_started = True | Assignment / annotation | Updates self.state_started from True. | Evaluated in SimulatedR1Robot.start_state_reader; state changes may affect later calls. | self.state_started |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def _t(self) -&gt; float: | Function definition | Binds _t with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _t |
| 113 | return 0.0 if self._started_at is None else self._clock() - self._started_at | Return | Exits with 0.0 if self._started_at is None else self._clock() - self._started_at. | Control and any result return to the caller. | Caller |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | def _stream(self, topic: str, rate_hz: float) -&gt; dict[str, Any]: | Function definition | Binds _stream with arguments self, topic: str, rate_hz: float . | Defines the callable during module or class initialization; body runs on invocation. | _stream |
| 116 | if not self.state_started: | Conditional | Checks not self.state_started. | Only the matching branch executes in SimulatedR1Robot._stream. | Branch body |
| 117 | return {"topic": topic, "count": 0, "status": "WAITING", "age_sec": None, "timeout_sec": STREAM_TIMEOUT_S, | Return | Exits with {'topic': topic, 'count': 0, 'status': 'WAITING', 'age_sec': None, 'timeout_sec': STREAM_TIMEOUT_S, 'average_hz': 0.0, 'rolling_hz': 0.0}. | Control and any result return to the caller. | Caller |
| 118 | "average_hz": 0.0, "rolling_hz": 0.0} | Statement / continuation | Contributes "average_hz": 0.0, "rolling_hz": 0.0} to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot._stream; effects depend on adjacent lines. | Enclosing construct |
| 119 | return {"topic": topic, "count": max(1, int(self._t() * rate_hz)), "status": "OK", "age_sec": 1.0 / rate_hz, | Return | Exits with {'topic': topic, 'count': max(1, int(self._t() * rate_hz)), 'status': 'OK', 'age_sec': 1.0 / rate_hz, 'timeout_sec': STREAM_TIMEOUT_S, 'average_…. | Control and any result return to the caller. | Caller |
| 120 | "timeout_sec": STREAM_TIMEOUT_S, "average_hz": rate_hz, "rolling_hz": rate_hz} | Statement / continuation | Contributes "timeout_sec": STREAM_TIMEOUT_S, "average_hz": rate_hz, "rolling_hz": rate_hz} to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot._stream; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | def get_stream_health(self) -&gt; dict[str, Any]: | Function definition | Binds get_stream_health with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_stream_health |
| 123 | return {"lowstate": self._stream("rt/lowstate", LOWSTATE_HZ), "secondary_imu": self._stream("rt/secondary_imu", IMU_HZ)} | Return | Exits with {'lowstate': self._stream('rt/lowstate', LOWSTATE_HZ), 'secondary_imu': self._stream('rt/secondary_imu', IMU_HZ)}. | Control and any result return to the caller. | Caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | def get_joint_states(self) -&gt; list[dict[str, Any]]: | Function definition | Binds get_joint_states with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_joint_states |
| 126 | if not self.state_started: | Conditional | Checks not self.state_started. | Only the matching branch executes in SimulatedR1Robot.get_joint_states. | Branch body |
| 127 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 128 | t = self._t() | Assignment / annotation | Updates t from self._t(). | Evaluated in SimulatedR1Robot.get_joint_states; state changes may affect later calls. | t |
| 129 | joints = [] | Assignment / annotation | Updates joints from []. | Evaluated in SimulatedR1Robot.get_joint_states; state changes may affect later calls. | joints |
| 130 | for item in self._joints: | Iteration | Binds item for members of self._joints. | Repeats the enclosed operations in SimulatedR1Robot.get_joint_states. | Loop body |
| 131 | i = item["logical_index"] | Assignment / annotation | Updates i from item['logical_index']. | Evaluated in SimulatedR1Robot.get_joint_states; state changes may affect later calls. | i |
| 132 | phase = 0.6 * t + 0.45 * i | Assignment / annotation | Updates phase from 0.6 * t + 0.45 * i. | Evaluated in SimulatedR1Robot.get_joint_states; state changes may affect later calls. | phase |
| 133 | joints.append({ | Function or method call | Applies joints.append to {**item, 'available': True, 'mode': 1, 'q': round(0.12 * math.sin(phase), 4), 'dq': round(0.072 * math.cos(phase), 4), 'tau_est': round(0.9 * ma…. | Runs when SimulatedR1Robot.get_joint_states reaches the expression. | joints.append |
| 134 | **item, | Statement / continuation | Contributes **item, to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_joint_states; effects depend on adjacent lines. | Enclosing construct |
| 135 | "available": True, | Statement / continuation | Contributes "available": True, to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_joint_states; effects depend on adjacent lines. | Enclosing construct |
| 136 | "mode": 1, | Statement / continuation | Contributes "mode": 1, to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_joint_states; effects depend on adjacent lines. | Enclosing construct |
| 137 | "q": round(0.12 * math.sin(phase), 4), | Function or method call | Applies round to 0.12 * math.sin(phase), 4. | Runs when SimulatedR1Robot.get_joint_states reaches the expression. | round |
| 138 | "dq": round(0.072 * math.cos(phase), 4), | Function or method call | Applies round to 0.072 * math.cos(phase), 4. | Runs when SimulatedR1Robot.get_joint_states reaches the expression. | round |
| 139 | "tau_est": round(0.9 * math.sin(phase + 0.7), 3), | Function or method call | Applies round to 0.9 * math.sin(phase + 0.7), 3. | Runs when SimulatedR1Robot.get_joint_states reaches the expression. | round |
| 140 | "temperature": [34 + i % 6 + round(math.sin(0.02 * t + i), 1), 33 + i % 5], | Function or method call | Applies round to math.sin(0.02 * t + i), 1. | Runs when SimulatedR1Robot.get_joint_states reaches the expression. | round |
| 141 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_joint_states; effects depend on adjacent lines. | Enclosing construct |
| 142 | return joints | Return | Exits with joints. | Control and any result return to the caller. | Caller |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def get_imu_state(self) -&gt; dict[str, Any]: | Function definition | Binds get_imu_state with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_imu_state |
| 145 | if not self.state_started: | Conditional | Checks not self.state_started. | Only the matching branch executes in SimulatedR1Robot.get_imu_state. | Branch body |
| 146 | return {"available": False, "quaternion": [], "gyroscope": [], "accelerometer": [], "rpy": []} | Return | Exits with {'available': False, 'quaternion': [], 'gyroscope': [], 'accelerometer': [], 'rpy': []}. | Control and any result return to the caller. | Caller |
| 147 | t = self._t() | Assignment / annotation | Updates t from self._t(). | Evaluated in SimulatedR1Robot.get_imu_state; state changes may affect later calls. | t |
| 148 | roll, pitch, yaw = 0.02 * math.sin(0.8 * t), 0.015 * math.cos(0.5 * t), 0.2 * math.sin(0.05 * t) | Assignment / annotation | Updates (roll, pitch, yaw) from (0.02 * math.sin(0.8 * t), 0.015 * math.cos(0.5 * t), 0.2 * math.sin(0.05 * t)). | Evaluated in SimulatedR1Robot.get_imu_state; state changes may affect later calls. | (roll, pitch, yaw) |
| 149 | cr, sr, cp, sp, cy, sy = (math.cos(roll / 2), math.sin(roll / 2), math.cos(pitch / 2), math.sin(pitch / 2), | Assignment / annotation | Updates (cr, sr, cp, sp, cy, sy) from (math.cos(roll / 2), math.sin(roll / 2), math.cos(pitch / 2), math.sin(pitch / 2), math.cos(yaw / 2), math.sin(yaw / 2)). | Evaluated in SimulatedR1Robot.get_imu_state; state changes may affect later calls. | (cr, sr, cp, sp, cy, sy) |
| 150 | math.cos(yaw / 2), math.sin(yaw / 2)) | Function or method call | Applies math.cos to yaw / 2. | Runs when SimulatedR1Robot.get_imu_state reaches the expression. | math.cos |
| 151 | return { | Return | Exits with {'available': True, 'quaternion': [round(v, 5) for v in (cr * cp * cy + sr * sp * sy, sr * cp * cy - cr * sp * sy, cr * sp * cy + sr * cp * sy, …. | Control and any result return to the caller. | Caller |
| 152 | "available": True, | Statement / continuation | Contributes "available": True, to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_imu_state; effects depend on adjacent lines. | Enclosing construct |
| 153 | "quaternion": [round(v, 5) for v in (cr * cp * cy + sr * sp * sy, sr * cp * cy - cr * sp * sy, | Function or method call | Applies round to v, 5. | Runs when SimulatedR1Robot.get_imu_state reaches the expression. | round |
| 154 | cr * sp * cy + sr * cp * sy, cr * cp * sy - sr * sp * cy)], | Statement / continuation | Contributes cr * sp * cy + sr * cp * sy, cr * cp * sy - sr * sp * cy)], to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_imu_state; effects depend on adjacent lines. | Enclosing construct |
| 155 | "gyroscope": [round(0.016 * math.cos(0.8 * t), 4), round(-0.0075 * math.sin(0.5 * t), 4), round(0.01 * math.cos(0.05 * t), 4)], | Function or method call | Applies round to 0.016 * math.cos(0.8 * t), 4. | Runs when SimulatedR1Robot.get_imu_state reaches the expression. | round |
| 156 | "accelerometer": [round(0.05 * math.sin(0.3 * t), 3), round(0.04 * math.cos(0.4 * t), 3), 9.81], | Function or method call | Applies round to 0.05 * math.sin(0.3 * t), 3. | Runs when SimulatedR1Robot.get_imu_state reaches the expression. | round |
| 157 | "rpy": [round(roll, 5), round(pitch, 5), round(yaw, 5)], | Function or method call | Applies round to roll, 5. | Runs when SimulatedR1Robot.get_imu_state reaches the expression. | round |
| 158 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | def get_diagnostics(self) -&gt; dict[str, Any]: | Function definition | Binds get_diagnostics with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_diagnostics |
| 161 | joints = self.get_joint_states() | Assignment / annotation | Updates joints from self.get_joint_states(). | Evaluated in SimulatedR1Robot.get_diagnostics; state changes may affect later calls. | joints |
| 162 | available = sum(1 for j in joints if j["available"]) | Assignment / annotation | Updates available from sum((1 for j in joints if j['available'])). | Evaluated in SimulatedR1Robot.get_diagnostics; state changes may affect later calls. | available |
| 163 | return { | Return | Exits with {'overall_status': 'OK' if self.state_started else 'WAITING', 'streams': self.get_stream_health(), 'joint_state': {'expected_joint_count': len(s…. | Control and any result return to the caller. | Caller |
| 164 | "overall_status": "OK" if self.state_started else "WAITING", | Statement / continuation | Contributes "overall_status": "OK" if self.state_started else "WAITING", to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_diagnostics; effects depend on adjacent lines. | Enclosing construct |
| 165 | "streams": self.get_stream_health(), | Function or method call | Applies self.get_stream_health to the configured arguments. | Runs when SimulatedR1Robot.get_diagnostics reaches the expression. | self.get_stream_health |
| 166 | "joint_state": {"expected_joint_count": len(self._joints), "available_joint_count": available, | Function or method call | Applies len to self._joints. | Runs when SimulatedR1Robot.get_diagnostics reaches the expression. | len |
| 167 | "all_available": available == len(self._joints), "decoder_ok": True, "decoder_error": None}, | Function or method call | Applies len to self._joints. | Runs when SimulatedR1Robot.get_diagnostics reaches the expression. | len |
| 168 | "imu_state": {"available": self.state_started}, | Statement / continuation | Contributes "imu_state": {"available": self.state_started}, to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_diagnostics; effects depend on adjacent lines. | Enclosing construct |
| 169 | "safety": {"read_only": True, "publisher": False, "lowcmd_used": False, "robot_command_sent": False}, | Statement / continuation | Contributes "safety": {"read_only": True, "publisher": False, "lowcmd_used": False, "robot_command_sent": False}, to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_diagnostics; effects depend on adjacent lines. | Enclosing construct |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | def get_command_status(self) -&gt; dict[str, Any]: | Function definition | Binds get_command_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_command_status |
| 173 | # The simulated session is never enabled, initialized or armed: physical execution stays disabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | return {"enable_commands": False, "initialized": False, "armed": False, "accepted_posture": "UNKNOWN", | Return | Exits with {'enable_commands': False, 'initialized': False, 'armed': False, 'accepted_posture': 'UNKNOWN', 'last_command': None, 'last_result': None, 'last…. | Control and any result return to the caller. | Caller |
| 175 | "last_command": None, "last_result": None, "last_error": None, "audit_enabled": False, "audit_log_path": None} | Statement / continuation | Contributes "last_command": None, "last_result": None, "last_error": None, "audit_enabled": False, "audit_log_path": None} to the surrounding expression, declaration or configuration. | Interpreted in SimulatedR1Robot.get_command_status; effects depend on adjacent lines. | Enclosing construct |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def get_system_status(self) -&gt; dict[str, Any]: | Function definition | Binds get_system_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_system_status |
| 178 | return {"network_interface": self.network_interface, "state_reader_started": self.state_started, | Return | Exits with {'network_interface': self.network_interface, 'state_reader_started': self.state_started, 'command': self.get_command_status(), 'simulated': Tru…. | Control and any result return to the caller. | Caller |
| 179 | "command": self.get_command_status(), "simulated": True} | Function or method call | Applies self.get_command_status to the configured arguments. | Runs when SimulatedR1Robot.get_system_status reaches the expression. | self.get_command_status |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | class UnitreeMockReception: | Class definition | Binds UnitreeMockReception with bases object. | Class body is evaluated when the definition is reached. | UnitreeMockReception |
| 183 | """RuntimeHandle of the mock runtime: starts the simulated reader; stopping holds nothing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | def __init__(self, runtime: SimulatedR1Robot) -&gt; None: | Function definition | Binds __init__ with arguments self, runtime: SimulatedR1Robot . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 186 | self._runtime = runtime | Assignment / annotation | Updates self._runtime from runtime. | Evaluated in UnitreeMockReception.__init__; state changes may affect later calls. | self._runtime |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | async def start(self) -&gt; None: | Asynchronous function | Binds start with arguments self . | Body runs when called; await points may yield to the event loop. | start |
| 189 | self._runtime.start_state_reader() | Function or method call | Applies self._runtime.start_state_reader to the configured arguments. | Runs when UnitreeMockReception.start reaches the expression. | self._runtime.start_state_reader |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | async def stop(self) -&gt; None: | Asynchronous function | Binds stop with arguments self . | Body runs when called; await points may yield to the event loop. | stop |
| 192 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | _CAPABILITY_STATE = { | Assignment / annotation | Updates _CAPABILITY_STATE from {'supported': (CapabilityState.AVAILABLE, 'Simulated (mock mode)'), 'test_later': (CapabilityState.TEST_LATER, 'Implemented; hardware test later'), 'integratio…. | Evaluated in module / file scope; state changes may affect later calls. | _CAPABILITY_STATE |
| 196 | "supported": (CapabilityState.AVAILABLE, "Simulated (mock mode)"), | Statement / continuation | Contributes "supported": (CapabilityState.AVAILABLE, "Simulated (mock mode)"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | "test_later": (CapabilityState.TEST_LATER, "Implemented; hardware test later"), | Statement / continuation | Contributes "test_later": (CapabilityState.TEST_LATER, "Implemented; hardware test later"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | "integration_pending": (CapabilityState.UNAVAILABLE, "Integration pending"), | Statement / continuation | Contributes "integration_pending": (CapabilityState.UNAVAILABLE, "Integration pending"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | "unsupported": (CapabilityState.UNAVAILABLE, "Not supported"), | Statement / continuation | Contributes "unsupported": (CapabilityState.UNAVAILABLE, "Not supported"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | class UnitreeMockTelemetry: | Class definition | Binds UnitreeMockTelemetry with bases object. | Class body is evaluated when the definition is reached. | UnitreeMockTelemetry |
| 204 | """TelemetryPath for the mock R1: the common snapshot from ``SimulatedR1Robot``.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | robot_id = UNITREE_R1_ID | Assignment / annotation | Updates robot_id from UNITREE_R1_ID. | Evaluated in UnitreeMockTelemetry; state changes may affect later calls. | robot_id |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | def __init__(self, runtime: SimulatedR1Robot, support: Callable[[str], str], started: Optional[float] = None) -&gt; None: | Function definition | Binds __init__ with arguments self, runtime: SimulatedR1Robot, support: Callable[[str], str], started: Optional[float]=None . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 209 | self._runtime = runtime | Assignment / annotation | Updates self._runtime from runtime. | Evaluated in UnitreeMockTelemetry.__init__; state changes may affect later calls. | self._runtime |
| 210 | self._support = support | Assignment / annotation | Updates self._support from support. | Evaluated in UnitreeMockTelemetry.__init__; state changes may affect later calls. | self._support |
| 211 | self._started = time.monotonic() if started is None else started | Assignment / annotation | Updates self._started from time.monotonic() if started is None else started. | Evaluated in UnitreeMockTelemetry.__init__; state changes may affect later calls. | self._started |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry; effects depend on adjacent lines. | Enclosing construct |
| 214 | def source(self) -&gt; DataSource: | Function definition | Binds source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | source |
| 215 | return DataSource.MOCK | Return | Exits with DataSource.MOCK. | Control and any result return to the caller. | Caller |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | def ai_state(self, limit: int = 100) -&gt; AiState: | Function definition | Binds ai_state with arguments self, limit: int=100 . | Defines the callable during module or class initialization; body runs on invocation. | ai_state |
| 218 | return AiState(robot_id=UNITREE_R1_ID, source=DataSource.MOCK, subtitle_topic="", messages=0, entries=[], | Return | Exits with AiState(robot_id=UNITREE_R1_ID, source=DataSource.MOCK, subtitle_topic='', messages=0, entries=[], control_available=False, control_detail='The …. | Control and any result return to the caller. | Caller |
| 219 | control_available=False, control_detail="The R1 runtime has no AI conversation interface") | Statement / continuation | Contributes control_available=False, control_detail="The R1 runtime has no AI conversation interface") to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.ai_state; effects depend on adjacent lines. | Enclosing construct |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | def snapshot(self) -&gt; DashboardSnapshot: | Function definition | Binds snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 222 | uptime = time.monotonic() - self._started | Assignment / annotation | Updates uptime from time.monotonic() - self._started. | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | uptime |
| 223 | streams = self._runtime.get_stream_health() | Assignment / annotation | Updates streams from self._runtime.get_stream_health(). | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | streams |
| 224 | low, imu_fresh = stream_freshness(streams["lowstate"]), stream_freshness(streams["secondary_imu"]) | Assignment / annotation | Updates (low, imu_fresh) from (stream_freshness(streams['lowstate']), stream_freshness(streams['secondary_imu'])). | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | (low, imu_fresh) |
| 225 | raw = [j for j in self._runtime.get_joint_states() if j.get("available")] | Assignment / annotation | Updates raw from [j for j in self._runtime.get_joint_states() if j.get('available')]. | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | raw |
| 226 | joints = [JointState(index=j["logical_index"], name=j["name"], q=j["q"], dq=j["dq"], tau=j["tau_est"], | Assignment / annotation | Updates joints from [JointState(index=j['logical_index'], name=j['name'], q=j['q'], dq=j['dq'], tau=j['tau_est'], temp_c=max(j['temperature'])) for j in raw]. | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | joints |
| 227 | temp_c=max(j["temperature"])) for j in raw] | Function or method call | Applies max to j['temperature']. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | max |
| 228 | motors = None | Assignment / annotation | Updates motors from None. | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | motors |
| 229 | if joints: | Conditional | Checks joints. | Only the matching branch executes in UnitreeMockTelemetry.snapshot. | Branch body |
| 230 | hottest = max(joints, key=lambda j: j.temp_c or 0.0) | Assignment / annotation | Updates hottest from max(joints, key=lambda j: j.temp_c or 0.0). | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | hottest |
| 231 | motors = MotorSummary(count=len(joints), max_temp_c=hottest.temp_c, | Assignment / annotation | Updates motors from MotorSummary(count=len(joints), max_temp_c=hottest.temp_c, mean_temp_c=round(sum((j.temp_c or 0.0 for j in joints)) / len(joints), 2), hottest_index=hottest.in…. | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | motors |
| 232 | mean_temp_c=round(sum(j.temp_c or 0.0 for j in joints) / len(joints), 2), | Function or method call | Applies round to sum((j.temp_c or 0.0 for j in joints)) / len(joints), 2. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | round |
| 233 | hottest_index=hottest.index) | Statement / continuation | Contributes hottest_index=hottest.index) to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 234 | imu = self._runtime.get_imu_state() | Assignment / annotation | Updates imu from self._runtime.get_imu_state(). | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | imu |
| 235 | imu_summary = None | Assignment / annotation | Updates imu_summary from None. | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | imu_summary |
| 236 | if imu["available"]: | Conditional | Checks imu['available']. | Only the matching branch executes in UnitreeMockTelemetry.snapshot. | Branch body |
| 237 | roll, pitch, yaw = imu["rpy"] | Assignment / annotation | Updates (roll, pitch, yaw) from imu['rpy']. | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | (roll, pitch, yaw) |
| 238 | imu_summary = ImuSummary(roll=roll, pitch=pitch, yaw=yaw, gyro=imu["gyroscope"], acc=imu["accelerometer"]) | Assignment / annotation | Updates imu_summary from ImuSummary(roll=roll, pitch=pitch, yaw=yaw, gyro=imu['gyroscope'], acc=imu['accelerometer']). | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | imu_summary |
| 239 | mock_link = Link(state=LinkState.MOCK, detail=f"R1 data {SIMULATED}") | Assignment / annotation | Updates mock_link from Link(state=LinkState.MOCK, detail=f'R1 data {SIMULATED}'). | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | mock_link |
| 240 | capabilities = [] | Assignment / annotation | Updates capabilities from []. | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | capabilities |
| 241 | for key in CAPABILITY_KEYS: | Iteration | Binds key for members of CAPABILITY_KEYS. | Repeats the enclosed operations in UnitreeMockTelemetry.snapshot. | Loop body |
| 242 | state, detail = _CAPABILITY_STATE.get(self._support(key), (CapabilityState.UNAVAILABLE, "")) | Assignment / annotation | Updates (state, detail) from _CAPABILITY_STATE.get(self._support(key), (CapabilityState.UNAVAILABLE, '')). | Evaluated in UnitreeMockTelemetry.snapshot; state changes may affect later calls. | (state, detail) |
| 243 | capabilities.append(CapabilityStatus(key=key, label=key.capitalize(), state=state, detail=detail)) | Function or method call | Applies capabilities.append to CapabilityStatus(key=key, label=key.capitalize(), state=state, detail=detail). | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | capabilities.append |
| 244 | return DashboardSnapshot( | Return | Exits with DashboardSnapshot(robot_id=UNITREE_R1_ID, source=DataSource.MOCK, server_time=time.time() * 1000.0, backend=BackendInfo(version=__version__, upt…. | Control and any result return to the caller. | Caller |
| 245 | robot_id=UNITREE_R1_ID, | Statement / continuation | Contributes robot_id=UNITREE_R1_ID, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 246 | source=DataSource.MOCK, | Statement / continuation | Contributes source=DataSource.MOCK, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 247 | server_time=time.time() * 1000.0, | Function or method call | Applies time.time to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | time.time |
| 248 | backend=BackendInfo(version=__version__, uptime_s=uptime, mode=DataSource.MOCK), | Function or method call | Applies BackendInfo to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | BackendInfo |
| 249 | connections=Connections(backend_ros=Link(state=LinkState.MOCK, detail="Mock feed: no DDS participant"), ros_robot=mock_link), | Function or method call | Applies Connections to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | Connections |
| 250 | robot=RobotStatus(link=mock_link, sdk=SubsystemState.MOCK, sdk_detail="Unitree SDK not used (mock mode)", | Function or method call | Applies RobotStatus to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | RobotStatus |
| 251 | application_state=ApplicationState.UNKNOWN, robot_mode=None, | Statement / continuation | Contributes application_state=ApplicationState.UNKNOWN, robot_mode=None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 252 | execution=ExecutionState.DRY_RUN, uptime_s=uptime), | Statement / continuation | Contributes execution=ExecutionState.DRY_RUN, uptime_s=uptime), to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 253 | # The R1 has no dashboard bridge and no dashboard teleop path: no such streams. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 254 | bridge=BridgeStatus(freshness=NO_STREAM), | Function or method call | Applies BridgeStatus to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | BridgeStatus |
| 255 | teleop=TeleopStatus(state=TeleopState.UNAVAILABLE, reason="R1 teleop integration pending", freshness=NO_STREAM), | Function or method call | Applies TeleopStatus to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | TeleopStatus |
| 256 | robot_state=RobotLiveState( | Function or method call | Applies RobotLiveState to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | RobotLiveState |
| 257 | link=mock_link, | Statement / continuation | Contributes link=mock_link, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 258 | imu=imu_summary, | Statement / continuation | Contributes imu=imu_summary, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 259 | motors=motors, | Statement / continuation | Contributes motors=motors, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 260 | joints=joints, | Statement / continuation | Contributes joints=joints, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 261 | joint_layout=JOINT_LAYOUT, | Statement / continuation | Contributes joint_layout=JOINT_LAYOUT, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 262 | topics=[ | Statement / continuation | Contributes topics=[ to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 263 | RobotTopicStatus(key="lowstate", topic="rt/lowstate (simulated)", rate_hz=streams["lowstate"]["rolling_hz"], freshness=low), | Function or method call | Applies RobotTopicStatus to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | RobotTopicStatus |
| 264 | RobotTopicStatus(key="secondary_imu", topic="rt/secondary_imu (simulated)", | Function or method call | Applies RobotTopicStatus to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | RobotTopicStatus |
| 265 | rate_hz=streams["secondary_imu"]["rolling_hz"], freshness=imu_fresh), | Statement / continuation | Contributes rate_hz=streams["secondary_imu"]["rolling_hz"], freshness=imu_fresh), to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 266 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | capabilities=capabilities, | Statement / continuation | Contributes capabilities=capabilities, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 269 | health=[ | Statement / continuation | Contributes health=[ to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 270 | SystemHealth(key="runtime", label="R1 runtime", state=SubsystemState.MOCK, detail="Simulated R1 runtime"), | Function or method call | Applies SystemHealth to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | SystemHealth |
| 271 | SystemHealth(key="state_reader", label="R1 state reader", state=SubsystemState.MOCK, | Function or method call | Applies SystemHealth to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | SystemHealth |
| 272 | detail="rt/lowstate, rt/secondary_imu simulated"), | Statement / continuation | Contributes detail="rt/lowstate, rt/secondary_imu simulated"), to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMockTelemetry.snapshot; effects depend on adjacent lines. | Enclosing construct |
| 273 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | alerts=[Alert(severity=Severity.INFO, subsystem="dashboard", message="Mock mode: all R1 data is simulated (no DDS, no robot)")], | Function or method call | Applies Alert to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | Alert |
| 275 | # No dashboard teleop path for the R1: no velocity is accepted. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 | limits=LocomotionLimitsModel(vx_max=0.0, vy_max=0.0, vyaw_max=0.0), | Function or method call | Applies LocomotionLimitsModel to the configured arguments. | Runs when UnitreeMockTelemetry.snapshot reaches the expression. | LocomotionLimitsModel |
| 277 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

<a id="f-89571586d21aa8"></a>

#### 10.334 Booster_T2/dashboard/backend/app/robots/unitree_r1/motions.py

- Package and format — · python · dashboard Python service. 339 lines.
- Role Unitree R1 motion path (Stage 19): catalog, validation, simulated commands..
- Entry Python import / console entry point if registered.
- References [Booster_T2/assets/booster_assets/src/booster_assets/motions.py](part_035.md#f-d4ef62dd9e85c9), [Booster_T2/dashboard/backend/app/api/errors.py](part_035.md#f-73a6e8251fb8f0), [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/common.py](part_036.md#f-ce95fbc39a4e86), [Booster_T2/dashboard/backend/app/models/motions.py](part_036.md#f-9142cc8c65d83a), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/unitree_r1/simulation.py](part_041.md#f-562652c5c75717), [Booster_T2/dashboard/backend/app/services/command_guard.py](part_041.md#f-54565e7aca8f78), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/errors.py](part_041.md#f-55742bf496bd1c), [Booster_T2/dashboard/backend/app/services/log_service.py](part_041.md#f-afb0771dfa2198), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e).
- Referenced by [Booster_T2/dashboard/backend/app/api/motions.py](part_035.md#f-3f9da19ef49bd5), [Booster_T2/dashboard/backend/app/robots/booster_t2/manipulation.py](part_038.md#f-24a7eb9c303fa0), [Booster_T2/dashboard/backend/app/robots/booster_t2/motion_service.py](part_038.md#f-7eab64a7f8a71c), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/simulation.py](part_041.md#f-562652c5c75717), [Booster_T2/dashboard/backend/app/services/manipulation_service.py](part_041.md#f-239bf91edc95b3), [Booster_T2/dashboard/backend/app/services/motion_requests.py](part_042.md#f-09e0493dae1dcc), [Booster_T2/dashboard/backend/app/services/navigation_service.py](part_042.md#f-9d557791aeca0c), [Booster_T2/dashboard/backend/app/services/physical_policy.py](part_042.md#f-a83ed31c73b38e), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/app/services/task_service.py](part_043.md#f-2e6445915adb0f), [Booster_T2/dashboard/backend/tests/manipulation_fakes.py](part_044.md#f-72081d41a6b7ee), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/test_common_api.py](part_045.md#f-1fb83a98629850), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_motion_execution.py](part_047.md#f-20e5d153e74592), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_physical_policy.py](part_048.md#f-16f789b76a75ef), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions R1Action L68, _a L83, UnknownR1Motion L116, R1MotionRefused L124, _call_text L128, UnitreeMotionPath L133, __init__ L117, __str__ L120, __init__ L138, _simulation_manager L171, execution L180, prerequisites L197, catalog L219, request L238, physical_facts L291, _dispatch_physical L296, _store L312, get L330, log L334, reported_actions L338.

**Original source with line numbers**

```python
    1  """Unitree R1 motion path (Stage 19): catalog, validation, simulated commands.
    2  
    3  Every action is one EXISTING ``R1CommandManager.execute(name, **kwargs)``
    4  command of the Unitree project (verified against its source by
    5  tests/test_unitree_motion_path.py). Order of every request:
    6  
    7      command guard (Stage 05 target, Stage 10 lifecycle)       ensure_command_target
    8      catalog lookup                                             404 NOT_FOUND
    9      physical                                                   409 COMMAND_DISABLED (disabled by policy)
   10      protected (simulate)                                       409 COMMAND_DISABLED (protection, Stage 43)
   11      dry_run                                                    VALIDATED, nothing dispatched
   12      simulate                                                   the REAL R1CommandManager with a simulated
   13                                                                 RPC (simulation.py): gate, posture and task
   14                                                                 policies are the Unitree project's own
   15  
   16  The R1 controller acknowledges a command and reports no completion, so an
   17  executed command ends ACKNOWLEDGED (or REJECTED / FAILED / UNCONFIRMED);
   18  there is no running state and no cancel. Catalog, status and prerequisite
   19  reads never build ``R1Robot`` and import nothing from the Unitree project.
   20  Locomotion (move, set_velocity, stop_motion) belongs to teleop and is not a
   21  motion here.
   22  """
   23  
   24  from __future__ import annotations
   25  
   26  import threading
   27  import time
   28  from collections import OrderedDict
   29  from dataclasses import dataclass, field
   30  from types import MappingProxyType
   31  from typing import Any, Callable, Mapping, Optional
   32  
   33  from app.models.common import ErrorCode, ExecutionMode
   34  from app.models.motions import (
   35      MotionActionModel,
   36      MotionCatalogResponse,
   37      MotionCategory,
   38      MotionCheck,
   39      MotionEvent,
   40      MotionExecution,
   41      MotionMode,
   42      MotionPrerequisite,
   43      MotionRequestRecord,
   44      MotionState,
   45      ReportedActions,
   46  )
   47  from app.models.status import CapabilityState, DataSource, Severity
   48  from app.services.log_service import LogService
   49  from app.services.physical_policy import PhysicalFacts, deny_all
   50  from app.services.command_guard import ActiveRobotSource, ensure_command_target
   51  from app.services.command_policy import command_kind
   52  from app.services.errors import ApiProblem
   53  from app.robots.unitree_r1.simulation import (
   54      SimulatedR1Rpc,
   55      UnitreeSimulationConfig,
   56      build_simulated_manager,
   57      command_outcome,
   58  )
   59  
   60  UNITREE_R1_ID = "unitree_r1"
   61  PROTECTED_DETAIL = "Protected: may drop the robot. Dry run only until operator protection exists."
   62  PHYSICAL_DETAIL = "Physical execution is disabled by policy: no request reaches the robot."
   63  TEST_LATER = "Implemented in the R1 runtime; hardware test later"
   64  _MS = 1000.0
   65  
   66  
   67  @dataclass(frozen=True)
   68  class R1Action:
   69      id: str
   70      label: str
   71      category: str
   72      group: str
   73      description: str
   74      # R1CommandManager.execute() name and keyword arguments.
   75      command: str
   76      kwargs: Mapping[str, Any] = field(default_factory=dict)
   77      # Vendor facts (FSM or task id and name), display only.
   78      vendor: Mapping[str, Any] = field(default_factory=dict)
   79      hazard: Optional[str] = None
   80      protected: bool = False
   81  
   82  
   83  def _a(id: str, label: str, category: str, group: str, description: str, command: str, vendor: dict[str, Any],
   84         kwargs: Optional[dict[str, Any]] = None, hazard: Optional[str] = None, protected: bool = False) -> R1Action:
   85      return R1Action(id, label, category, group, description, command, MappingProxyType(dict(kwargs or {})),
   86                      MappingProxyType(vendor), hazard, protected)
   87  
   88  
   89  CATEGORIES: tuple[tuple[str, str], ...] = (("posture", "Posture"), ("gesture", "Gestures"))
   90  
   91  CATALOG: tuple[R1Action, ...] = (
   92      _a("zero_torque", "Zero Torque", "posture", "State transitions", "Motors produce no torque.", "zero_torque",
   93         {"fsm_id": 0, "fsm_name": "ZeroTorque"}, hazard="No motor torque: the robot falls unless supported", protected=True),
   94      _a("damp", "Damp", "posture", "State transitions", "Damped joints; not a normal stop (R1 stop policy).", "damp",
   95         {"fsm_id": 1, "fsm_name": "Damp"}, hazard="Damped joints: the robot may sag or fall", protected=True),
   96      _a("stance", "Stance", "posture", "State transitions", "Stand in place.", "stance",
   97         {"fsm_id": 4, "fsm_name": "Stance"}, hazard="Whole-body motion: clear space around the robot"),
   98      _a("start", "Start", "posture", "State transitions", "Locomotion-ready state (R1Robot.start() is this command).", "start",
   99         {"fsm_id": 811, "fsm_name": "Start"}, hazard="Whole-body motion: clear space around the robot"),
  100      _a("lie_to_stand", "Lie to Stand", "posture", "Posture transitions", "Stand up from lying.", "lie_to_stand",
  101         {"fsm_id": 701, "fsm_name": "Lie2StandUp"}, hazard="Whole-body motion: clear space around the robot"),
  102      _a("stand_to_lie", "Stand to Lie", "posture", "Posture transitions", "Lie down from standing.", "stand_to_lie",
  103         {"fsm_id": 702, "fsm_name": "StandUp2Lie"}, hazard="The robot lowers itself to the ground", protected=True),
  104      _a("wave_hand_continuous", "Wave Hand (continuous)", "gesture", "Wave", "Keep waving.", "wave_hand",
  105         {"task_id": 1, "task_name": "WaveHandContinuous"}, kwargs={"continuous": True}),
  106      _a("wave_hand_stop", "Wave Hand Stop", "gesture", "Wave", "Task 0 (WaveHandStop); sent by wave_hand(continuous=False).",
  107         "wave_hand", {"task_id": 0, "task_name": "WaveHandStop"}, kwargs={"continuous": False}),
  108      _a("shake_hand_stage_2", "Shake Hand (stage 2)", "gesture", "Shake hand", "Handshake stage 2.", "shake_hand",
  109         {"task_id": 2, "task_name": "ShakeHandStage2"}, kwargs={"stage": 2}),
  110      _a("shake_hand_stage_3", "Shake Hand (stage 3)", "gesture", "Shake hand", "Handshake stage 3.", "shake_hand",
  111         {"task_id": 3, "task_name": "ShakeHandStage3"}, kwargs={"stage": 3}),
  112  )
  113  BY_ID: Mapping[str, R1Action] = MappingProxyType({a.id: a for a in CATALOG})
  114  
  115  
  116  class UnknownR1Motion(ApiProblem, KeyError):
  117      def __init__(self, action_id: str) -> None:
  118          super().__init__(ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=UNITREE_R1_ID, details={"action_id": action_id})
  119  
  120      def __str__(self) -> str:
  121          return self.message
  122  
  123  
  124  class R1MotionRefused(ApiProblem, RuntimeError):
  125      pass
  126  
  127  
  128  def _call_text(action: R1Action) -> str:
  129      args = ", ".join(f"{k}={v!r}" for k, v in action.kwargs.items())
  130      return f"R1CommandManager.execute({action.command!r}{', ' + args if args else ''})"
  131  
  132  
  133  class UnitreeMotionPath:
  134      """The Unitree R1 motions path; exists without a runtime (catalog, status, validation)."""
  135  
  136      robot_id = UNITREE_R1_ID
  137  
  138      def __init__(
  139          self,
  140          guard: ActiveRobotSource,
  141          source_dir: Callable[[], str],
  142          logs: Optional[LogService] = None,
  143          physical: Any = None,
  144          physical_facts: Optional[Callable[[], PhysicalFacts]] = None,
  145          physical_dispatch: Optional[Callable[..., Any]] = None,
  146          simulation: Optional[UnitreeSimulationConfig] = None,
  147          rpc: Optional[SimulatedR1Rpc] = None,
  148          clock: Callable[[], float] = time.time,
  149          history: int = 200,
  150      ) -> None:
  151          self._guard = guard
  152          self._source_dir = source_dir
  153          self._logs = logs
  154          # Stage 22: the physical execution policy gate (None = deny all), the adapter's physical
  155          # facts (never builds a runtime) and its physical dispatch (R1Robot.command, adapter-gated).
  156          self._physical = physical if physical is not None else deny_all()
  157          self._physical_facts = physical_facts
  158          self._physical_dispatch = physical_dispatch
  159          self._sim_config = simulation if simulation is not None else UnitreeSimulationConfig.from_env()
  160          self.rpc = rpc if rpc is not None else SimulatedR1Rpc(self._sim_config.scenario)
  161          self._clock = clock
  162          self._history = history
  163          self._manager: Any = None
  164          self._sim_error: Optional[str] = None
  165          self._lock = threading.Lock()
  166          self._records: "OrderedDict[str, MotionRequestRecord]" = OrderedDict()
  167          self._seq = 0
  168  
  169      # ---- facts -----------------------------------------------------------------
  170  
  171      def _simulation_manager(self) -> Any:
  172          """The simulated command chain, built once on the first simulated request."""
  173          if self._manager is None and self._sim_error is None:
  174              try:
  175                  self._manager = build_simulated_manager(self._source_dir(), self._sim_config, self.rpc)
  176              except (ImportError, OSError, ValueError, RuntimeError) as exc:
  177                  self._sim_error = f"R1 command chain not loadable here ({type(exc).__name__})"
  178          return self._manager
  179  
  180      def execution(self) -> MotionExecution:
  181          physical = self._physical.evaluate(self.robot_id, self.physical_facts()).physical_execution_allowed
  182          return MotionExecution(
  183              dry_run=True,
  184              software_execution=True,
  185              simulation=self._sim_error is None,
  186              real_adapter=True,
  187              physical_execution=physical,
  188              cancel=False,
  189              detail=(
  190                  "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain "
  191                  "(execution gate, posture and task policies) with a simulated RPC; the R1 controller "
  192                  "acknowledges commands and reports no completion. Hardware: R1Robot.command, physical "
  193                  "execution disabled by policy. No cancel: the R1 runtime has none."
  194              ),
  195          )
  196  
  197      def prerequisites(self) -> list[MotionPrerequisite]:
  198          """The R1 command session (enable_commands, initialized, armed) of the simulated chain."""
  199          manager = self._manager
  200          if manager is not None:
  201              status = manager.get_status()
  202              source = "simulated session"
  203              enabled, initialized, armed = status["enable_commands"], status["initialized"], status["armed"]
  204              posture = status.get("accepted_posture") or "UNKNOWN"
  205          else:
  206              session = self._sim_config.session
  207              source = "simulated session (configured, not built yet)"
  208              enabled = session != "disabled"
  209              initialized = session in ("initialized", "armed")
  210              armed = session == "armed"
  211              posture = self._sim_config.posture
  212          return [
  213              MotionPrerequisite(name="Commands enabled", ok=bool(enabled), detail=f"enable_commands, {source}"),
  214              MotionPrerequisite(name="Initialized", ok=bool(initialized), detail=f"command client initialized, {source}"),
  215              MotionPrerequisite(name="Armed", ok=bool(armed), detail=f"command session armed, {source}"),
  216              MotionPrerequisite(name="Accepted posture", ok=None, detail=f"{posture} (requested, not physically confirmed)"),
  217          ]
  218  
  219      def catalog(self) -> MotionCatalogResponse:
  220          actions = []
  221          for a in CATALOG:
  222              modes = [MotionMode.DRY_RUN] if a.protected else [MotionMode.DRY_RUN, MotionMode.SIMULATE]
  223              actions.append(MotionActionModel(
  224                  id=a.id, label=a.label, category=a.category, group=a.group, description=a.description,
  225                  availability=CapabilityState.DRY_RUN, availability_detail=TEST_LATER, hazard=a.hazard,
  226                  modes=modes, mode_detail=PROTECTED_DETAIL if a.protected else None, protected=a.protected,
  227                  extensions={"command": a.command, **dict(a.kwargs), **dict(a.vendor)},
  228              ))
  229          categories = [
  230              MotionCategory(key=k, label=lbl, total=sum(1 for x in actions if x.category == k),
  231                             available=sum(1 for x in actions if x.category == k))
  232              for k, lbl in CATEGORIES
  233          ]
  234          return MotionCatalogResponse(robot_id=self.robot_id, categories=categories, actions=actions, execution=self.execution())
  235  
  236      # ---- requests -------------------------------------------------------------------
  237  
  238      def request(
  239          self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None
  240      ) -> MotionRequestRecord:
  241          ensure_command_target(self._guard, self.robot_id, f"motion request {action_id}", command_kind(mode))
  242          action = BY_ID.get(action_id)
  243          if action is None:
  244              raise UnknownR1Motion(action_id)
  245          if mode == MotionMode.PHYSICAL:
  246              self._physical.require(self.robot_id, self.physical_facts())
  247              if action.protected:
  248                  raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PROTECTED_DETAIL, robot_id=self.robot_id, details={"reason": "protected"})
  249              return self._dispatch_physical(action, request_id)
  250          if mode == MotionMode.SIMULATE and action.protected:
  251              raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PROTECTED_DETAIL, robot_id=self.robot_id, details={"reason": "protected"})
  252  
  253          checks = [
  254              MotionCheck(name="Command", ok=True, detail=f"{_call_text(action)} (Unitree R1 command manager)", blocking=True),
  255              *[MotionCheck(name=p.name, ok=p.ok, detail=p.detail) for p in self.prerequisites()],
  256          ]
  257          if action.hazard:
  258              checks.append(MotionCheck(name="Hazard", ok=None, detail=action.hazard))
  259          checks.append(MotionCheck(name="Posture", ok=None, detail="Transitions are decided by the R1 posture policy"))
  260  
  261          with self._lock:
  262              now = self._clock()
  263              base = dict(
  264                  robot_id=self.robot_id, command="motion_request",
  265                  execution_mode=ExecutionMode.MOCK if mode == MotionMode.SIMULATE else ExecutionMode.DRY_RUN,
  266                  request_id=request_id, action_id=action.id, label=action.label, category=action.category,
  267                  # No robot data is involved: validation and simulation only (DataSource is Booster-shaped, G6).
  268                  mode=mode, checks=checks, source=DataSource.MOCK,
  269                  requested_at=now * _MS, updated_at=now * _MS, finished_at=now * _MS,
  270              )
  271              if mode == MotionMode.DRY_RUN:
  272                  message = "Validated only. Nothing was sent to the robot."
  273                  return self._store(dict(base, accepted=True, state=MotionState.VALIDATED, message=message,
  274                                          events=[MotionEvent(state=MotionState.VALIDATED, at=now * _MS, reason=message)]))
  275              manager = self._simulation_manager()
  276              if manager is None:
  277                  raise R1MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, self._sim_error or "simulation unavailable",
  278                                        robot_id=self.robot_id, details={"reason": "action_interface_unavailable"})
  279              try:
  280                  outcome = command_outcome(action.label, manager.execute(action.command, **dict(action.kwargs)))
  281              except Exception as exc:  # noqa: BLE001 - every outcome is recorded truthfully
  282                  outcome = command_outcome(action.label, error=exc)
  283              done = self._clock() * _MS
  284              started = base["requested_at"] if outcome.state == MotionState.ACKNOWLEDGED else None
  285              return self._store(dict(
  286                  base, backend="simulation", accepted=outcome.state != MotionState.REJECTED, state=outcome.state,
  287                  message=outcome.reason, started_at=started, updated_at=done, finished_at=done,
  288                  events=[MotionEvent(state=outcome.state, at=done, reason=outcome.reason)],
  289              ))
  290  
  291      def physical_facts(self) -> PhysicalFacts:
  292          if self._physical_facts is None:
  293              return PhysicalFacts(False, False, "No Unitree hardware adapter bound")
  294          return self._physical_facts()
  295  
  296      def _dispatch_physical(self, action: R1Action, request_id: Optional[str]) -> MotionRequestRecord:
  297          """Reached only when the policy allows it (never in production): the adapter's own gate decides next."""
  298          if self._physical_dispatch is None:
  299              raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PHYSICAL_DETAIL, robot_id=self.robot_id,
  300                                    details={"reason": "physical_execution_disabled"})
  301          try:
  302              self._physical_dispatch(action.command, **dict(action.kwargs))
  303          except PermissionError as exc:
  304              raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, str(exc), robot_id=self.robot_id,
  305                                    details={"reason": "commands_disabled"}) from exc
  306          except Exception as exc:  # noqa: BLE001 - e.g. no interface configured: nothing was sent
  307              raise R1MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, f"Unitree R1 runtime unavailable ({type(exc).__name__})",
  308                                    robot_id=self.robot_id, details={"reason": "runtime_unavailable"}) from exc
  309          raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, "Unexpected physical dispatch result", robot_id=self.robot_id,
  310                                details={"reason": "physical_execution_disabled"})
  311  
  312      def _store(self, fields: dict[str, Any]) -> MotionRequestRecord:
  313          self._seq += 1
  314          record = MotionRequestRecord(seq=self._seq, **fields)
  315          if self._logs is not None:
  316              self._logs.add(
  317                  Severity.INFO if record.state in (MotionState.VALIDATED, MotionState.ACKNOWLEDGED) else Severity.WARN,
  318                  "motions",
  319                  f"{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.value}",
  320                  robot_id=self.robot_id, category="motion", code=f"motion_{record.state.value.lower()}", request_id=record.request_id,
  321                  execution_mode=record.mode.value, details={"action_id": record.action_id, "backend": record.backend, "physical": record.physical},
  322              )
  323          self._records[record.request_id or f"#{record.seq}"] = record
  324          while len(self._records) > self._history:
  325              self._records.popitem(last=False)
  326          return record
  327  
  328      # ---- reads -------------------------------------------------------------------------
  329  
  330      def get(self, request_id: str) -> Optional[MotionRequestRecord]:
  331          with self._lock:
  332              return self._records.get(request_id)
  333  
  334      def log(self, limit: int = 50) -> list[MotionRequestRecord]:
  335          with self._lock:
  336              return list(self._records.values())[-limit:][::-1]
  337  
  338      def reported_actions(self) -> Optional[ReportedActions]:
  339          return None  # the R1 reports no action activity to the dashboard
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 motion path (Stage 19): catalog, validation, simulated commands. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Every action is one EXISTING ``R1CommandManager.execute(name, **kwargs)`` | Statement / continuation | Contributes Every action is one EXISTING ``R1CommandManager.execute(name, **kwargs)`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | command of the Unitree project (verified against its source by | Statement / continuation | Contributes command of the Unitree project (verified against its source by to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | tests/test_unitree_motion_path.py). Order of every request: | Statement / continuation | Contributes tests/test_unitree_motion_path.py). Order of every request: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | command guard (Stage 05 target, Stage 10 lifecycle)       ensure_command_target | Statement / continuation | Contributes command guard (Stage 05 target, Stage 10 lifecycle) ensure_command_target to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | catalog lookup                                             404 NOT_FOUND | Statement / continuation | Contributes catalog lookup 404 NOT_FOUND to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | physical                                                   409 COMMAND_DISABLED (disabled by policy) | Statement / continuation | Contributes physical 409 COMMAND_DISABLED (disabled by policy) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | protected (simulate)                                       409 COMMAND_DISABLED (protection, Stage 43) | Statement / continuation | Contributes protected (simulate) 409 COMMAND_DISABLED (protection, Stage 43) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | dry_run                                                    VALIDATED, nothing dispatched | Statement / continuation | Contributes dry_run VALIDATED, nothing dispatched to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | simulate                                                   the REAL R1CommandManager with a simulated | Statement / continuation | Contributes simulate the REAL R1CommandManager with a simulated to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | RPC (simulation.py): gate, posture and task | Statement / continuation | Contributes RPC (simulation.py): gate, posture and task to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | policies are the Unitree project's own | Statement / continuation | Contributes policies are the Unitree project's own to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | The R1 controller acknowledges a command and reports no completion, so an | Statement / continuation | Contributes The R1 controller acknowledges a command and reports no completion, so an to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | executed command ends ACKNOWLEDGED (or REJECTED / FAILED / UNCONFIRMED); | Statement / continuation | Contributes executed command ends ACKNOWLEDGED (or REJECTED / FAILED / UNCONFIRMED); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | there is no running state and no cancel. Catalog, status and prerequisite | Statement / continuation | Contributes there is no running state and no cancel. Catalog, status and prerequisite to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | reads never build ``R1Robot`` and import nothing from the Unitree project. | Statement / continuation | Contributes reads never build ``R1Robot`` and import nothing from the Unitree project. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | Locomotion (move, set_velocity, stop_motion) belongs to teleop and is not a | Statement / continuation | Contributes Locomotion (move, set_velocity, stop_motion) belongs to teleop and is not a to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | motion here. | Statement / continuation | Contributes motion here. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | from collections import OrderedDict | Python import | from collections import OrderedDict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 | from types import MappingProxyType | Python import | from types import MappingProxyType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 | from typing import Any, Callable, Mapping, Optional | Python import | from typing import Any, Callable, Mapping, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | from app.models.common import ErrorCode, ExecutionMode | Python import | from app.models.common import ErrorCode, ExecutionMode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from app.models.motions import ( | Python import | from app.models.motions import MotionActionModel, MotionCatalogResponse, MotionCategory, MotionCheck, MotionEvent, MotionExecution, MotionMode, MotionPrerequisite, MotionRequ… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | MotionActionModel, | Statement / continuation | Contributes MotionActionModel, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | MotionCatalogResponse, | Statement / continuation | Contributes MotionCatalogResponse, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | MotionCategory, | Statement / continuation | Contributes MotionCategory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | MotionCheck, | Statement / continuation | Contributes MotionCheck, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | MotionEvent, | Statement / continuation | Contributes MotionEvent, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | MotionExecution, | Statement / continuation | Contributes MotionExecution, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | MotionMode, | Statement / continuation | Contributes MotionMode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | MotionPrerequisite, | Statement / continuation | Contributes MotionPrerequisite, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | MotionRequestRecord, | Statement / continuation | Contributes MotionRequestRecord, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | MotionState, | Statement / continuation | Contributes MotionState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | ReportedActions, | Statement / continuation | Contributes ReportedActions, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | from app.models.status import CapabilityState, DataSource, Severity | Python import | from app.models.status import CapabilityState, DataSource, Severity | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 48 | from app.services.log_service import LogService | Python import | from app.services.log_service import LogService | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 49 | from app.services.physical_policy import PhysicalFacts, deny_all | Python import | from app.services.physical_policy import PhysicalFacts, deny_all | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 50 | from app.services.command_guard import ActiveRobotSource, ensure_command_target | Python import | from app.services.command_guard import ActiveRobotSource, ensure_command_target | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 51 | from app.services.command_policy import command_kind | Python import | from app.services.command_policy import command_kind | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 52 | from app.services.errors import ApiProblem | Python import | from app.services.errors import ApiProblem | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 53 | from app.robots.unitree_r1.simulation import ( | Python import | from app.robots.unitree_r1.simulation import SimulatedR1Rpc, UnitreeSimulationConfig, build_simulated_manager, command_outcome | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 54 | SimulatedR1Rpc, | Statement / continuation | Contributes SimulatedR1Rpc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | UnitreeSimulationConfig, | Statement / continuation | Contributes UnitreeSimulationConfig, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | build_simulated_manager, | Statement / continuation | Contributes build_simulated_manager, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | command_outcome, | Statement / continuation | Contributes command_outcome, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | UNITREE_R1_ID = "unitree_r1" | Assignment / annotation | Updates UNITREE_R1_ID from 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_R1_ID |
| 61 | PROTECTED_DETAIL = "Protected: may drop the robot. Dry run only until operator protection exists." | Assignment / annotation | Updates PROTECTED_DETAIL from 'Protected: may drop the robot. Dry run only until operator protection exists.'. | Evaluated in module / file scope; state changes may affect later calls. | PROTECTED_DETAIL |
| 62 | PHYSICAL_DETAIL = "Physical execution is disabled by policy: no request reaches the robot." | Assignment / annotation | Updates PHYSICAL_DETAIL from 'Physical execution is disabled by policy: no request reaches the robot.'. | Evaluated in module / file scope; state changes may affect later calls. | PHYSICAL_DETAIL |
| 63 | TEST_LATER = "Implemented in the R1 runtime; hardware test later" | Assignment / annotation | Updates TEST_LATER from 'Implemented in the R1 runtime; hardware test later'. | Evaluated in module / file scope; state changes may affect later calls. | TEST_LATER |
| 64 | _MS = 1000.0 | Assignment / annotation | Updates _MS from 1000.0. | Evaluated in module / file scope; state changes may affect later calls. | _MS |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 68 | class R1Action: | Class definition | Binds R1Action with bases object. | Class body is evaluated when the definition is reached. | R1Action |
| 69 | id: str | Assignment / annotation | Updates id from (annotation only). | Evaluated in R1Action; state changes may affect later calls. | id |
| 70 | label: str | Assignment / annotation | Updates label from (annotation only). | Evaluated in R1Action; state changes may affect later calls. | label |
| 71 | category: str | Assignment / annotation | Updates category from (annotation only). | Evaluated in R1Action; state changes may affect later calls. | category |
| 72 | group: str | Assignment / annotation | Updates group from (annotation only). | Evaluated in R1Action; state changes may affect later calls. | group |
| 73 | description: str | Assignment / annotation | Updates description from (annotation only). | Evaluated in R1Action; state changes may affect later calls. | description |
| 74 | # R1CommandManager.execute() name and keyword arguments. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | command: str | Assignment / annotation | Updates command from (annotation only). | Evaluated in R1Action; state changes may affect later calls. | command |
| 76 | kwargs: Mapping[str, Any] = field(default_factory=dict) | Assignment / annotation | Updates kwargs from field(default_factory=dict). | Evaluated in R1Action; state changes may affect later calls. | kwargs |
| 77 | # Vendor facts (FSM or task id and name), display only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | vendor: Mapping[str, Any] = field(default_factory=dict) | Assignment / annotation | Updates vendor from field(default_factory=dict). | Evaluated in R1Action; state changes may affect later calls. | vendor |
| 79 | hazard: Optional[str] = None | Assignment / annotation | Updates hazard from None. | Evaluated in R1Action; state changes may affect later calls. | hazard |
| 80 | protected: bool = False | Assignment / annotation | Updates protected from False. | Evaluated in R1Action; state changes may affect later calls. | protected |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | def _a(id: str, label: str, category: str, group: str, description: str, command: str, vendor: dict[str, Any], | Function definition | Binds _a with arguments id: str, label: str, category: str, group: str, description: str, command: str, vendor: dict[str, Any], kwargs: Optional[dict[str… . | Defines the callable during module or class initialization; body runs on invocation. | _a |
| 84 | kwargs: Optional[dict[str, Any]] = None, hazard: Optional[str] = None, protected: bool = False) -&gt; R1Action: | Statement / continuation | Contributes kwargs: Optional[dict[str, Any]] = None, hazard: Optional[str] = None, protected: bool = False) -&gt; R1Action: to the surrounding expression, declaration or configuration. | Interpreted in _a; effects depend on adjacent lines. | Enclosing construct |
| 85 | return R1Action(id, label, category, group, description, command, MappingProxyType(dict(kwargs or {})), | Return | Exits with R1Action(id, label, category, group, description, command, MappingProxyType(dict(kwargs or {})), MappingProxyType(vendor), hazard, protected). | Control and any result return to the caller. | Caller |
| 86 | MappingProxyType(vendor), hazard, protected) | Function or method call | Applies MappingProxyType to vendor. | Runs when _a reaches the expression. | MappingProxyType |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | CATEGORIES: tuple[tuple[str, str], ...] = (("posture", "Posture"), ("gesture", "Gestures")) | Assignment / annotation | Updates CATEGORIES from (('posture', 'Posture'), ('gesture', 'Gestures')). | Evaluated in module / file scope; state changes may affect later calls. | CATEGORIES |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | CATALOG: tuple[R1Action, ...] = ( | Assignment / annotation | Updates CATALOG from (_a('zero_torque', 'Zero Torque', 'posture', 'State transitions', 'Motors produce no torque.', 'zero_torque', {'fsm_id': 0, 'fsm_name': 'ZeroTorque'}, hazard='…. | Evaluated in module / file scope; state changes may affect later calls. | CATALOG |
| 92 | _a("zero_torque", "Zero Torque", "posture", "State transitions", "Motors produce no torque.", "zero_torque", | Function or method call | Applies _a to 'zero_torque', 'Zero Torque', 'posture', 'State transitions', 'Motors produce no torque.', 'zero_torque', {'fsm_id': 0, 'fsm_name': 'ZeroTorque'}. | Runs when module / file scope reaches the expression. | _a |
| 93 | {"fsm_id": 0, "fsm_name": "ZeroTorque"}, hazard="No motor torque: the robot falls unless supported", protected=True), | Statement / continuation | Contributes {"fsm_id": 0, "fsm_name": "ZeroTorque"}, hazard="No motor torque: the robot falls unless supported", protected=True), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | _a("damp", "Damp", "posture", "State transitions", "Damped joints; not a normal stop (R1 stop policy).", "damp", | Function or method call | Applies _a to 'damp', 'Damp', 'posture', 'State transitions', 'Damped joints; not a normal stop (R1 stop policy).', 'damp', {'fsm_id': 1, 'fsm_name': 'Damp'}. | Runs when module / file scope reaches the expression. | _a |
| 95 | {"fsm_id": 1, "fsm_name": "Damp"}, hazard="Damped joints: the robot may sag or fall", protected=True), | Statement / continuation | Contributes {"fsm_id": 1, "fsm_name": "Damp"}, hazard="Damped joints: the robot may sag or fall", protected=True), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | _a("stance", "Stance", "posture", "State transitions", "Stand in place.", "stance", | Function or method call | Applies _a to 'stance', 'Stance', 'posture', 'State transitions', 'Stand in place.', 'stance', {'fsm_id': 4, 'fsm_name': 'Stance'}. | Runs when module / file scope reaches the expression. | _a |
| 97 | {"fsm_id": 4, "fsm_name": "Stance"}, hazard="Whole-body motion: clear space around the robot"), | Statement / continuation | Contributes {"fsm_id": 4, "fsm_name": "Stance"}, hazard="Whole-body motion: clear space around the robot"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | _a("start", "Start", "posture", "State transitions", "Locomotion-ready state (R1Robot.start() is this command).", "start", | Function or method call | Applies _a to 'start', 'Start', 'posture', 'State transitions', 'Locomotion-ready state (R1Robot.start() is this command).', 'start', {'fsm_id': 811, 'fsm_nam…. | Runs when module / file scope reaches the expression. | _a |
| 99 | {"fsm_id": 811, "fsm_name": "Start"}, hazard="Whole-body motion: clear space around the robot"), | Statement / continuation | Contributes {"fsm_id": 811, "fsm_name": "Start"}, hazard="Whole-body motion: clear space around the robot"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | _a("lie_to_stand", "Lie to Stand", "posture", "Posture transitions", "Stand up from lying.", "lie_to_stand", | Function or method call | Applies _a to 'lie_to_stand', 'Lie to Stand', 'posture', 'Posture transitions', 'Stand up from lying.', 'lie_to_stand', {'fsm_id': 701, 'fsm_name': 'Lie2Stand…. | Runs when module / file scope reaches the expression. | _a |
| 101 | {"fsm_id": 701, "fsm_name": "Lie2StandUp"}, hazard="Whole-body motion: clear space around the robot"), | Statement / continuation | Contributes {"fsm_id": 701, "fsm_name": "Lie2StandUp"}, hazard="Whole-body motion: clear space around the robot"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | _a("stand_to_lie", "Stand to Lie", "posture", "Posture transitions", "Lie down from standing.", "stand_to_lie", | Function or method call | Applies _a to 'stand_to_lie', 'Stand to Lie', 'posture', 'Posture transitions', 'Lie down from standing.', 'stand_to_lie', {'fsm_id': 702, 'fsm_name': 'StandU…. | Runs when module / file scope reaches the expression. | _a |
| 103 | {"fsm_id": 702, "fsm_name": "StandUp2Lie"}, hazard="The robot lowers itself to the ground", protected=True), | Statement / continuation | Contributes {"fsm_id": 702, "fsm_name": "StandUp2Lie"}, hazard="The robot lowers itself to the ground", protected=True), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | _a("wave_hand_continuous", "Wave Hand (continuous)", "gesture", "Wave", "Keep waving.", "wave_hand", | Function or method call | Applies _a to 'wave_hand_continuous', 'Wave Hand (continuous)', 'gesture', 'Wave', 'Keep waving.', 'wave_hand', {'task_id': 1, 'task_name': 'WaveHandContinuou…. | Runs when module / file scope reaches the expression. | _a |
| 105 | {"task_id": 1, "task_name": "WaveHandContinuous"}, kwargs={"continuous": True}), | Statement / continuation | Contributes {"task_id": 1, "task_name": "WaveHandContinuous"}, kwargs={"continuous": True}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | _a("wave_hand_stop", "Wave Hand Stop", "gesture", "Wave", "Task 0 (WaveHandStop); sent by wave_hand(continuous=False).", | Function or method call | Applies _a to 'wave_hand_stop', 'Wave Hand Stop', 'gesture', 'Wave', 'Task 0 (WaveHandStop); sent by wave_hand(continuous=False).', 'wave_hand', {'task_id': 0…. | Runs when module / file scope reaches the expression. | _a |
| 107 | "wave_hand", {"task_id": 0, "task_name": "WaveHandStop"}, kwargs={"continuous": False}), | Statement / continuation | Contributes "wave_hand", {"task_id": 0, "task_name": "WaveHandStop"}, kwargs={"continuous": False}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | _a("shake_hand_stage_2", "Shake Hand (stage 2)", "gesture", "Shake hand", "Handshake stage 2.", "shake_hand", | Function or method call | Applies _a to 'shake_hand_stage_2', 'Shake Hand (stage 2)', 'gesture', 'Shake hand', 'Handshake stage 2.', 'shake_hand', {'task_id': 2, 'task_name': 'ShakeHan…. | Runs when module / file scope reaches the expression. | _a |
| 109 | {"task_id": 2, "task_name": "ShakeHandStage2"}, kwargs={"stage": 2}), | Statement / continuation | Contributes {"task_id": 2, "task_name": "ShakeHandStage2"}, kwargs={"stage": 2}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | _a("shake_hand_stage_3", "Shake Hand (stage 3)", "gesture", "Shake hand", "Handshake stage 3.", "shake_hand", | Function or method call | Applies _a to 'shake_hand_stage_3', 'Shake Hand (stage 3)', 'gesture', 'Shake hand', 'Handshake stage 3.', 'shake_hand', {'task_id': 3, 'task_name': 'ShakeHan…. | Runs when module / file scope reaches the expression. | _a |
| 111 | {"task_id": 3, "task_name": "ShakeHandStage3"}, kwargs={"stage": 3}), | Statement / continuation | Contributes {"task_id": 3, "task_name": "ShakeHandStage3"}, kwargs={"stage": 3}), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | BY_ID: Mapping[str, R1Action] = MappingProxyType({a.id: a for a in CATALOG}) | Assignment / annotation | Updates BY_ID from MappingProxyType({a.id: a for a in CATALOG}). | Evaluated in module / file scope; state changes may affect later calls. | BY_ID |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | class UnknownR1Motion(ApiProblem, KeyError): | Class definition | Binds UnknownR1Motion with bases ApiProblem, KeyError. | Class body is evaluated when the definition is reached. | UnknownR1Motion |
| 117 | def __init__(self, action_id: str) -&gt; None: | Function definition | Binds __init__ with arguments self, action_id: str . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 118 | super().__init__(ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'", robot_id=UNITREE_R1_ID, details={"action_id": action_id}) | Function or method call | Applies super().__init__ to ErrorCode.NOT_FOUND, f"Unknown motion '{action_id}'". | Runs when UnknownR1Motion.__init__ reaches the expression. | super().__init__ |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def __str__(self) -&gt; str: | Function definition | Binds __str__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __str__ |
| 121 | return self.message | Return | Exits with self.message. | Control and any result return to the caller. | Caller |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | class R1MotionRefused(ApiProblem, RuntimeError): | Class definition | Binds R1MotionRefused with bases ApiProblem, RuntimeError. | Class body is evaluated when the definition is reached. | R1MotionRefused |
| 125 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | def _call_text(action: R1Action) -&gt; str: | Function definition | Binds _call_text with arguments action: R1Action . | Defines the callable during module or class initialization; body runs on invocation. | _call_text |
| 129 | args = ", ".join(f"{k}={v!r}" for k, v in action.kwargs.items()) | Assignment / annotation | Updates args from ', '.join((f'{k}={v!r}' for k, v in action.kwargs.items())). | Evaluated in _call_text; state changes may affect later calls. | args |
| 130 | return f"R1CommandManager.execute({action.command!r}{', ' + args if args else ''})" | Return | Exits with f'R1CommandManager.execute({action.command!r}{(', ' + args if args else '')})'. | Control and any result return to the caller. | Caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | class UnitreeMotionPath: | Class definition | Binds UnitreeMotionPath with bases object. | Class body is evaluated when the definition is reached. | UnitreeMotionPath |
| 134 | """The Unitree R1 motions path; exists without a runtime (catalog, status, validation).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | robot_id = UNITREE_R1_ID | Assignment / annotation | Updates robot_id from UNITREE_R1_ID. | Evaluated in UnitreeMotionPath; state changes may affect later calls. | robot_id |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def __init__( | Function definition | Binds __init__ with arguments self, guard: ActiveRobotSource, source_dir: Callable[[], str], logs: Optional[LogService]=None, physical: Any=None, physical_fact… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 139 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 140 | guard: ActiveRobotSource, | Statement / continuation | Contributes guard: ActiveRobotSource, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 141 | source_dir: Callable[[], str], | Statement / continuation | Contributes source_dir: Callable[[], str], to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 142 | logs: Optional[LogService] = None, | Statement / continuation | Contributes logs: Optional[LogService] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 143 | physical: Any = None, | Statement / continuation | Contributes physical: Any = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 144 | physical_facts: Optional[Callable[[], PhysicalFacts]] = None, | Statement / continuation | Contributes physical_facts: Optional[Callable[[], PhysicalFacts]] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 145 | physical_dispatch: Optional[Callable[..., Any]] = None, | Statement / continuation | Contributes physical_dispatch: Optional[Callable[..., Any]] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 146 | simulation: Optional[UnitreeSimulationConfig] = None, | Statement / continuation | Contributes simulation: Optional[UnitreeSimulationConfig] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 147 | rpc: Optional[SimulatedR1Rpc] = None, | Statement / continuation | Contributes rpc: Optional[SimulatedR1Rpc] = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 148 | clock: Callable[[], float] = time.time, | Statement / continuation | Contributes clock: Callable[[], float] = time.time, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 149 | history: int = 200, | Statement / continuation | Contributes history: int = 200, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 150 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.__init__; effects depend on adjacent lines. | Enclosing construct |
| 151 | self._guard = guard | Assignment / annotation | Updates self._guard from guard. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._guard |
| 152 | self._source_dir = source_dir | Assignment / annotation | Updates self._source_dir from source_dir. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._source_dir |
| 153 | self._logs = logs | Assignment / annotation | Updates self._logs from logs. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._logs |
| 154 | # Stage 22: the physical execution policy gate (None = deny all), the adapter's physical | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | # facts (never builds a runtime) and its physical dispatch (R1Robot.command, adapter-gated). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | self._physical = physical if physical is not None else deny_all() | Assignment / annotation | Updates self._physical from physical if physical is not None else deny_all(). | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._physical |
| 157 | self._physical_facts = physical_facts | Assignment / annotation | Updates self._physical_facts from physical_facts. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._physical_facts |
| 158 | self._physical_dispatch = physical_dispatch | Assignment / annotation | Updates self._physical_dispatch from physical_dispatch. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._physical_dispatch |
| 159 | self._sim_config = simulation if simulation is not None else UnitreeSimulationConfig.from_env() | Assignment / annotation | Updates self._sim_config from simulation if simulation is not None else UnitreeSimulationConfig.from_env(). | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._sim_config |
| 160 | self.rpc = rpc if rpc is not None else SimulatedR1Rpc(self._sim_config.scenario) | Assignment / annotation | Updates self.rpc from rpc if rpc is not None else SimulatedR1Rpc(self._sim_config.scenario). | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self.rpc |
| 161 | self._clock = clock | Assignment / annotation | Updates self._clock from clock. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._clock |
| 162 | self._history = history | Assignment / annotation | Updates self._history from history. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._history |
| 163 | self._manager: Any = None | Assignment / annotation | Updates self._manager from None. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._manager |
| 164 | self._sim_error: Optional[str] = None | Assignment / annotation | Updates self._sim_error from None. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._sim_error |
| 165 | self._lock = threading.Lock() | Assignment / annotation | Updates self._lock from threading.Lock(). | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._lock |
| 166 | self._records: "OrderedDict[str, MotionRequestRecord]" = OrderedDict() | Assignment / annotation | Updates self._records from OrderedDict(). | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._records |
| 167 | self._seq = 0 | Assignment / annotation | Updates self._seq from 0. | Evaluated in UnitreeMotionPath.__init__; state changes may affect later calls. | self._seq |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | # ---- facts ----------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | def _simulation_manager(self) -&gt; Any: | Function definition | Binds _simulation_manager with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _simulation_manager |
| 172 | """The simulated command chain, built once on the first simulated request.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 173 | if self._manager is None and self._sim_error is None: | Conditional | Checks self._manager is None and self._sim_error is None. | Only the matching branch executes in UnitreeMotionPath._simulation_manager. | Branch body |
| 174 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._simulation_manager; effects depend on adjacent lines. | Enclosing construct |
| 175 | self._manager = build_simulated_manager(self._source_dir(), self._sim_config, self.rpc) | Assignment / annotation | Updates self._manager from build_simulated_manager(self._source_dir(), self._sim_config, self.rpc). | Evaluated in UnitreeMotionPath._simulation_manager; state changes may affect later calls. | self._manager |
| 176 | except (ImportError, OSError, ValueError, RuntimeError) as exc: | Statement / continuation | Contributes except (ImportError, OSError, ValueError, RuntimeError) as exc: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._simulation_manager; effects depend on adjacent lines. | Enclosing construct |
| 177 | self._sim_error = f"R1 command chain not loadable here ({type(exc).__name__})" | Assignment / annotation | Updates self._sim_error from f'R1 command chain not loadable here ({type(exc).__name__})'. | Evaluated in UnitreeMotionPath._simulation_manager; state changes may affect later calls. | self._sim_error |
| 178 | return self._manager | Return | Exits with self._manager. | Control and any result return to the caller. | Caller |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | def execution(self) -&gt; MotionExecution: | Function definition | Binds execution with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | execution |
| 181 | physical = self._physical.evaluate(self.robot_id, self.physical_facts()).physical_execution_allowed | Assignment / annotation | Updates physical from self._physical.evaluate(self.robot_id, self.physical_facts()).physical_execution_allowed. | Evaluated in UnitreeMotionPath.execution; state changes may affect later calls. | physical |
| 182 | return MotionExecution( | Return | Exits with MotionExecution(dry_run=True, software_execution=True, simulation=self._sim_error is None, real_adapter=True, physical_execution=physical, cance…. | Control and any result return to the caller. | Caller |
| 183 | dry_run=True, | Statement / continuation | Contributes dry_run=True, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 184 | software_execution=True, | Statement / continuation | Contributes software_execution=True, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 185 | simulation=self._sim_error is None, | Statement / continuation | Contributes simulation=self._sim_error is None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 186 | real_adapter=True, | Statement / continuation | Contributes real_adapter=True, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 187 | physical_execution=physical, | Statement / continuation | Contributes physical_execution=physical, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 188 | cancel=False, | Statement / continuation | Contributes cancel=False, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 189 | detail=( | Statement / continuation | Contributes detail=( to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 190 | "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain " | Statement / continuation | Contributes "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain " to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 191 | "(execution gate, posture and task policies) with a simulated RPC; the R1 controller " | Statement / continuation | Contributes "(execution gate, posture and task policies) with a simulated RPC; the R1 controller " to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 192 | "acknowledges commands and reports no completion. Hardware: R1Robot.command, physical " | Statement / continuation | Contributes "acknowledges commands and reports no completion. Hardware: R1Robot.command, physical " to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 193 | "execution disabled by policy. No cancel: the R1 runtime has none." | Statement / continuation | Contributes "execution disabled by policy. No cancel: the R1 runtime has none." to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.execution; effects depend on adjacent lines. | Enclosing construct |
| 194 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | def prerequisites(self) -&gt; list[MotionPrerequisite]: | Function definition | Binds prerequisites with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | prerequisites |
| 198 | """The R1 command session (enable_commands, initialized, armed) of the simulated chain.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 199 | manager = self._manager | Assignment / annotation | Updates manager from self._manager. | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | manager |
| 200 | if manager is not None: | Conditional | Checks manager is not None. | Only the matching branch executes in UnitreeMotionPath.prerequisites. | Branch body |
| 201 | status = manager.get_status() | Assignment / annotation | Updates status from manager.get_status(). | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | status |
| 202 | source = "simulated session" | Assignment / annotation | Updates source from 'simulated session'. | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | source |
| 203 | enabled, initialized, armed = status["enable_commands"], status["initialized"], status["armed"] | Assignment / annotation | Updates (enabled, initialized, armed) from (status['enable_commands'], status['initialized'], status['armed']). | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | (enabled, initialized, armed) |
| 204 | posture = status.get("accepted_posture") or "UNKNOWN" | Assignment / annotation | Updates posture from status.get('accepted_posture') or 'UNKNOWN'. | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | posture |
| 205 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.prerequisites; effects depend on adjacent lines. | Enclosing construct |
| 206 | session = self._sim_config.session | Assignment / annotation | Updates session from self._sim_config.session. | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | session |
| 207 | source = "simulated session (configured, not built yet)" | Assignment / annotation | Updates source from 'simulated session (configured, not built yet)'. | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | source |
| 208 | enabled = session != "disabled" | Assignment / annotation | Updates enabled from session != 'disabled'. | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | enabled |
| 209 | initialized = session in ("initialized", "armed") | Assignment / annotation | Updates initialized from session in ('initialized', 'armed'). | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | initialized |
| 210 | armed = session == "armed" | Assignment / annotation | Updates armed from session == 'armed'. | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | armed |
| 211 | posture = self._sim_config.posture | Assignment / annotation | Updates posture from self._sim_config.posture. | Evaluated in UnitreeMotionPath.prerequisites; state changes may affect later calls. | posture |
| 212 | return [ | Return | Exits with [MotionPrerequisite(name='Commands enabled', ok=bool(enabled), detail=f'enable_commands, {source}'), MotionPrerequisite(name='Initialized', ok=b…. | Control and any result return to the caller. | Caller |
| 213 | MotionPrerequisite(name="Commands enabled", ok=bool(enabled), detail=f"enable_commands, {source}"), | Function or method call | Applies MotionPrerequisite to the configured arguments. | Runs when UnitreeMotionPath.prerequisites reaches the expression. | MotionPrerequisite |
| 214 | MotionPrerequisite(name="Initialized", ok=bool(initialized), detail=f"command client initialized, {source}"), | Function or method call | Applies MotionPrerequisite to the configured arguments. | Runs when UnitreeMotionPath.prerequisites reaches the expression. | MotionPrerequisite |
| 215 | MotionPrerequisite(name="Armed", ok=bool(armed), detail=f"command session armed, {source}"), | Function or method call | Applies MotionPrerequisite to the configured arguments. | Runs when UnitreeMotionPath.prerequisites reaches the expression. | MotionPrerequisite |
| 216 | MotionPrerequisite(name="Accepted posture", ok=None, detail=f"{posture} (requested, not physically confirmed)"), | Function or method call | Applies MotionPrerequisite to the configured arguments. | Runs when UnitreeMotionPath.prerequisites reaches the expression. | MotionPrerequisite |
| 217 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | def catalog(self) -&gt; MotionCatalogResponse: | Function definition | Binds catalog with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | catalog |
| 220 | actions = [] | Assignment / annotation | Updates actions from []. | Evaluated in UnitreeMotionPath.catalog; state changes may affect later calls. | actions |
| 221 | for a in CATALOG: | Iteration | Binds a for members of CATALOG. | Repeats the enclosed operations in UnitreeMotionPath.catalog. | Loop body |
| 222 | modes = [MotionMode.DRY_RUN] if a.protected else [MotionMode.DRY_RUN, MotionMode.SIMULATE] | Assignment / annotation | Updates modes from [MotionMode.DRY_RUN] if a.protected else [MotionMode.DRY_RUN, MotionMode.SIMULATE]. | Evaluated in UnitreeMotionPath.catalog; state changes may affect later calls. | modes |
| 223 | actions.append(MotionActionModel( | Function or method call | Applies actions.append to MotionActionModel(id=a.id, label=a.label, category=a.category, group=a.group, description=a.description, availability=CapabilityState.DRY_RUN, a…. | Runs when UnitreeMotionPath.catalog reaches the expression. | actions.append |
| 224 | id=a.id, label=a.label, category=a.category, group=a.group, description=a.description, | Statement / continuation | Contributes id=a.id, label=a.label, category=a.category, group=a.group, description=a.description, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 225 | availability=CapabilityState.DRY_RUN, availability_detail=TEST_LATER, hazard=a.hazard, | Statement / continuation | Contributes availability=CapabilityState.DRY_RUN, availability_detail=TEST_LATER, hazard=a.hazard, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 226 | modes=modes, mode_detail=PROTECTED_DETAIL if a.protected else None, protected=a.protected, | Statement / continuation | Contributes modes=modes, mode_detail=PROTECTED_DETAIL if a.protected else None, protected=a.protected, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 227 | extensions={"command": a.command, **dict(a.kwargs), **dict(a.vendor)}, | Function or method call | Applies dict to a.kwargs. | Runs when UnitreeMotionPath.catalog reaches the expression. | dict |
| 228 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 229 | categories = [ | Assignment / annotation | Updates categories from [MotionCategory(key=k, label=lbl, total=sum((1 for x in actions if x.category == k)), available=sum((1 for x in actions if x.category == k))) for k, lbl in CAT…. | Evaluated in UnitreeMotionPath.catalog; state changes may affect later calls. | categories |
| 230 | MotionCategory(key=k, label=lbl, total=sum(1 for x in actions if x.category == k), | Function or method call | Applies MotionCategory to the configured arguments. | Runs when UnitreeMotionPath.catalog reaches the expression. | MotionCategory |
| 231 | available=sum(1 for x in actions if x.category == k)) | Function or method call | Applies sum to (1 for x in actions if x.category == k). | Runs when UnitreeMotionPath.catalog reaches the expression. | sum |
| 232 | for k, lbl in CATEGORIES | Statement / continuation | Contributes for k, lbl in CATEGORIES to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.catalog; effects depend on adjacent lines. | Enclosing construct |
| 233 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | return MotionCatalogResponse(robot_id=self.robot_id, categories=categories, actions=actions, execution=self.execution()) | Return | Exits with MotionCatalogResponse(robot_id=self.robot_id, categories=categories, actions=actions, execution=self.execution()). | Control and any result return to the caller. | Caller |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | # ---- requests ------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | def request( | Function definition | Binds request with arguments self, action_id: str, mode: MotionMode, closure: Optional[float]=None, request_id: Optional[str]=None . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 239 | self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None | Statement / continuation | Contributes self, action_id: str, mode: MotionMode, closure: Optional[float] = None, request_id: Optional[str] = None to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 240 | ) -&gt; MotionRequestRecord: | Statement / continuation | Contributes ) -&gt; MotionRequestRecord: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 241 | ensure_command_target(self._guard, self.robot_id, f"motion request {action_id}", command_kind(mode)) | Function or method call | Applies ensure_command_target to self._guard, self.robot_id, f'motion request {action_id}', command_kind(mode). | Runs when UnitreeMotionPath.request reaches the expression. | ensure_command_target |
| 242 | action = BY_ID.get(action_id) | Assignment / annotation | Updates action from BY_ID.get(action_id). | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | action |
| 243 | if action is None: | Conditional | Checks action is None. | Only the matching branch executes in UnitreeMotionPath.request. | Branch body |
| 244 | raise UnknownR1Motion(action_id) | Exception | Raises UnknownR1Motion(action_id). | Unwinds until a compatible handler catches it. | Exception handlers |
| 245 | if mode == MotionMode.PHYSICAL: | Conditional | Checks mode == MotionMode.PHYSICAL. | Only the matching branch executes in UnitreeMotionPath.request. | Branch body |
| 246 | self._physical.require(self.robot_id, self.physical_facts()) | Function or method call | Applies self._physical.require to self.robot_id, self.physical_facts(). | Runs when UnitreeMotionPath.request reaches the expression. | self._physical.require |
| 247 | if action.protected: | Conditional | Checks action.protected. | Only the matching branch executes in UnitreeMotionPath.request. | Branch body |
| 248 | raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PROTECTED_DETAIL, robot_id=self.robot_id, details={"reason": "protected"}) | Exception | Raises R1MotionRefused(ErrorCode.COMMAND_DISABLED, PROTECTED_DETAIL, robot_id=self.robot_id, details={'reason': 'protected'}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 249 | return self._dispatch_physical(action, request_id) | Return | Exits with self._dispatch_physical(action, request_id). | Control and any result return to the caller. | Caller |
| 250 | if mode == MotionMode.SIMULATE and action.protected: | Conditional | Checks mode == MotionMode.SIMULATE and action.protected. | Only the matching branch executes in UnitreeMotionPath.request. | Branch body |
| 251 | raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PROTECTED_DETAIL, robot_id=self.robot_id, details={"reason": "protected"}) | Exception | Raises R1MotionRefused(ErrorCode.COMMAND_DISABLED, PROTECTED_DETAIL, robot_id=self.robot_id, details={'reason': 'protected'}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | checks = [ | Assignment / annotation | Updates checks from [MotionCheck(name='Command', ok=True, detail=f'{_call_text(action)} (Unitree R1 command manager)', blocking=True), *[MotionCheck(name=p.name, ok=p.ok, detail=p…. | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | checks |
| 254 | MotionCheck(name="Command", ok=True, detail=f"{_call_text(action)} (Unitree R1 command manager)", blocking=True), | Function or method call | Applies MotionCheck to the configured arguments. | Runs when UnitreeMotionPath.request reaches the expression. | MotionCheck |
| 255 | *[MotionCheck(name=p.name, ok=p.ok, detail=p.detail) for p in self.prerequisites()], | Function or method call | Applies MotionCheck to the configured arguments. | Runs when UnitreeMotionPath.request reaches the expression. | MotionCheck |
| 256 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 | if action.hazard: | Conditional | Checks action.hazard. | Only the matching branch executes in UnitreeMotionPath.request. | Branch body |
| 258 | checks.append(MotionCheck(name="Hazard", ok=None, detail=action.hazard)) | Function or method call | Applies checks.append to MotionCheck(name='Hazard', ok=None, detail=action.hazard). | Runs when UnitreeMotionPath.request reaches the expression. | checks.append |
| 259 | checks.append(MotionCheck(name="Posture", ok=None, detail="Transitions are decided by the R1 posture policy")) | Function or method call | Applies checks.append to MotionCheck(name='Posture', ok=None, detail='Transitions are decided by the R1 posture policy'). | Runs when UnitreeMotionPath.request reaches the expression. | checks.append |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 262 | now = self._clock() | Assignment / annotation | Updates now from self._clock(). | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | now |
| 263 | base = dict( | Assignment / annotation | Updates base from dict(robot_id=self.robot_id, command='motion_request', execution_mode=ExecutionMode.MOCK if mode == MotionMode.SIMULATE else ExecutionMode.DRY_RUN, request_id=…. | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | base |
| 264 | robot_id=self.robot_id, command="motion_request", | Statement / continuation | Contributes robot_id=self.robot_id, command="motion_request", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 265 | execution_mode=ExecutionMode.MOCK if mode == MotionMode.SIMULATE else ExecutionMode.DRY_RUN, | Statement / continuation | Contributes execution_mode=ExecutionMode.MOCK if mode == MotionMode.SIMULATE else ExecutionMode.DRY_RUN, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 266 | request_id=request_id, action_id=action.id, label=action.label, category=action.category, | Statement / continuation | Contributes request_id=request_id, action_id=action.id, label=action.label, category=action.category, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 267 | # No robot data is involved: validation and simulation only (DataSource is Booster-shaped, G6). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 268 | mode=mode, checks=checks, source=DataSource.MOCK, | Statement / continuation | Contributes mode=mode, checks=checks, source=DataSource.MOCK, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 269 | requested_at=now * _MS, updated_at=now * _MS, finished_at=now * _MS, | Statement / continuation | Contributes requested_at=now * _MS, updated_at=now * _MS, finished_at=now * _MS, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 270 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 | if mode == MotionMode.DRY_RUN: | Conditional | Checks mode == MotionMode.DRY_RUN. | Only the matching branch executes in UnitreeMotionPath.request. | Branch body |
| 272 | message = "Validated only. Nothing was sent to the robot." | Assignment / annotation | Updates message from 'Validated only. Nothing was sent to the robot.'. | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | message |
| 273 | return self._store(dict(base, accepted=True, state=MotionState.VALIDATED, message=message, | Return | Exits with self._store(dict(base, accepted=True, state=MotionState.VALIDATED, message=message, events=[MotionEvent(state=MotionState.VALIDATED, at=now * _M…. | Control and any result return to the caller. | Caller |
| 274 | events=[MotionEvent(state=MotionState.VALIDATED, at=now * _MS, reason=message)])) | Function or method call | Applies MotionEvent to the configured arguments. | Runs when UnitreeMotionPath.request reaches the expression. | MotionEvent |
| 275 | manager = self._simulation_manager() | Assignment / annotation | Updates manager from self._simulation_manager(). | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | manager |
| 276 | if manager is None: | Conditional | Checks manager is None. | Only the matching branch executes in UnitreeMotionPath.request. | Branch body |
| 277 | raise R1MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, self._sim_error or "simulation unavailable", | Exception | Raises R1MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, self._sim_error or 'simulation unavailable', robot_id=self.robot_id, details={'reason': 'action_i…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 278 | robot_id=self.robot_id, details={"reason": "action_interface_unavailable"}) | Statement / continuation | Contributes robot_id=self.robot_id, details={"reason": "action_interface_unavailable"}) to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 279 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 280 | outcome = command_outcome(action.label, manager.execute(action.command, **dict(action.kwargs))) | Assignment / annotation | Updates outcome from command_outcome(action.label, manager.execute(action.command, **dict(action.kwargs))). | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | outcome |
| 281 | except Exception as exc:  # noqa: BLE001 - every outcome is recorded truthfully | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - every outcome is recorded truthfully to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 282 | outcome = command_outcome(action.label, error=exc) | Assignment / annotation | Updates outcome from command_outcome(action.label, error=exc). | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | outcome |
| 283 | done = self._clock() * _MS | Assignment / annotation | Updates done from self._clock() * _MS. | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | done |
| 284 | started = base["requested_at"] if outcome.state == MotionState.ACKNOWLEDGED else None | Assignment / annotation | Updates started from base['requested_at'] if outcome.state == MotionState.ACKNOWLEDGED else None. | Evaluated in UnitreeMotionPath.request; state changes may affect later calls. | started |
| 285 | return self._store(dict( | Return | Exits with self._store(dict(base, backend='simulation', accepted=outcome.state != MotionState.REJECTED, state=outcome.state, message=outcome.reason, starte…. | Control and any result return to the caller. | Caller |
| 286 | base, backend="simulation", accepted=outcome.state != MotionState.REJECTED, state=outcome.state, | Statement / continuation | Contributes base, backend="simulation", accepted=outcome.state != MotionState.REJECTED, state=outcome.state, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 287 | message=outcome.reason, started_at=started, updated_at=done, finished_at=done, | Statement / continuation | Contributes message=outcome.reason, started_at=started, updated_at=done, finished_at=done, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 288 | events=[MotionEvent(state=outcome.state, at=done, reason=outcome.reason)], | Function or method call | Applies MotionEvent to the configured arguments. | Runs when UnitreeMotionPath.request reaches the expression. | MotionEvent |
| 289 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath.request; effects depend on adjacent lines. | Enclosing construct |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | def physical_facts(self) -&gt; PhysicalFacts: | Function definition | Binds physical_facts with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | physical_facts |
| 292 | if self._physical_facts is None: | Conditional | Checks self._physical_facts is None. | Only the matching branch executes in UnitreeMotionPath.physical_facts. | Branch body |
| 293 | return PhysicalFacts(False, False, "No Unitree hardware adapter bound") | Return | Exits with PhysicalFacts(False, False, 'No Unitree hardware adapter bound'). | Control and any result return to the caller. | Caller |
| 294 | return self._physical_facts() | Return | Exits with self._physical_facts(). | Control and any result return to the caller. | Caller |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | def _dispatch_physical(self, action: R1Action, request_id: Optional[str]) -&gt; MotionRequestRecord: | Function definition | Binds _dispatch_physical with arguments self, action: R1Action, request_id: Optional[str] . | Defines the callable during module or class initialization; body runs on invocation. | _dispatch_physical |
| 297 | """Reached only when the policy allows it (never in production): the adapter's own gate decides next.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 298 | if self._physical_dispatch is None: | Conditional | Checks self._physical_dispatch is None. | Only the matching branch executes in UnitreeMotionPath._dispatch_physical. | Branch body |
| 299 | raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, PHYSICAL_DETAIL, robot_id=self.robot_id, | Exception | Raises R1MotionRefused(ErrorCode.COMMAND_DISABLED, PHYSICAL_DETAIL, robot_id=self.robot_id, details={'reason': 'physical_execution_disabled'}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 300 | details={"reason": "physical_execution_disabled"}) | Statement / continuation | Contributes details={"reason": "physical_execution_disabled"}) to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._dispatch_physical; effects depend on adjacent lines. | Enclosing construct |
| 301 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._dispatch_physical; effects depend on adjacent lines. | Enclosing construct |
| 302 | self._physical_dispatch(action.command, **dict(action.kwargs)) | Function or method call | Applies self._physical_dispatch to action.command. | Runs when UnitreeMotionPath._dispatch_physical reaches the expression. | self._physical_dispatch |
| 303 | except PermissionError as exc: | Statement / continuation | Contributes except PermissionError as exc: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._dispatch_physical; effects depend on adjacent lines. | Enclosing construct |
| 304 | raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, str(exc), robot_id=self.robot_id, | Exception | Raises R1MotionRefused(ErrorCode.COMMAND_DISABLED, str(exc), robot_id=self.robot_id, details={'reason': 'commands_disabled'}). | Unwinds until a compatible handler catches it. | Exception handlers |
| 305 | details={"reason": "commands_disabled"}) from exc | Statement / continuation | Contributes details={"reason": "commands_disabled"}) from exc to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._dispatch_physical; effects depend on adjacent lines. | Enclosing construct |
| 306 | except Exception as exc:  # noqa: BLE001 - e.g. no interface configured: nothing was sent | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - e.g. no interface configured: nothing was sent to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._dispatch_physical; effects depend on adjacent lines. | Enclosing construct |
| 307 | raise R1MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, f"Unitree R1 runtime unavailable ({type(exc).__name__})", | Exception | Raises R1MotionRefused(ErrorCode.RUNTIME_UNAVAILABLE, f'Unitree R1 runtime unavailable ({type(exc).__name__})', robot_id=self.robot_id, details={'reaso…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 308 | robot_id=self.robot_id, details={"reason": "runtime_unavailable"}) from exc | Statement / continuation | Contributes robot_id=self.robot_id, details={"reason": "runtime_unavailable"}) from exc to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._dispatch_physical; effects depend on adjacent lines. | Enclosing construct |
| 309 | raise R1MotionRefused(ErrorCode.COMMAND_DISABLED, "Unexpected physical dispatch result", robot_id=self.robot_id, | Exception | Raises R1MotionRefused(ErrorCode.COMMAND_DISABLED, 'Unexpected physical dispatch result', robot_id=self.robot_id, details={'reason': 'physical_executio…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 310 | details={"reason": "physical_execution_disabled"}) | Statement / continuation | Contributes details={"reason": "physical_execution_disabled"}) to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._dispatch_physical; effects depend on adjacent lines. | Enclosing construct |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | def _store(self, fields: dict[str, Any]) -&gt; MotionRequestRecord: | Function definition | Binds _store with arguments self, fields: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _store |
| 313 | self._seq += 1 | Assignment / annotation | Updates self._seq from 1. | Evaluated in UnitreeMotionPath._store; state changes may affect later calls. | self._seq |
| 314 | record = MotionRequestRecord(seq=self._seq, **fields) | Assignment / annotation | Updates record from MotionRequestRecord(seq=self._seq, **fields). | Evaluated in UnitreeMotionPath._store; state changes may affect later calls. | record |
| 315 | if self._logs is not None: | Conditional | Checks self._logs is not None. | Only the matching branch executes in UnitreeMotionPath._store. | Branch body |
| 316 | self._logs.add( | Function or method call | Applies self._logs.add to Severity.INFO if record.state in (MotionState.VALIDATED, MotionState.ACKNOWLEDGED) else Severity.WARN, 'motions', f'{self.robot_id} {record.mode…. | Runs when UnitreeMotionPath._store reaches the expression. | self._logs.add |
| 317 | Severity.INFO if record.state in (MotionState.VALIDATED, MotionState.ACKNOWLEDGED) else Severity.WARN, | Statement / continuation | Contributes Severity.INFO if record.state in (MotionState.VALIDATED, MotionState.ACKNOWLEDGED) else Severity.WARN, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._store; effects depend on adjacent lines. | Enclosing construct |
| 318 | "motions", | Statement / continuation | Contributes "motions", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._store; effects depend on adjacent lines. | Enclosing construct |
| 319 | f"{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.value}", | Statement / continuation | Contributes f"{self.robot_id} {record.mode.value} {record.label} ({record.request_id}): {record.state.value}", to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._store; effects depend on adjacent lines. | Enclosing construct |
| 320 | robot_id=self.robot_id, category="motion", code=f"motion_{record.state.value.lower()}", request_id=record.request_id, | Function or method call | Applies record.state.value.lower to the configured arguments. | Runs when UnitreeMotionPath._store reaches the expression. | record.state.value.lower |
| 321 | execution_mode=record.mode.value, details={"action_id": record.action_id, "backend": record.backend, "physical": record.physical}, | Statement / continuation | Contributes execution_mode=record.mode.value, details={"action_id": record.action_id, "backend": record.backend, "physical": record.physical}, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeMotionPath._store; effects depend on adjacent lines. | Enclosing construct |
| 322 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | self._records[record.request_id or f"#{record.seq}"] = record | Assignment / annotation | Updates self._records[record.request_id or f'#{record.seq}'] from record. | Evaluated in UnitreeMotionPath._store; state changes may affect later calls. | self._records[record.request_id or f'#{record.seq}'] |
| 324 | while len(self._records) &gt; self._history: | Conditional loop | Repeats while len(self._records) &gt; self._history is true. | Runs until the guard changes or control exits. | Loop body |
| 325 | self._records.popitem(last=False) | Function or method call | Applies self._records.popitem to the configured arguments. | Runs when UnitreeMotionPath._store reaches the expression. | self._records.popitem |
| 326 | return record | Return | Exits with record. | Control and any result return to the caller. | Caller |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | # ---- reads ------------------------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | def get(self, request_id: str) -&gt; Optional[MotionRequestRecord]: | Function definition | Binds get with arguments self, request_id: str . | Defines the callable during module or class initialization; body runs on invocation. | get |
| 331 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 332 | return self._records.get(request_id) | Return | Exits with self._records.get(request_id). | Control and any result return to the caller. | Caller |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | def log(self, limit: int = 50) -&gt; list[MotionRequestRecord]: | Function definition | Binds log with arguments self, limit: int=50 . | Defines the callable during module or class initialization; body runs on invocation. | log |
| 335 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 336 | return list(self._records.values())[-limit:][::-1] | Return | Exits with list(self._records.values())[-limit:][::-1]. | Control and any result return to the caller. | Caller |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | def reported_actions(self) -&gt; Optional[ReportedActions]: | Function definition | Binds reported_actions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | reported_actions |
| 339 | return None  # the R1 reports no action activity to the dashboard | Return | Exits with None. | Control and any result return to the caller. | Caller |

<a id="f-283b9e3d572616"></a>

#### 10.335 Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py

- Package and format — · python · dashboard Python service. 134 lines.
- Role Unitree R1 runtime configuration and factory (Stage 09, gap G1)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/booster_t2/evidence.py](part_038.md#f-e2d5c755ffb7b5), [Booster_T2/dashboard/backend/app/robots/unitree_r1/__init__.py](#f-6e07a18bb748c7), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/config.py](#f-981096676fe3e9), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](#f-1899c265c24887), [Booster_T2/dashboard/backend/app/services/command_policy.py](part_041.md#f-57b5b05689db41), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/tests/test_command_policy.py](part_045.md#f-452104616232c8), [Booster_T2/dashboard/backend/tests/test_config_persistence.py](part_046.md#f-c26eda95aa8bf3), [Booster_T2/dashboard/backend/tests/test_dual_robot_mock.py](part_046.md#f-2204ad9ee78e70), [Booster_T2/dashboard/backend/tests/test_logs.py](part_046.md#f-d25f2cec02585e), [Booster_T2/dashboard/backend/tests/test_motion_lifecycle_recovery.py](part_047.md#f-56fb1e356327f3), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_unitree_r1_adapter.py](part_049.md#f-51439be2348cd7), [Booster_T2/dashboard/backend/tests/unitree_sim_driver.py](part_049.md#f-a59a030a5af76c).
- Definitions UnitreeRuntimeUnavailable L49, _env_bool L53, UnitreeR1RuntimeConfig L58, load_r1_robot_class L95, UnitreeR1RuntimeFactory L103, from_env L67, source_dir L78, unavailable_reason L81, describe L87, __init__ L112, config L120, __call__ L123.

**Original source with line numbers**

```python
    1  """Unitree R1 runtime configuration and factory (Stage 09, gap G1).
    2  
    3  The one place where the dashboard constructs the existing ``R1Robot``
    4  (``~/robot_project/unitree_r1/src/unitree_r1/robot.py``). Verified contract:
    5  
    6      R1Robot(network_interface, enable_commands=False, initialize_dds=True, audit_enabled=True)
    7  
    8  * ``network_interface`` is required. The Unitree project has no config file
    9    or environment variable for it (its CLI takes ``--interface <name>``), so
   10    the dashboard reads it from ``DASHBOARD_UNITREE_R1_INTERFACE``. Unset means
   11    the runtime is unavailable; it is never guessed and no placeholder is used.
   12  * ``initialize_dds=True`` makes the constructor call the process-global
   13    ``ChannelFactoryInitialize(0, interface)``. The Unitree CLI makes that an
   14    explicit opt-in (``--initialize-dds``); the dashboard does the same with
   15    ``DASHBOARD_UNITREE_R1_INITIALIZE_DDS`` (default false). Setting it declares
   16    that this backend process owns DDS for that interface.
   17  * ``enable_commands`` comes from the adapter (false in the registry); no
   18    environment variable can enable Unitree commands.
   19  * Constructing ``R1Robot`` always writes a ``SESSION_CREATED`` audit record
   20    under the Unitree project's ``logs/``.
   21  * The workspace follows the Unitree convention ``UNITREE_R1_ROOT``
   22    (``config/unitree_r1_env.sh``), default ``~/robot_project/unitree_r1``.
   23  
   24  Importing this module imports nothing from the Unitree project or its SDK
   25  (only the dashboard's common ``app.robots.paths``).
   26  ``R1Robot`` (and with it ``unitree_sdk2py``) is imported only when a runtime
   27  is actually built.
   28  """
   29  
   30  from __future__ import annotations
   31  
   32  import os
   33  import sys
   34  from collections.abc import Mapping
   35  from dataclasses import dataclass
   36  from importlib import import_module
   37  from pathlib import Path
   38  from typing import Any, Callable, Optional
   39  
   40  from app.robots.paths import RuntimeUnavailable
   41  
   42  INTERFACE_ENV = "DASHBOARD_UNITREE_R1_INTERFACE"
   43  INITIALIZE_DDS_ENV = "DASHBOARD_UNITREE_R1_INITIALIZE_DDS"
   44  WORKSPACE_ENV = "UNITREE_R1_ROOT"
   45  
   46  DEFAULT_WORKSPACE = Path.home() / "robot_project" / "unitree_r1"
   47  
   48  
   49  class UnitreeRuntimeUnavailable(RuntimeUnavailable):
   50      """The R1 runtime cannot be built here (e.g. no network interface configured)."""
   51  
   52  
   53  def _env_bool(environ: Mapping[str, str], name: str) -> bool:
   54      return environ.get(name, "").strip().lower() in {"1", "true", "yes", "on"}
   55  
   56  
   57  @dataclass(frozen=True)
   58  class UnitreeR1RuntimeConfig:
   59      workspace: Path = DEFAULT_WORKSPACE
   60      # Network interface connected to the R1 (e.g. an Ethernet NIC); None = not configured.
   61      network_interface: Optional[str] = None
   62      # Whether this process initializes DDS (ChannelFactoryInitialize) for that interface.
   63      initialize_dds: bool = False
   64      audit_enabled: bool = True
   65  
   66      @classmethod
   67      def from_env(cls, environ: Mapping[str, str] | None = None) -> "UnitreeR1RuntimeConfig":
   68          environ = os.environ if environ is None else environ
   69          interface = environ.get(INTERFACE_ENV, "").strip() or None
   70          workspace = environ.get(WORKSPACE_ENV, "").strip()
   71          return cls(
   72              workspace=Path(workspace).expanduser() if workspace else DEFAULT_WORKSPACE,
   73              network_interface=interface,
   74              initialize_dds=_env_bool(environ, INITIALIZE_DDS_ENV),
   75          )
   76  
   77      @property
   78      def source_dir(self) -> Path:
   79          return self.workspace / "src"
   80  
   81      def unavailable_reason(self) -> Optional[str]:
   82          """Why a runtime cannot be built with this config, or None."""
   83          if not self.network_interface:
   84              return f"no network interface configured ({INTERFACE_ENV})"
   85          return None
   86  
   87      def describe(self) -> str:
   88          reason = self.unavailable_reason()
   89          if reason:
   90              return reason
   91          dds = "DDS owned by this process" if self.initialize_dds else "DDS not initialized by this process"
   92          return f"interface {self.network_interface}, {dds}"
   93  
   94  
   95  def load_r1_robot_class(config: UnitreeR1RuntimeConfig) -> type:
   96      """Import the existing ``R1Robot`` (and with it the Unitree SDK) lazily."""
   97      source = str(config.source_dir)
   98      if source not in sys.path:
   99          sys.path.insert(0, source)
  100      return getattr(import_module("unitree_r1.robot"), "R1Robot")
  101  
  102  
  103  class UnitreeR1RuntimeFactory:
  104      """Builds the existing ``R1Robot`` with its real constructor signature.
  105  
  106      ``config`` None reads the environment at each call, so metadata answers
  107      reflect the current configuration without building anything.
  108      ``robot_class_loader`` is injectable for tests; the tests validate the
  109      keywords used here against the real ``R1Robot`` signature.
  110      """
  111  
  112      def __init__(
  113          self,
  114          config: UnitreeR1RuntimeConfig | None = None,
  115          robot_class_loader: Callable[[UnitreeR1RuntimeConfig], type] = load_r1_robot_class,
  116      ) -> None:
  117          self._config = config
  118          self._loader = robot_class_loader
  119  
  120      def config(self) -> UnitreeR1RuntimeConfig:
  121          return self._config if self._config is not None else UnitreeR1RuntimeConfig.from_env()
  122  
  123      def __call__(self, *, enable_commands: bool) -> Any:
  124          config = self.config()
  125          reason = config.unavailable_reason()
  126          if reason is not None:
  127              raise UnitreeRuntimeUnavailable(f"Unitree R1 runtime unavailable: {reason}")
  128          robot_class = self._loader(config)
  129          return robot_class(
  130              network_interface=config.network_interface,
  131              enable_commands=bool(enable_commands),
  132              initialize_dds=config.initialize_dds,
  133              audit_enabled=config.audit_enabled,
  134          )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 runtime configuration and factory (Stage 09, gap G1). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The one place where the dashboard constructs the existing ``R1Robot`` | Statement / continuation | Contributes The one place where the dashboard constructs the existing ``R1Robot`` to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | (``~/robot_project/unitree_r1/src/unitree_r1/robot.py``). Verified contract: | Statement / continuation | Contributes (``~/robot_project/unitree_r1/src/unitree_r1/robot.py``). Verified contract: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | R1Robot(network_interface, enable_commands=False, initialize_dds=True, audit_enabled=True) | Statement / continuation | Contributes R1Robot(network_interface, enable_commands=False, initialize_dds=True, audit_enabled=True) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | * ``network_interface`` is required. The Unitree project has no config file | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | or environment variable for it (its CLI takes ``--interface &lt;name&gt;``), so | Statement / continuation | Contributes or environment variable for it (its CLI takes ``--interface &lt;name&gt;``), so to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | the dashboard reads it from ``DASHBOARD_UNITREE_R1_INTERFACE``. Unset means | Statement / continuation | Contributes the dashboard reads it from ``DASHBOARD_UNITREE_R1_INTERFACE``. Unset means to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | the runtime is unavailable; it is never guessed and no placeholder is used. | Statement / continuation | Contributes the runtime is unavailable; it is never guessed and no placeholder is used. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | * ``initialize_dds=True`` makes the constructor call the process-global | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | ``ChannelFactoryInitialize(0, interface)``. The Unitree CLI makes that an | Statement / continuation | Contributes ``ChannelFactoryInitialize(0, interface)``. The Unitree CLI makes that an to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | explicit opt-in (``--initialize-dds``); the dashboard does the same with | Statement / continuation | Contributes explicit opt-in (``--initialize-dds``); the dashboard does the same with to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ``DASHBOARD_UNITREE_R1_INITIALIZE_DDS`` (default false). Setting it declares | Statement / continuation | Contributes ``DASHBOARD_UNITREE_R1_INITIALIZE_DDS`` (default false). Setting it declares to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | that this backend process owns DDS for that interface. | Statement / continuation | Contributes that this backend process owns DDS for that interface. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | * ``enable_commands`` comes from the adapter (false in the registry); no | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | environment variable can enable Unitree commands. | Statement / continuation | Contributes environment variable can enable Unitree commands. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | * Constructing ``R1Robot`` always writes a ``SESSION_CREATED`` audit record | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | under the Unitree project's ``logs/``. | Statement / continuation | Contributes under the Unitree project's ``logs/``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | * The workspace follows the Unitree convention ``UNITREE_R1_ROOT`` | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | (``config/unitree_r1_env.sh``), default ``~/robot_project/unitree_r1``. | Statement / continuation | Contributes (``config/unitree_r1_env.sh``), default ``~/robot_project/unitree_r1``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | Importing this module imports nothing from the Unitree project or its SDK | Statement / continuation | Contributes Importing this module imports nothing from the Unitree project or its SDK to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | (only the dashboard's common ``app.robots.paths``). | Statement / continuation | Contributes (only the dashboard's common ``app.robots.paths``). to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ``R1Robot`` (and with it ``unitree_sdk2py``) is imported only when a runtime | Statement / continuation | Contributes ``R1Robot`` (and with it ``unitree_sdk2py``) is imported only when a runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | is actually built. | Statement / continuation | Contributes is actually built. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 33 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 | from collections.abc import Mapping | Python import | from collections.abc import Mapping | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 35 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | from importlib import import_module | Python import | from importlib import import_module | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from typing import Any, Callable, Optional | Python import | from typing import Any, Callable, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | from app.robots.paths import RuntimeUnavailable | Python import | from app.robots.paths import RuntimeUnavailable | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | INTERFACE_ENV = "DASHBOARD_UNITREE_R1_INTERFACE" | Assignment / annotation | Updates INTERFACE_ENV from 'DASHBOARD_UNITREE_R1_INTERFACE'. | Evaluated in module / file scope; state changes may affect later calls. | INTERFACE_ENV |
| 43 | INITIALIZE_DDS_ENV = "DASHBOARD_UNITREE_R1_INITIALIZE_DDS" | Assignment / annotation | Updates INITIALIZE_DDS_ENV from 'DASHBOARD_UNITREE_R1_INITIALIZE_DDS'. | Evaluated in module / file scope; state changes may affect later calls. | INITIALIZE_DDS_ENV |
| 44 | WORKSPACE_ENV = "UNITREE_R1_ROOT" | Assignment / annotation | Updates WORKSPACE_ENV from 'UNITREE_R1_ROOT'. | Evaluated in module / file scope; state changes may affect later calls. | WORKSPACE_ENV |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | DEFAULT_WORKSPACE = Path.home() / "robot_project" / "unitree_r1" | Assignment / annotation | Updates DEFAULT_WORKSPACE from Path.home() / 'robot_project' / 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | DEFAULT_WORKSPACE |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | class UnitreeRuntimeUnavailable(RuntimeUnavailable): | Class definition | Binds UnitreeRuntimeUnavailable with bases RuntimeUnavailable. | Class body is evaluated when the definition is reached. | UnitreeRuntimeUnavailable |
| 50 | """The R1 runtime cannot be built here (e.g. no network interface configured).""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | def _env_bool(environ: Mapping[str, str], name: str) -&gt; bool: | Function definition | Binds _env_bool with arguments environ: Mapping[str, str], name: str . | Defines the callable during module or class initialization; body runs on invocation. | _env_bool |
| 54 | return environ.get(name, "").strip().lower() in {"1", "true", "yes", "on"} | Return | Exits with environ.get(name, '').strip().lower() in {'1', 'true', 'yes', 'on'}. | Control and any result return to the caller. | Caller |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 58 | class UnitreeR1RuntimeConfig: | Class definition | Binds UnitreeR1RuntimeConfig with bases object. | Class body is evaluated when the definition is reached. | UnitreeR1RuntimeConfig |
| 59 | workspace: Path = DEFAULT_WORKSPACE | Assignment / annotation | Updates workspace from DEFAULT_WORKSPACE. | Evaluated in UnitreeR1RuntimeConfig; state changes may affect later calls. | workspace |
| 60 | # Network interface connected to the R1 (e.g. an Ethernet NIC); None = not configured. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | network_interface: Optional[str] = None | Assignment / annotation | Updates network_interface from None. | Evaluated in UnitreeR1RuntimeConfig; state changes may affect later calls. | network_interface |
| 62 | # Whether this process initializes DDS (ChannelFactoryInitialize) for that interface. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | initialize_dds: bool = False | Assignment / annotation | Updates initialize_dds from False. | Evaluated in UnitreeR1RuntimeConfig; state changes may affect later calls. | initialize_dds |
| 64 | audit_enabled: bool = True | Assignment / annotation | Updates audit_enabled from True. | Evaluated in UnitreeR1RuntimeConfig; state changes may affect later calls. | audit_enabled |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | @classmethod | Statement / continuation | Contributes @classmethod to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeConfig; effects depend on adjacent lines. | Enclosing construct |
| 67 | def from_env(cls, environ: Mapping[str, str] \| None = None) -&gt; "UnitreeR1RuntimeConfig": | Function definition | Binds from_env with arguments cls, environ: Mapping[str, str] \| None=None . | Defines the callable during module or class initialization; body runs on invocation. | from_env |
| 68 | environ = os.environ if environ is None else environ | Assignment / annotation | Updates environ from os.environ if environ is None else environ. | Evaluated in UnitreeR1RuntimeConfig.from_env; state changes may affect later calls. | environ |
| 69 | interface = environ.get(INTERFACE_ENV, "").strip() or None | Assignment / annotation | Updates interface from environ.get(INTERFACE_ENV, '').strip() or None. | Evaluated in UnitreeR1RuntimeConfig.from_env; state changes may affect later calls. | interface |
| 70 | workspace = environ.get(WORKSPACE_ENV, "").strip() | Assignment / annotation | Updates workspace from environ.get(WORKSPACE_ENV, '').strip(). | Evaluated in UnitreeR1RuntimeConfig.from_env; state changes may affect later calls. | workspace |
| 71 | return cls( | Return | Exits with cls(workspace=Path(workspace).expanduser() if workspace else DEFAULT_WORKSPACE, network_interface=interface, initialize_dds=_env_bool(environ, I…. | Control and any result return to the caller. | Caller |
| 72 | workspace=Path(workspace).expanduser() if workspace else DEFAULT_WORKSPACE, | Function or method call | Applies Path(workspace).expanduser to the configured arguments. | Runs when UnitreeR1RuntimeConfig.from_env reaches the expression. | Path(workspace).expanduser |
| 73 | network_interface=interface, | Statement / continuation | Contributes network_interface=interface, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeConfig.from_env; effects depend on adjacent lines. | Enclosing construct |
| 74 | initialize_dds=_env_bool(environ, INITIALIZE_DDS_ENV), | Function or method call | Applies _env_bool to environ, INITIALIZE_DDS_ENV. | Runs when UnitreeR1RuntimeConfig.from_env reaches the expression. | _env_bool |
| 75 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeConfig; effects depend on adjacent lines. | Enclosing construct |
| 78 | def source_dir(self) -&gt; Path: | Function definition | Binds source_dir with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | source_dir |
| 79 | return self.workspace / "src" | Return | Exits with self.workspace / 'src'. | Control and any result return to the caller. | Caller |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def unavailable_reason(self) -&gt; Optional[str]: | Function definition | Binds unavailable_reason with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | unavailable_reason |
| 82 | """Why a runtime cannot be built with this config, or None.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 83 | if not self.network_interface: | Conditional | Checks not self.network_interface. | Only the matching branch executes in UnitreeR1RuntimeConfig.unavailable_reason. | Branch body |
| 84 | return f"no network interface configured ({INTERFACE_ENV})" | Return | Exits with f'no network interface configured ({INTERFACE_ENV})'. | Control and any result return to the caller. | Caller |
| 85 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def describe(self) -&gt; str: | Function definition | Binds describe with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | describe |
| 88 | reason = self.unavailable_reason() | Assignment / annotation | Updates reason from self.unavailable_reason(). | Evaluated in UnitreeR1RuntimeConfig.describe; state changes may affect later calls. | reason |
| 89 | if reason: | Conditional | Checks reason. | Only the matching branch executes in UnitreeR1RuntimeConfig.describe. | Branch body |
| 90 | return reason | Return | Exits with reason. | Control and any result return to the caller. | Caller |
| 91 | dds = "DDS owned by this process" if self.initialize_dds else "DDS not initialized by this process" | Assignment / annotation | Updates dds from 'DDS owned by this process' if self.initialize_dds else 'DDS not initialized by this process'. | Evaluated in UnitreeR1RuntimeConfig.describe; state changes may affect later calls. | dds |
| 92 | return f"interface {self.network_interface}, {dds}" | Return | Exits with f'interface {self.network_interface}, {dds}'. | Control and any result return to the caller. | Caller |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | def load_r1_robot_class(config: UnitreeR1RuntimeConfig) -&gt; type: | Function definition | Binds load_r1_robot_class with arguments config: UnitreeR1RuntimeConfig . | Defines the callable during module or class initialization; body runs on invocation. | load_r1_robot_class |
| 96 | """Import the existing ``R1Robot`` (and with it the Unitree SDK) lazily.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 97 | source = str(config.source_dir) | Assignment / annotation | Updates source from str(config.source_dir). | Evaluated in load_r1_robot_class; state changes may affect later calls. | source |
| 98 | if source not in sys.path: | Conditional | Checks source not in sys.path. | Only the matching branch executes in load_r1_robot_class. | Branch body |
| 99 | sys.path.insert(0, source) | Function or method call | Applies sys.path.insert to 0, source. | Runs when load_r1_robot_class reaches the expression. | sys.path.insert |
| 100 | return getattr(import_module("unitree_r1.robot"), "R1Robot") | Return | Exits with getattr(import_module('unitree_r1.robot'), 'R1Robot'). | Control and any result return to the caller. | Caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | class UnitreeR1RuntimeFactory: | Class definition | Binds UnitreeR1RuntimeFactory with bases object. | Class body is evaluated when the definition is reached. | UnitreeR1RuntimeFactory |
| 104 | """Builds the existing ``R1Robot`` with its real constructor signature. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | ``config`` None reads the environment at each call, so metadata answers | Statement / continuation | Contributes ``config`` None reads the environment at each call, so metadata answers to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory; effects depend on adjacent lines. | Enclosing construct |
| 107 | reflect the current configuration without building anything. | Statement / continuation | Contributes reflect the current configuration without building anything. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory; effects depend on adjacent lines. | Enclosing construct |
| 108 | ``robot_class_loader`` is injectable for tests; the tests validate the | Statement / continuation | Contributes ``robot_class_loader`` is injectable for tests; the tests validate the to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory; effects depend on adjacent lines. | Enclosing construct |
| 109 | keywords used here against the real ``R1Robot`` signature. | Statement / continuation | Contributes keywords used here against the real ``R1Robot`` signature. to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory; effects depend on adjacent lines. | Enclosing construct |
| 110 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory; effects depend on adjacent lines. | Enclosing construct |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def __init__( | Function definition | Binds __init__ with arguments self, config: UnitreeR1RuntimeConfig \| None=None, robot_class_loader: Callable[[UnitreeR1RuntimeConfig], type]=load_r1_robot_class . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 113 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory.__init__; effects depend on adjacent lines. | Enclosing construct |
| 114 | config: UnitreeR1RuntimeConfig \| None = None, | Statement / continuation | Contributes config: UnitreeR1RuntimeConfig \| None = None, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory.__init__; effects depend on adjacent lines. | Enclosing construct |
| 115 | robot_class_loader: Callable[[UnitreeR1RuntimeConfig], type] = load_r1_robot_class, | Statement / continuation | Contributes robot_class_loader: Callable[[UnitreeR1RuntimeConfig], type] = load_r1_robot_class, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory.__init__; effects depend on adjacent lines. | Enclosing construct |
| 116 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory.__init__; effects depend on adjacent lines. | Enclosing construct |
| 117 | self._config = config | Assignment / annotation | Updates self._config from config. | Evaluated in UnitreeR1RuntimeFactory.__init__; state changes may affect later calls. | self._config |
| 118 | self._loader = robot_class_loader | Assignment / annotation | Updates self._loader from robot_class_loader. | Evaluated in UnitreeR1RuntimeFactory.__init__; state changes may affect later calls. | self._loader |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | def config(self) -&gt; UnitreeR1RuntimeConfig: | Function definition | Binds config with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | config |
| 121 | return self._config if self._config is not None else UnitreeR1RuntimeConfig.from_env() | Return | Exits with self._config if self._config is not None else UnitreeR1RuntimeConfig.from_env(). | Control and any result return to the caller. | Caller |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | def __call__(self, *, enable_commands: bool) -&gt; Any: | Function definition | Binds __call__ with arguments self, *, enable_commands: bool . | Defines the callable during module or class initialization; body runs on invocation. | __call__ |
| 124 | config = self.config() | Assignment / annotation | Updates config from self.config(). | Evaluated in UnitreeR1RuntimeFactory.__call__; state changes may affect later calls. | config |
| 125 | reason = config.unavailable_reason() | Assignment / annotation | Updates reason from config.unavailable_reason(). | Evaluated in UnitreeR1RuntimeFactory.__call__; state changes may affect later calls. | reason |
| 126 | if reason is not None: | Conditional | Checks reason is not None. | Only the matching branch executes in UnitreeR1RuntimeFactory.__call__. | Branch body |
| 127 | raise UnitreeRuntimeUnavailable(f"Unitree R1 runtime unavailable: {reason}") | Exception | Raises UnitreeRuntimeUnavailable(f'Unitree R1 runtime unavailable: {reason}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 128 | robot_class = self._loader(config) | Assignment / annotation | Updates robot_class from self._loader(config). | Evaluated in UnitreeR1RuntimeFactory.__call__; state changes may affect later calls. | robot_class |
| 129 | return robot_class( | Return | Exits with robot_class(network_interface=config.network_interface, enable_commands=bool(enable_commands), initialize_dds=config.initialize_dds, audit_enabl…. | Control and any result return to the caller. | Caller |
| 130 | network_interface=config.network_interface, | Statement / continuation | Contributes network_interface=config.network_interface, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory.__call__; effects depend on adjacent lines. | Enclosing construct |
| 131 | enable_commands=bool(enable_commands), | Function or method call | Applies bool to enable_commands. | Runs when UnitreeR1RuntimeFactory.__call__ reaches the expression. | bool |
| 132 | initialize_dds=config.initialize_dds, | Statement / continuation | Contributes initialize_dds=config.initialize_dds, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory.__call__; effects depend on adjacent lines. | Enclosing construct |
| 133 | audit_enabled=config.audit_enabled, | Statement / continuation | Contributes audit_enabled=config.audit_enabled, to the surrounding expression, declaration or configuration. | Interpreted in UnitreeR1RuntimeFactory.__call__; effects depend on adjacent lines. | Enclosing construct |
| 134 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1894eefb235391"></a>

#### 10.336 Booster_T2/dashboard/backend/app/robots/unitree_r1/safety.py

- Package and format — · python · dashboard Python service. 42 lines.
- Role Unitree R1 safety-related facts (Stage 24): observation only..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/models/safety.py](part_037.md#f-916c41d8ee1cb6), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/base.py](part_037.md#f-c29793b46133b7), [Booster_T2/dashboard/backend/app/robots/booster_t2/safety.py](part_039.md#f-37663c227f217d), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/services/safety_service.py](part_043.md#f-d24116d4f0fe2a), [Booster_T2/dashboard/backend/tests/test_safety.py](part_048.md#f-974134d5c580eb).
- Definitions unitree_safety_facts L20.

**Original source with line numbers**

```python
    1  """Unitree R1 safety-related facts (Stage 24): observation only.
    2  
    3  The R1 runtime exposes no robot safety report (no fall or fault state). Its
    4  command session (``R1CommandManager.get_status()``) is application state in
    5  this backend: commands enabled, initialized and armed are presented with the
    6  physical prerequisites; here only the requested posture (never physically
    7  confirmed) and the last command error. Read from an already loaded runtime
    8  only; without one everything is UNKNOWN. Never builds or starts anything.
    9  """
   10  
   11  from __future__ import annotations
   12  
   13  from typing import Any, Optional
   14  
   15  from app.models.safety import FactSource, FactStatus, SafetyFact, unknown_fact
   16  
   17  NO_REPORT = "The R1 runtime exposes no robot safety state (no fall or fault report)"
   18  
   19  
   20  def unitree_safety_facts(runtime: Optional[Any]) -> list[SafetyFact]:
   21      reported = unknown_fact("robot_safety_state", "Robot-reported safety state", NO_REPORT)
   22      if runtime is None:
   23          return [reported, unknown_fact("r1_session", "R1 command session", "R1Robot runtime not loaded in this backend process")]
   24      try:
   25          status = dict(runtime.get_command_status())
   26      except Exception as exc:  # noqa: BLE001 - unknown, never assumed fine
   27          return [reported, unknown_fact("r1_session", "R1 command session", f"Status unavailable: {type(exc).__name__}")]
   28      facts = [reported]
   29      posture = status.get("accepted_posture")
   30      facts.append(
   31          SafetyFact(key="r1_posture", label="Requested posture", source=FactSource.RUNTIME, status=FactStatus.INFO,
   32                     value=str(posture), detail="R1CommandManager record: requested, not physically confirmed")
   33          if posture is not None
   34          else unknown_fact("r1_posture", "Requested posture", "Not recorded by the R1 command session")
   35      )
   36      error = status.get("last_error")
   37      facts.append(SafetyFact(
   38          key="r1_last_error", label="Last command error", source=FactSource.RUNTIME,
   39          status=FactStatus.WARNING if error else FactStatus.OK, value=str(error) if error else "none",
   40          detail=f"R1CommandManager: last command {status.get('last_command') or 'none'}",
   41      ))
   42      return facts
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 safety-related facts (Stage 24): observation only. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | The R1 runtime exposes no robot safety report (no fall or fault state). Its | Statement / continuation | Contributes The R1 runtime exposes no robot safety report (no fall or fault state). Its to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | command session (``R1CommandManager.get_status()``) is application state in | Statement / continuation | Contributes command session (``R1CommandManager.get_status()``) is application state in to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | this backend: commands enabled, initialized and armed are presented with the | Statement / continuation | Contributes this backend: commands enabled, initialized and armed are presented with the to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | physical prerequisites; here only the requested posture (never physically | Statement / continuation | Contributes physical prerequisites; here only the requested posture (never physically to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | confirmed) and the last command error. Read from an already loaded runtime | Statement / continuation | Contributes confirmed) and the last command error. Read from an already loaded runtime to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | only; without one everything is UNKNOWN. Never builds or starts anything. | Statement / continuation | Contributes only; without one everything is UNKNOWN. Never builds or starts anything. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from app.models.safety import FactSource, FactStatus, SafetyFact, unknown_fact | Python import | from app.models.safety import FactSource, FactStatus, SafetyFact, unknown_fact | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | NO_REPORT = "The R1 runtime exposes no robot safety state (no fall or fault report)" | Assignment / annotation | Updates NO_REPORT from 'The R1 runtime exposes no robot safety state (no fall or fault report)'. | Evaluated in module / file scope; state changes may affect later calls. | NO_REPORT |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | def unitree_safety_facts(runtime: Optional[Any]) -&gt; list[SafetyFact]: | Function definition | Binds unitree_safety_facts with arguments runtime: Optional[Any] . | Defines the callable during module or class initialization; body runs on invocation. | unitree_safety_facts |
| 21 | reported = unknown_fact("robot_safety_state", "Robot-reported safety state", NO_REPORT) | Assignment / annotation | Updates reported from unknown_fact('robot_safety_state', 'Robot-reported safety state', NO_REPORT). | Evaluated in unitree_safety_facts; state changes may affect later calls. | reported |
| 22 | if runtime is None: | Conditional | Checks runtime is None. | Only the matching branch executes in unitree_safety_facts. | Branch body |
| 23 | return [reported, unknown_fact("r1_session", "R1 command session", "R1Robot runtime not loaded in this backend process")] | Return | Exits with [reported, unknown_fact('r1_session', 'R1 command session', 'R1Robot runtime not loaded in this backend process')]. | Control and any result return to the caller. | Caller |
| 24 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in unitree_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 25 | status = dict(runtime.get_command_status()) | Assignment / annotation | Updates status from dict(runtime.get_command_status()). | Evaluated in unitree_safety_facts; state changes may affect later calls. | status |
| 26 | except Exception as exc:  # noqa: BLE001 - unknown, never assumed fine | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - unknown, never assumed fine to the surrounding expression, declaration or configuration. | Interpreted in unitree_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 27 | return [reported, unknown_fact("r1_session", "R1 command session", f"Status unavailable: {type(exc).__name__}")] | Return | Exits with [reported, unknown_fact('r1_session', 'R1 command session', f'Status unavailable: {type(exc).__name__}')]. | Control and any result return to the caller. | Caller |
| 28 | facts = [reported] | Assignment / annotation | Updates facts from [reported]. | Evaluated in unitree_safety_facts; state changes may affect later calls. | facts |
| 29 | posture = status.get("accepted_posture") | Assignment / annotation | Updates posture from status.get('accepted_posture'). | Evaluated in unitree_safety_facts; state changes may affect later calls. | posture |
| 30 | facts.append( | Function or method call | Applies facts.append to SafetyFact(key='r1_posture', label='Requested posture', source=FactSource.RUNTIME, status=FactStatus.INFO, value=str(posture), detail='R1Command…. | Runs when unitree_safety_facts reaches the expression. | facts.append |
| 31 | SafetyFact(key="r1_posture", label="Requested posture", source=FactSource.RUNTIME, status=FactStatus.INFO, | Function or method call | Applies SafetyFact to the configured arguments. | Runs when unitree_safety_facts reaches the expression. | SafetyFact |
| 32 | value=str(posture), detail="R1CommandManager record: requested, not physically confirmed") | Function or method call | Applies str to posture. | Runs when unitree_safety_facts reaches the expression. | str |
| 33 | if posture is not None | Statement / continuation | Contributes if posture is not None to the surrounding expression, declaration or configuration. | Interpreted in unitree_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 34 | else unknown_fact("r1_posture", "Requested posture", "Not recorded by the R1 command session") | Function or method call | Applies unknown_fact to 'r1_posture', 'Requested posture', 'Not recorded by the R1 command session'. | Runs when unitree_safety_facts reaches the expression. | unknown_fact |
| 35 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | error = status.get("last_error") | Assignment / annotation | Updates error from status.get('last_error'). | Evaluated in unitree_safety_facts; state changes may affect later calls. | error |
| 37 | facts.append(SafetyFact( | Function or method call | Applies facts.append to SafetyFact(key='r1_last_error', label='Last command error', source=FactSource.RUNTIME, status=FactStatus.WARNING if error else FactStatus.OK, va…. | Runs when unitree_safety_facts reaches the expression. | facts.append |
| 38 | key="r1_last_error", label="Last command error", source=FactSource.RUNTIME, | Statement / continuation | Contributes key="r1_last_error", label="Last command error", source=FactSource.RUNTIME, to the surrounding expression, declaration or configuration. | Interpreted in unitree_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 39 | status=FactStatus.WARNING if error else FactStatus.OK, value=str(error) if error else "none", | Function or method call | Applies str to error. | Runs when unitree_safety_facts reaches the expression. | str |
| 40 | detail=f"R1CommandManager: last command {status.get('last_command') or 'none'}", | Function or method call | Applies status.get to 'last_command'. | Runs when unitree_safety_facts reaches the expression. | status.get |
| 41 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in unitree_safety_facts; effects depend on adjacent lines. | Enclosing construct |
| 42 | return facts | Return | Exits with facts. | Control and any result return to the caller. | Caller |

<a id="f-4a2ee28d983b28"></a>

#### 10.337 Booster_T2/dashboard/backend/app/robots/unitree_r1/sensors.py

- Package and format — · python · dashboard Python service. 219 lines.
- Role Unitree R1 sensors in the common model (Stage 23)..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/api/robots.py](part_035.md#f-755d6646a3f62f), [Booster_T2/dashboard/backend/app/api/status.py](part_035.md#f-645f324708635c), [Booster_T2/dashboard/backend/app/models/robots.py](part_036.md#f-7b82d3f2e3b9d7), [Booster_T2/dashboard/backend/app/models/sensors.py](part_037.md#f-e08d624cba2869), [Booster_T2/dashboard/backend/app/models/status.py](part_037.md#f-fef84de63937ce), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/sensors.py](#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](#f-1899c265c24887).
- Referenced by [Booster_T2/dashboard/backend/app/api/robot_scoped.py](part_035.md#f-cd80e422e4207d), [Booster_T2/dashboard/backend/app/robots/booster_t2/sensors.py](part_039.md#f-a1665fa4cc1ec5), [Booster_T2/dashboard/backend/app/robots/sensors.py](#f-2df10425849fde), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/services/sensor_service.py](part_043.md#f-f7dfd55466d734), [Booster_T2/dashboard/backend/tests/navigation_fakes.py](part_044.md#f-dd57a990f78659), [Booster_T2/dashboard/backend/tests/perception_fixtures.py](part_044.md#f-6e3bcb554f7a39), [Booster_T2/dashboard/backend/tests/test_manipulation.py](part_046.md#f-3397704567db60), [Booster_T2/dashboard/backend/tests/test_navigation.py](part_047.md#f-8dc92f328d5e2c), [Booster_T2/dashboard/backend/tests/test_perception.py](part_047.md#f-132b66a7112316), [Booster_T2/dashboard/backend/tests/test_sensors.py](part_049.md#f-d3c53d9f188575), [Booster_T2/dashboard/backend/tests/test_sensors_complete.py](part_049.md#f-35c243341a7fc0).
- Definitions _temperature L69, _joint L77, _reason L97, _without_reader L105, unitree_sensor_snapshot L119.

**Original source with line numbers**

```python
    1  """Unitree R1 sensors in the common model (Stage 23).
    2  
    3  Source: the R1 runtime's own state reader (``R1Robot`` → ``R1StateReader``,
    4  ``~/robot_project/unitree_r1``), read from an ALREADY loaded runtime whose
    5  state reader is already started:
    6  
    7      get_stream_health()   rt/lowstate, rt/secondary_imu: count, status, age, timeout, rate
    8      get_joint_states()    26 joints from config/r1_joint_mapping.json: q, dq, tau_est, temperature[2]
    9      get_imu_state()       rt/secondary_imu: quaternion (w, x, y, z), gyroscope, accelerometer, rpy
   10      get_diagnostics()     joint decoder status
   11  
   12  Nothing here builds ``R1Robot``, starts the state reader, initializes DDS or
   13  imports the Unitree SDK: without a running reader the groups are UNAVAILABLE
   14  with the reason. Freshness is the runtime's own stream health (Stage 11
   15  ``stream_freshness``). The R1 runtime reads no battery, odometry, contact,
   16  compute, camera, depth, LiDAR or audio data: those are NOT_REPORTED.
   17  
   18  Real R1 observations (values, rates, temperature semantics) are
   19  ``[IMPLEMENTED — TEST LATER]``.
   20  """
   21  
   22  from __future__ import annotations
   23  
   24  from typing import Any, Optional
   25  
   26  from app.models.robots import CapabilitySupport
   27  from app.models.sensors import (
   28      ImuValues,
   29      JointReading,
   30      JointValues,
   31      NetworkValues,
   32      Orientation,
   33      Quaternion,
   34      SensorOrigin,
   35      SensorSnapshot,
   36      SensorSource,
   37      SensorState,
   38      TemperatureReading,
   39      TemperatureValues,
   40      Vector3,
   41  )
   42  from app.models.status import Freshness
   43  from app.robots.sensors import component, group, not_reported, number, snapshot, state_from
   44  from app.robots.unitree_r1.lifecycle import stream_freshness
   45  
   46  UNITREE_R1_ID = "unitree_r1"
   47  
   48  STREAMS = {"lowstate": "rt/lowstate", "secondary_imu": "rt/secondary_imu"}
   49  LIVE_GROUPS = ("joints", "imu", "temperatures", "network")
   50  
   51  NOT_REPORTED = {
   52      "battery": "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)",
   53      "compute": "The R1 runtime reads no compute state",
   54      "odometry": "The R1 runtime reads no odometry",
   55      "contact": "The R1 runtime reads no contact or pressure sensors",
   56      "cameras": "The R1 runtime has no camera source",
   57      "depth": "The R1 runtime has no depth source",
   58      "lidar": "The R1 runtime has no LiDAR source",
   59      "audio": "The R1 runtime has no audio source",
   60  }
   61  
   62  NOT_LOADED = (
   63      "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the "
   64      "R1 runtime and DDS (G48)"
   65  )
   66  NOT_STARTED = "R1 state reader not started in this backend process: no robot data"
   67  
   68  
   69  def _temperature(raw: Any) -> Optional[float]:
   70      """unitree_hg MotorState.temperature is two values; the common reading is the higher one."""
   71      if isinstance(raw, (list, tuple)):
   72          values = [v for v in (number(x) for x in raw) if v is not None]
   73          return max(values) if values else None
   74      return number(raw)
   75  
   76  
   77  def _joint(item: dict[str, Any]) -> JointReading:
   78      reported = item.get("available") is True
   79      index = item.get("logical_index")
   80      raw_temperature = item.get("temperature")
   81      return JointReading(
   82          name=str(item.get("name") or f"joint {index}"),
   83          index=index if isinstance(index, int) else None,
   84          reported=reported,
   85          position=number(item.get("q")) if reported else None,
   86          velocity=number(item.get("dq")) if reported else None,
   87          effort=number(item.get("tau_est")) if reported else None,
   88          temperature_c=_temperature(raw_temperature) if reported else None,
   89          extensions={
   90              "idl_index": item.get("idl_index"),
   91              "mode": item.get("mode") if reported else None,
   92              "temperature_raw": list(raw_temperature) if reported and isinstance(raw_temperature, (list, tuple)) else None,
   93          },
   94      )
   95  
   96  
   97  def _reason(state: SensorState, name: str, fresh: Freshness) -> str:
   98      if state == SensorState.NO_DATA:
   99          return f"No data on {name} yet"
  100      if state == SensorState.STALE:
  101          return f"{name}: last update {fresh.age_ms} ms ago (stale after {fresh.stale_after_ms} ms)"
  102      return ""
  103  
  104  
  105  def _without_reader(capability: CapabilitySupport, why: str, state: SensorState = SensorState.UNAVAILABLE) -> SensorSnapshot:
  106      return snapshot(
  107          UNITREE_R1_ID,
  108          capability,
  109          SensorOrigin.NONE,
  110          {
  111              **{key: group(key, state, reason=why) for key in LIVE_GROUPS},
  112              **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()},
  113          },
  114          detail=why,
  115          extensions={UNITREE_R1_ID: {"hardware_tested": False, "state_reception": "test_later"}},
  116      )
  117  
  118  
  119  def unitree_sensor_snapshot(runtime: Optional[Any], capability: CapabilitySupport,
  120                              origin: SensorOrigin = SensorOrigin.ROBOT) -> SensorSnapshot:
  121      """The common sensor snapshot from a loaded R1 runtime; ``runtime`` None = not loaded.
  122  
  123      ``origin`` MOCK for the dashboard's simulated R1 (mock mode, ``mock_runtime``).
  124      """
  125      if runtime is None:
  126          return _without_reader(capability, NOT_LOADED)
  127      if not getattr(runtime, "state_started", False):
  128          return _without_reader(capability, NOT_STARTED)
  129      try:
  130          streams = runtime.get_stream_health() or {}
  131          joints_raw = runtime.get_joint_states() or []
  132          imu_raw = runtime.get_imu_state() or {}
  133          decoder = (runtime.get_diagnostics() or {}).get("joint_state") or {}
  134      except Exception as exc:  # noqa: BLE001 - a failing reader is an error, never a reading
  135          return _without_reader(capability, f"R1 state reader failed: {type(exc).__name__}: {exc}", SensorState.ERROR)
  136  
  137      fresh = {key: stream_freshness(streams.get(key) or {}) for key in STREAMS}
  138      low, imu_fresh = fresh["lowstate"], fresh["secondary_imu"]
  139      low_state, imu_state = state_from(low), state_from(imu_fresh)
  140  
  141      joints = [_joint(j) for j in joints_raw if isinstance(j, dict)]
  142      reported = [j for j in joints if j.reported]
  143      if decoder.get("decoder_ok") is False:
  144          joint_state, joint_reason = SensorState.ERROR, f"R1 joint decoder: {decoder.get('decoder_error')}"
  145      elif low_state in (SensorState.LIVE, SensorState.STALE) and not reported:
  146          joint_state, joint_reason = SensorState.NO_DATA, "rt/lowstate carries no mapped joint"
  147      else:
  148          joint_state, joint_reason = low_state, _reason(low_state, STREAMS["lowstate"], low)
  149      expected = decoder.get("expected_joint_count")
  150      joint_values = JointValues(
  151          joints=joints,
  152          layout="R1 (config/r1_joint_mapping.json)",
  153          expected_count=expected if isinstance(expected, int) else len(joints),
  154      ) if reported else None
  155  
  156      readings = [TemperatureReading(name=j.name, celsius=j.temperature_c, kind="motor") for j in reported if j.temperature_c is not None]
  157      temperature_values = None
  158      if readings:
  159          hottest = max(readings, key=lambda r: r.celsius)
  160          temperature_values = TemperatureValues(
  161              readings=readings,
  162              max_c=hottest.celsius,
  163              mean_c=round(sum(r.celsius for r in readings) / len(readings), 2),
  164              hottest=hottest.name,
  165          )
  166      temperature_state = joint_state
  167      if joint_state in (SensorState.LIVE, SensorState.STALE) and temperature_values is None:
  168          temperature_state = SensorState.NO_DATA
  169  
  170      imu_values = None
  171      if imu_raw.get("available") is True:
  172          rpy, quat = imu_raw.get("rpy") or [], imu_raw.get("quaternion") or []
  173          gyro, acc = imu_raw.get("gyroscope") or [], imu_raw.get("accelerometer") or []
  174          imu_values = ImuValues(
  175              orientation=Orientation(roll=component(rpy, 0), pitch=component(rpy, 1), yaw=component(rpy, 2)) if rpy else None,
  176              quaternion=Quaternion(w=component(quat, 0), x=component(quat, 1), y=component(quat, 2), z=component(quat, 3)) if quat else None,
  177              angular_velocity=Vector3(x=component(gyro, 0), y=component(gyro, 1), z=component(gyro, 2), unit="rad/s") if gyro else None,
  178              linear_acceleration=Vector3(x=component(acc, 0), y=component(acc, 1), z=component(acc, 2), unit="m/s²") if acc else None,
  179              frame="secondary IMU",
  180          )
  181  
  182      link = {SensorState.LIVE: "CONNECTED", SensorState.STALE: "STALE"}.get(low_state, "WAITING")
  183      return snapshot(
  184          UNITREE_R1_ID,
  185          capability,
  186          origin,
  187          {
  188              "joints": group("joints", joint_state, values=joint_values, freshness=low, source=STREAMS["lowstate"],
  189                              origin=origin, reason=joint_reason),
  190              "imu": group("imu", imu_state, values=imu_values, freshness=imu_fresh, source=STREAMS["secondary_imu"],
  191                           origin=origin, reason=_reason(imu_state, STREAMS["secondary_imu"], imu_fresh)),
  192              "temperatures": group("temperatures", temperature_state, values=temperature_values, freshness=low,
  193                                    source=STREAMS["lowstate"], origin=origin,
  194                                    reason=joint_reason if temperature_state == joint_state else "rt/lowstate carries no motor temperature"),
  195              "network": group("network", low_state, values=NetworkValues(transport="DDS", link=link, detail="rt/lowstate, rt/secondary_imu"),
  196                               freshness=low, source="R1 DDS streams", origin=origin,
  197                               reason=_reason(low_state, STREAMS["lowstate"], low)),
  198              **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()},
  199          },
  200          detail="R1 state reader (rt/lowstate, rt/secondary_imu)" + (" (simulated: mock mode)" if origin == SensorOrigin.MOCK else ""),
  201          sources=[
  202              SensorSource(
  203                  key=key,
  204                  name=name,
  205                  state=state_from(fresh[key]),
  206                  # A stream that is not OK has no current rate.
  207                  rate_hz=number((streams.get(key) or {}).get("rolling_hz")) if state_from(fresh[key]) == SensorState.LIVE else None,
  208                  freshness=fresh[key],
  209              )
  210              for key, name in STREAMS.items()
  211          ],
  212          extensions={
  213              UNITREE_R1_ID: {
  214                  "hardware_tested": False,
  215                  "state_reception": "test_later",
  216                  "available_joint_count": len(reported),
  217              }
  218          },
  219      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Unitree R1 sensors in the common model (Stage 23). | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | Source: the R1 runtime's own state reader (``R1Robot`` → ``R1StateReader``, | Statement / continuation | Contributes Source: the R1 runtime's own state reader (``R1Robot`` → ``R1StateReader``, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | ``~/robot_project/unitree_r1``), read from an ALREADY loaded runtime whose | Statement / continuation | Contributes ``~/robot_project/unitree_r1``), read from an ALREADY loaded runtime whose to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | state reader is already started: | Statement / continuation | Contributes state reader is already started: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | get_stream_health()   rt/lowstate, rt/secondary_imu: count, status, age, timeout, rate | Statement / continuation | Contributes get_stream_health() rt/lowstate, rt/secondary_imu: count, status, age, timeout, rate to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | get_joint_states()    26 joints from config/r1_joint_mapping.json: q, dq, tau_est, temperature[2] | Statement / continuation | Contributes get_joint_states() 26 joints from config/r1_joint_mapping.json: q, dq, tau_est, temperature[2] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | get_imu_state()       rt/secondary_imu: quaternion (w, x, y, z), gyroscope, accelerometer, rpy | Statement / continuation | Contributes get_imu_state() rt/secondary_imu: quaternion (w, x, y, z), gyroscope, accelerometer, rpy to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | get_diagnostics()     joint decoder status | Statement / continuation | Contributes get_diagnostics() joint decoder status to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | Nothing here builds ``R1Robot``, starts the state reader, initializes DDS or | Statement / continuation | Contributes Nothing here builds ``R1Robot``, starts the state reader, initializes DDS or to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | imports the Unitree SDK: without a running reader the groups are UNAVAILABLE | Statement / continuation | Contributes imports the Unitree SDK: without a running reader the groups are UNAVAILABLE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | with the reason. Freshness is the runtime's own stream health (Stage 11 | Statement / continuation | Contributes with the reason. Freshness is the runtime's own stream health (Stage 11 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ``stream_freshness``). The R1 runtime reads no battery, odometry, contact, | Statement / continuation | Contributes ``stream_freshness``). The R1 runtime reads no battery, odometry, contact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | compute, camera, depth, LiDAR or audio data: those are NOT_REPORTED. | Statement / continuation | Contributes compute, camera, depth, LiDAR or audio data: those are NOT_REPORTED. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | Real R1 observations (values, rates, temperature semantics) are | Statement / continuation | Contributes Real R1 observations (values, rates, temperature semantics) are to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ``[IMPLEMENTED — TEST LATER]``. | Statement / continuation | Contributes ``[IMPLEMENTED — TEST LATER]``. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | from typing import Any, Optional | Python import | from typing import Any, Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from app.models.robots import CapabilitySupport | Python import | from app.models.robots import CapabilitySupport | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from app.models.sensors import ( | Python import | from app.models.sensors import ImuValues, JointReading, JointValues, NetworkValues, Orientation, Quaternion, SensorOrigin, SensorSnapshot, SensorSource, SensorState, Temperat… | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 | ImuValues, | Statement / continuation | Contributes ImuValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | JointReading, | Statement / continuation | Contributes JointReading, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | JointValues, | Statement / continuation | Contributes JointValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | NetworkValues, | Statement / continuation | Contributes NetworkValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | Orientation, | Statement / continuation | Contributes Orientation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | Quaternion, | Statement / continuation | Contributes Quaternion, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | SensorOrigin, | Statement / continuation | Contributes SensorOrigin, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | SensorSnapshot, | Statement / continuation | Contributes SensorSnapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | SensorSource, | Statement / continuation | Contributes SensorSource, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | SensorState, | Statement / continuation | Contributes SensorState, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | TemperatureReading, | Statement / continuation | Contributes TemperatureReading, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | TemperatureValues, | Statement / continuation | Contributes TemperatureValues, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | Vector3, | Statement / continuation | Contributes Vector3, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | from app.models.status import Freshness | Python import | from app.models.status import Freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 43 | from app.robots.sensors import component, group, not_reported, number, snapshot, state_from | Python import | from app.robots.sensors import component, group, not_reported, number, snapshot, state_from | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 | from app.robots.unitree_r1.lifecycle import stream_freshness | Python import | from app.robots.unitree_r1.lifecycle import stream_freshness | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | UNITREE_R1_ID = "unitree_r1" | Assignment / annotation | Updates UNITREE_R1_ID from 'unitree_r1'. | Evaluated in module / file scope; state changes may affect later calls. | UNITREE_R1_ID |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | STREAMS = {"lowstate": "rt/lowstate", "secondary_imu": "rt/secondary_imu"} | Assignment / annotation | Updates STREAMS from {'lowstate': 'rt/lowstate', 'secondary_imu': 'rt/secondary_imu'}. | Evaluated in module / file scope; state changes may affect later calls. | STREAMS |
| 49 | LIVE_GROUPS = ("joints", "imu", "temperatures", "network") | Assignment / annotation | Updates LIVE_GROUPS from ('joints', 'imu', 'temperatures', 'network'). | Evaluated in module / file scope; state changes may affect later calls. | LIVE_GROUPS |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | NOT_REPORTED = { | Assignment / annotation | Updates NOT_REPORTED from {'battery': 'The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)', 'compute': 'The R1 runtime reads no compute state', 'odometry': 'T…. | Evaluated in module / file scope; state changes may affect later calls. | NOT_REPORTED |
| 52 | "battery": "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)", | Statement / continuation | Contributes "battery": "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "compute": "The R1 runtime reads no compute state", | Statement / continuation | Contributes "compute": "The R1 runtime reads no compute state", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | "odometry": "The R1 runtime reads no odometry", | Statement / continuation | Contributes "odometry": "The R1 runtime reads no odometry", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "contact": "The R1 runtime reads no contact or pressure sensors", | Statement / continuation | Contributes "contact": "The R1 runtime reads no contact or pressure sensors", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "cameras": "The R1 runtime has no camera source", | Statement / continuation | Contributes "cameras": "The R1 runtime has no camera source", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "depth": "The R1 runtime has no depth source", | Statement / continuation | Contributes "depth": "The R1 runtime has no depth source", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "lidar": "The R1 runtime has no LiDAR source", | Statement / continuation | Contributes "lidar": "The R1 runtime has no LiDAR source", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | "audio": "The R1 runtime has no audio source", | Statement / continuation | Contributes "audio": "The R1 runtime has no audio source", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | NOT_LOADED = ( | Assignment / annotation | Updates NOT_LOADED from 'R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)'. | Evaluated in module / file scope; state changes may affect later calls. | NOT_LOADED |
| 63 | "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the " | Statement / continuation | Contributes "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the " to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "R1 runtime and DDS (G48)" | Statement / continuation | Contributes "R1 runtime and DDS (G48)" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | NOT_STARTED = "R1 state reader not started in this backend process: no robot data" | Assignment / annotation | Updates NOT_STARTED from 'R1 state reader not started in this backend process: no robot data'. | Evaluated in module / file scope; state changes may affect later calls. | NOT_STARTED |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | def _temperature(raw: Any) -&gt; Optional[float]: | Function definition | Binds _temperature with arguments raw: Any . | Defines the callable during module or class initialization; body runs on invocation. | _temperature |
| 70 | """unitree_hg MotorState.temperature is two values; the common reading is the higher one.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 71 | if isinstance(raw, (list, tuple)): | Conditional | Checks isinstance(raw, (list, tuple)). | Only the matching branch executes in _temperature. | Branch body |
| 72 | values = [v for v in (number(x) for x in raw) if v is not None] | Assignment / annotation | Updates values from [v for v in (number(x) for x in raw) if v is not None]. | Evaluated in _temperature; state changes may affect later calls. | values |
| 73 | return max(values) if values else None | Return | Exits with max(values) if values else None. | Control and any result return to the caller. | Caller |
| 74 | return number(raw) | Return | Exits with number(raw). | Control and any result return to the caller. | Caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def _joint(item: dict[str, Any]) -&gt; JointReading: | Function definition | Binds _joint with arguments item: dict[str, Any] . | Defines the callable during module or class initialization; body runs on invocation. | _joint |
| 78 | reported = item.get("available") is True | Assignment / annotation | Updates reported from item.get('available') is True. | Evaluated in _joint; state changes may affect later calls. | reported |
| 79 | index = item.get("logical_index") | Assignment / annotation | Updates index from item.get('logical_index'). | Evaluated in _joint; state changes may affect later calls. | index |
| 80 | raw_temperature = item.get("temperature") | Assignment / annotation | Updates raw_temperature from item.get('temperature'). | Evaluated in _joint; state changes may affect later calls. | raw_temperature |
| 81 | return JointReading( | Return | Exits with JointReading(name=str(item.get('name') or f'joint {index}'), index=index if isinstance(index, int) else None, reported=reported, position=number…. | Control and any result return to the caller. | Caller |
| 82 | name=str(item.get("name") or f"joint {index}"), | Function or method call | Applies str to item.get('name') or f'joint {index}'. | Runs when _joint reaches the expression. | str |
| 83 | index=index if isinstance(index, int) else None, | Function or method call | Applies isinstance to index, int. | Runs when _joint reaches the expression. | isinstance |
| 84 | reported=reported, | Statement / continuation | Contributes reported=reported, to the surrounding expression, declaration or configuration. | Interpreted in _joint; effects depend on adjacent lines. | Enclosing construct |
| 85 | position=number(item.get("q")) if reported else None, | Function or method call | Applies number to item.get('q'). | Runs when _joint reaches the expression. | number |
| 86 | velocity=number(item.get("dq")) if reported else None, | Function or method call | Applies number to item.get('dq'). | Runs when _joint reaches the expression. | number |
| 87 | effort=number(item.get("tau_est")) if reported else None, | Function or method call | Applies number to item.get('tau_est'). | Runs when _joint reaches the expression. | number |
| 88 | temperature_c=_temperature(raw_temperature) if reported else None, | Function or method call | Applies _temperature to raw_temperature. | Runs when _joint reaches the expression. | _temperature |
| 89 | extensions={ | Statement / continuation | Contributes extensions={ to the surrounding expression, declaration or configuration. | Interpreted in _joint; effects depend on adjacent lines. | Enclosing construct |
| 90 | "idl_index": item.get("idl_index"), | Function or method call | Applies item.get to 'idl_index'. | Runs when _joint reaches the expression. | item.get |
| 91 | "mode": item.get("mode") if reported else None, | Function or method call | Applies item.get to 'mode'. | Runs when _joint reaches the expression. | item.get |
| 92 | "temperature_raw": list(raw_temperature) if reported and isinstance(raw_temperature, (list, tuple)) else None, | Function or method call | Applies list to raw_temperature. | Runs when _joint reaches the expression. | list |
| 93 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | def _reason(state: SensorState, name: str, fresh: Freshness) -&gt; str: | Function definition | Binds _reason with arguments state: SensorState, name: str, fresh: Freshness . | Defines the callable during module or class initialization; body runs on invocation. | _reason |
| 98 | if state == SensorState.NO_DATA: | Conditional | Checks state == SensorState.NO_DATA. | Only the matching branch executes in _reason. | Branch body |
| 99 | return f"No data on {name} yet" | Return | Exits with f'No data on {name} yet'. | Control and any result return to the caller. | Caller |
| 100 | if state == SensorState.STALE: | Conditional | Checks state == SensorState.STALE. | Only the matching branch executes in _reason. | Branch body |
| 101 | return f"{name}: last update {fresh.age_ms} ms ago (stale after {fresh.stale_after_ms} ms)" | Return | Exits with f'{name}: last update {fresh.age_ms} ms ago (stale after {fresh.stale_after_ms} ms)'. | Control and any result return to the caller. | Caller |
| 102 | return "" | Return | Exits with ''. | Control and any result return to the caller. | Caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def _without_reader(capability: CapabilitySupport, why: str, state: SensorState = SensorState.UNAVAILABLE) -&gt; SensorSnapshot: | Function definition | Binds _without_reader with arguments capability: CapabilitySupport, why: str, state: SensorState=SensorState.UNAVAILABLE . | Defines the callable during module or class initialization; body runs on invocation. | _without_reader |
| 106 | return snapshot( | Return | Exits with snapshot(UNITREE_R1_ID, capability, SensorOrigin.NONE, {**{key: group(key, state, reason=why) for key in LIVE_GROUPS}, **{key: not_reported(key,…. | Control and any result return to the caller. | Caller |
| 107 | UNITREE_R1_ID, | Statement / continuation | Contributes UNITREE_R1_ID, to the surrounding expression, declaration or configuration. | Interpreted in _without_reader; effects depend on adjacent lines. | Enclosing construct |
| 108 | capability, | Statement / continuation | Contributes capability, to the surrounding expression, declaration or configuration. | Interpreted in _without_reader; effects depend on adjacent lines. | Enclosing construct |
| 109 | SensorOrigin.NONE, | Statement / continuation | Contributes SensorOrigin.NONE, to the surrounding expression, declaration or configuration. | Interpreted in _without_reader; effects depend on adjacent lines. | Enclosing construct |
| 110 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | **{key: group(key, state, reason=why) for key in LIVE_GROUPS}, | Function or method call | Applies group to key, state. | Runs when _without_reader reaches the expression. | group |
| 112 | **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()}, | Function or method call | Applies not_reported to key, reason. | Runs when _without_reader reaches the expression. | not_reported |
| 113 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | detail=why, | Statement / continuation | Contributes detail=why, to the surrounding expression, declaration or configuration. | Interpreted in _without_reader; effects depend on adjacent lines. | Enclosing construct |
| 115 | extensions={UNITREE_R1_ID: {"hardware_tested": False, "state_reception": "test_later"}}, | Statement / continuation | Contributes extensions={UNITREE_R1_ID: {"hardware_tested": False, "state_reception": "test_later"}}, to the surrounding expression, declaration or configuration. | Interpreted in _without_reader; effects depend on adjacent lines. | Enclosing construct |
| 116 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | def unitree_sensor_snapshot(runtime: Optional[Any], capability: CapabilitySupport, | Function definition | Binds unitree_sensor_snapshot with arguments runtime: Optional[Any], capability: CapabilitySupport, origin: SensorOrigin=SensorOrigin.ROBOT . | Defines the callable during module or class initialization; body runs on invocation. | unitree_sensor_snapshot |
| 120 | origin: SensorOrigin = SensorOrigin.ROBOT) -&gt; SensorSnapshot: | Statement / continuation | Contributes origin: SensorOrigin = SensorOrigin.ROBOT) -&gt; SensorSnapshot: to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 121 | """The common sensor snapshot from a loaded R1 runtime; ``runtime`` None = not loaded. | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | ``origin`` MOCK for the dashboard's simulated R1 (mock mode, ``mock_runtime``). | Statement / continuation | Contributes ``origin`` MOCK for the dashboard's simulated R1 (mock mode, ``mock_runtime``). to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 124 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 125 | if runtime is None: | Conditional | Checks runtime is None. | Only the matching branch executes in unitree_sensor_snapshot. | Branch body |
| 126 | return _without_reader(capability, NOT_LOADED) | Return | Exits with _without_reader(capability, NOT_LOADED). | Control and any result return to the caller. | Caller |
| 127 | if not getattr(runtime, "state_started", False): | Conditional | Checks not getattr(runtime, 'state_started', False). | Only the matching branch executes in unitree_sensor_snapshot. | Branch body |
| 128 | return _without_reader(capability, NOT_STARTED) | Return | Exits with _without_reader(capability, NOT_STARTED). | Control and any result return to the caller. | Caller |
| 129 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 130 | streams = runtime.get_stream_health() or {} | Assignment / annotation | Updates streams from runtime.get_stream_health() or {}. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | streams |
| 131 | joints_raw = runtime.get_joint_states() or [] | Assignment / annotation | Updates joints_raw from runtime.get_joint_states() or []. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | joints_raw |
| 132 | imu_raw = runtime.get_imu_state() or {} | Assignment / annotation | Updates imu_raw from runtime.get_imu_state() or {}. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | imu_raw |
| 133 | decoder = (runtime.get_diagnostics() or {}).get("joint_state") or {} | Assignment / annotation | Updates decoder from (runtime.get_diagnostics() or {}).get('joint_state') or {}. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | decoder |
| 134 | except Exception as exc:  # noqa: BLE001 - a failing reader is an error, never a reading | Statement / continuation | Contributes except Exception as exc: # noqa: BLE001 - a failing reader is an error, never a reading to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 135 | return _without_reader(capability, f"R1 state reader failed: {type(exc).__name__}: {exc}", SensorState.ERROR) | Return | Exits with _without_reader(capability, f'R1 state reader failed: {type(exc).__name__}: {exc}', SensorState.ERROR). | Control and any result return to the caller. | Caller |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | fresh = {key: stream_freshness(streams.get(key) or {}) for key in STREAMS} | Assignment / annotation | Updates fresh from {key: stream_freshness(streams.get(key) or {}) for key in STREAMS}. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | fresh |
| 138 | low, imu_fresh = fresh["lowstate"], fresh["secondary_imu"] | Assignment / annotation | Updates (low, imu_fresh) from (fresh['lowstate'], fresh['secondary_imu']). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | (low, imu_fresh) |
| 139 | low_state, imu_state = state_from(low), state_from(imu_fresh) | Assignment / annotation | Updates (low_state, imu_state) from (state_from(low), state_from(imu_fresh)). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | (low_state, imu_state) |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | joints = [_joint(j) for j in joints_raw if isinstance(j, dict)] | Assignment / annotation | Updates joints from [_joint(j) for j in joints_raw if isinstance(j, dict)]. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | joints |
| 142 | reported = [j for j in joints if j.reported] | Assignment / annotation | Updates reported from [j for j in joints if j.reported]. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | reported |
| 143 | if decoder.get("decoder_ok") is False: | Conditional | Checks decoder.get('decoder_ok') is False. | Only the matching branch executes in unitree_sensor_snapshot. | Branch body |
| 144 | joint_state, joint_reason = SensorState.ERROR, f"R1 joint decoder: {decoder.get('decoder_error')}" | Assignment / annotation | Updates (joint_state, joint_reason) from (SensorState.ERROR, f'R1 joint decoder: {decoder.get('decoder_error')}'). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | (joint_state, joint_reason) |
| 145 | elif low_state in (SensorState.LIVE, SensorState.STALE) and not reported: | Conditional | Checks low_state in (SensorState.LIVE, SensorState.STALE) and (not reported). | Only the matching branch executes in unitree_sensor_snapshot. | Branch body |
| 146 | joint_state, joint_reason = SensorState.NO_DATA, "rt/lowstate carries no mapped joint" | Assignment / annotation | Updates (joint_state, joint_reason) from (SensorState.NO_DATA, 'rt/lowstate carries no mapped joint'). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | (joint_state, joint_reason) |
| 147 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 148 | joint_state, joint_reason = low_state, _reason(low_state, STREAMS["lowstate"], low) | Assignment / annotation | Updates (joint_state, joint_reason) from (low_state, _reason(low_state, STREAMS['lowstate'], low)). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | (joint_state, joint_reason) |
| 149 | expected = decoder.get("expected_joint_count") | Assignment / annotation | Updates expected from decoder.get('expected_joint_count'). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | expected |
| 150 | joint_values = JointValues( | Assignment / annotation | Updates joint_values from JointValues(joints=joints, layout='R1 (config/r1_joint_mapping.json)', expected_count=expected if isinstance(expected, int) else len(joints)) if reported else …. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | joint_values |
| 151 | joints=joints, | Statement / continuation | Contributes joints=joints, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 152 | layout="R1 (config/r1_joint_mapping.json)", | Statement / continuation | Contributes layout="R1 (config/r1_joint_mapping.json)", to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 153 | expected_count=expected if isinstance(expected, int) else len(joints), | Function or method call | Applies isinstance to expected, int. | Runs when unitree_sensor_snapshot reaches the expression. | isinstance |
| 154 | ) if reported else None | Statement / continuation | Contributes ) if reported else None to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | readings = [TemperatureReading(name=j.name, celsius=j.temperature_c, kind="motor") for j in reported if j.temperature_c is not None] | Assignment / annotation | Updates readings from [TemperatureReading(name=j.name, celsius=j.temperature_c, kind='motor') for j in reported if j.temperature_c is not None]. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | readings |
| 157 | temperature_values = None | Assignment / annotation | Updates temperature_values from None. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | temperature_values |
| 158 | if readings: | Conditional | Checks readings. | Only the matching branch executes in unitree_sensor_snapshot. | Branch body |
| 159 | hottest = max(readings, key=lambda r: r.celsius) | Assignment / annotation | Updates hottest from max(readings, key=lambda r: r.celsius). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | hottest |
| 160 | temperature_values = TemperatureValues( | Assignment / annotation | Updates temperature_values from TemperatureValues(readings=readings, max_c=hottest.celsius, mean_c=round(sum((r.celsius for r in readings)) / len(readings), 2), hottest=hottest.name). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | temperature_values |
| 161 | readings=readings, | Statement / continuation | Contributes readings=readings, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 162 | max_c=hottest.celsius, | Statement / continuation | Contributes max_c=hottest.celsius, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 163 | mean_c=round(sum(r.celsius for r in readings) / len(readings), 2), | Function or method call | Applies round to sum((r.celsius for r in readings)) / len(readings), 2. | Runs when unitree_sensor_snapshot reaches the expression. | round |
| 164 | hottest=hottest.name, | Statement / continuation | Contributes hottest=hottest.name, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 165 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | temperature_state = joint_state | Assignment / annotation | Updates temperature_state from joint_state. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | temperature_state |
| 167 | if joint_state in (SensorState.LIVE, SensorState.STALE) and temperature_values is None: | Conditional | Checks joint_state in (SensorState.LIVE, SensorState.STALE) and temperature_values is None. | Only the matching branch executes in unitree_sensor_snapshot. | Branch body |
| 168 | temperature_state = SensorState.NO_DATA | Assignment / annotation | Updates temperature_state from SensorState.NO_DATA. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | temperature_state |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | imu_values = None | Assignment / annotation | Updates imu_values from None. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | imu_values |
| 171 | if imu_raw.get("available") is True: | Conditional | Checks imu_raw.get('available') is True. | Only the matching branch executes in unitree_sensor_snapshot. | Branch body |
| 172 | rpy, quat = imu_raw.get("rpy") or [], imu_raw.get("quaternion") or [] | Assignment / annotation | Updates (rpy, quat) from (imu_raw.get('rpy') or [], imu_raw.get('quaternion') or []). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | (rpy, quat) |
| 173 | gyro, acc = imu_raw.get("gyroscope") or [], imu_raw.get("accelerometer") or [] | Assignment / annotation | Updates (gyro, acc) from (imu_raw.get('gyroscope') or [], imu_raw.get('accelerometer') or []). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | (gyro, acc) |
| 174 | imu_values = ImuValues( | Assignment / annotation | Updates imu_values from ImuValues(orientation=Orientation(roll=component(rpy, 0), pitch=component(rpy, 1), yaw=component(rpy, 2)) if rpy else None, quaternion=Quaternion(w=component(q…. | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | imu_values |
| 175 | orientation=Orientation(roll=component(rpy, 0), pitch=component(rpy, 1), yaw=component(rpy, 2)) if rpy else None, | Function or method call | Applies Orientation to the configured arguments. | Runs when unitree_sensor_snapshot reaches the expression. | Orientation |
| 176 | quaternion=Quaternion(w=component(quat, 0), x=component(quat, 1), y=component(quat, 2), z=component(quat, 3)) if quat else None, | Function or method call | Applies Quaternion to the configured arguments. | Runs when unitree_sensor_snapshot reaches the expression. | Quaternion |
| 177 | angular_velocity=Vector3(x=component(gyro, 0), y=component(gyro, 1), z=component(gyro, 2), unit="rad/s") if gyro else None, | Function or method call | Applies Vector3 to the configured arguments. | Runs when unitree_sensor_snapshot reaches the expression. | Vector3 |
| 178 | linear_acceleration=Vector3(x=component(acc, 0), y=component(acc, 1), z=component(acc, 2), unit="m/s²") if acc else None, | Function or method call | Applies Vector3 to the configured arguments. | Runs when unitree_sensor_snapshot reaches the expression. | Vector3 |
| 179 | frame="secondary IMU", | Statement / continuation | Contributes frame="secondary IMU", to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 180 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | link = {SensorState.LIVE: "CONNECTED", SensorState.STALE: "STALE"}.get(low_state, "WAITING") | Assignment / annotation | Updates link from {SensorState.LIVE: 'CONNECTED', SensorState.STALE: 'STALE'}.get(low_state, 'WAITING'). | Evaluated in unitree_sensor_snapshot; state changes may affect later calls. | link |
| 183 | return snapshot( | Return | Exits with snapshot(UNITREE_R1_ID, capability, origin, {'joints': group('joints', joint_state, values=joint_values, freshness=low, source=STREAMS['lowstate…. | Control and any result return to the caller. | Caller |
| 184 | UNITREE_R1_ID, | Statement / continuation | Contributes UNITREE_R1_ID, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 185 | capability, | Statement / continuation | Contributes capability, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 186 | origin, | Statement / continuation | Contributes origin, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 187 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | "joints": group("joints", joint_state, values=joint_values, freshness=low, source=STREAMS["lowstate"], | Function or method call | Applies group to 'joints', joint_state. | Runs when unitree_sensor_snapshot reaches the expression. | group |
| 189 | origin=origin, reason=joint_reason), | Statement / continuation | Contributes origin=origin, reason=joint_reason), to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 190 | "imu": group("imu", imu_state, values=imu_values, freshness=imu_fresh, source=STREAMS["secondary_imu"], | Function or method call | Applies group to 'imu', imu_state. | Runs when unitree_sensor_snapshot reaches the expression. | group |
| 191 | origin=origin, reason=_reason(imu_state, STREAMS["secondary_imu"], imu_fresh)), | Function or method call | Applies _reason to imu_state, STREAMS['secondary_imu'], imu_fresh. | Runs when unitree_sensor_snapshot reaches the expression. | _reason |
| 192 | "temperatures": group("temperatures", temperature_state, values=temperature_values, freshness=low, | Function or method call | Applies group to 'temperatures', temperature_state. | Runs when unitree_sensor_snapshot reaches the expression. | group |
| 193 | source=STREAMS["lowstate"], origin=origin, | Statement / continuation | Contributes source=STREAMS["lowstate"], origin=origin, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 194 | reason=joint_reason if temperature_state == joint_state else "rt/lowstate carries no motor temperature"), | Statement / continuation | Contributes reason=joint_reason if temperature_state == joint_state else "rt/lowstate carries no motor temperature"), to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 195 | "network": group("network", low_state, values=NetworkValues(transport="DDS", link=link, detail="rt/lowstate, rt/secondary_imu"), | Function or method call | Applies group to 'network', low_state. | Runs when unitree_sensor_snapshot reaches the expression. | group |
| 196 | freshness=low, source="R1 DDS streams", origin=origin, | Statement / continuation | Contributes freshness=low, source="R1 DDS streams", origin=origin, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 197 | reason=_reason(low_state, STREAMS["lowstate"], low)), | Function or method call | Applies _reason to low_state, STREAMS['lowstate'], low. | Runs when unitree_sensor_snapshot reaches the expression. | _reason |
| 198 | **{key: not_reported(key, reason) for key, reason in NOT_REPORTED.items()}, | Function or method call | Applies not_reported to key, reason. | Runs when unitree_sensor_snapshot reaches the expression. | not_reported |
| 199 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | detail="R1 state reader (rt/lowstate, rt/secondary_imu)" + (" (simulated: mock mode)" if origin == SensorOrigin.MOCK else ""), | Statement / continuation | Contributes detail="R1 state reader (rt/lowstate, rt/secondary_imu)" + (" (simulated: mock mode)" if origin == SensorOrigin.MOCK else ""), to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 201 | sources=[ | Statement / continuation | Contributes sources=[ to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 202 | SensorSource( | Function or method call | Applies SensorSource to the configured arguments. | Runs when unitree_sensor_snapshot reaches the expression. | SensorSource |
| 203 | key=key, | Statement / continuation | Contributes key=key, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 204 | name=name, | Statement / continuation | Contributes name=name, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 205 | state=state_from(fresh[key]), | Function or method call | Applies state_from to fresh[key]. | Runs when unitree_sensor_snapshot reaches the expression. | state_from |
| 206 | # A stream that is not OK has no current rate. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | rate_hz=number((streams.get(key) or {}).get("rolling_hz")) if state_from(fresh[key]) == SensorState.LIVE else None, | Function or method call | Applies number to (streams.get(key) or {}).get('rolling_hz'). | Runs when unitree_sensor_snapshot reaches the expression. | number |
| 208 | freshness=fresh[key], | Statement / continuation | Contributes freshness=fresh[key], to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 209 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | for key, name in STREAMS.items() | Function or method call | Applies STREAMS.items to the configured arguments. | Runs when unitree_sensor_snapshot reaches the expression. | STREAMS.items |
| 211 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | extensions={ | Statement / continuation | Contributes extensions={ to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 213 | UNITREE_R1_ID: { | Statement / continuation | Contributes UNITREE_R1_ID: { to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 214 | "hardware_tested": False, | Statement / continuation | Contributes "hardware_tested": False, to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 215 | "state_reception": "test_later", | Statement / continuation | Contributes "state_reception": "test_later", to the surrounding expression, declaration or configuration. | Interpreted in unitree_sensor_snapshot; effects depend on adjacent lines. | Enclosing construct |
| 216 | "available_joint_count": len(reported), | Function or method call | Applies len to reported. | Runs when unitree_sensor_snapshot reaches the expression. | len |
| 217 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

