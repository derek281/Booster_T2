# Shared dashboard — Stage 25: Perception page and perception data contract

| | |
|---|---|
| Built on | Stage 24 (`1543c22`), [stage23](stage23_sensor_normalization.md) |
| Scope | robot-neutral perception snapshot and frame contract, deterministic fixtures, Perception page |
| Result | **PASS** (software). No perception source exists for either robot; nothing is claimed |

## 1. Audit

| Item | Finding |
|---|---|
| Page | static mock-up: "Head Stereo Camera – Merged AI Stream", YOLO / face / pose cards, "Waist Depth Camera", obstacle zones, display-option checkboxes, view select, depth radio buttons; every value empty |
| Booster data | none: `booster_interface` has no image message; the SDK `CameraClient` only lists cameras; the SDK `VisionClient` (object / face detection) supports K1 and T1, not T2; no project pipeline |
| Unitree data | none: the R1 runtime reads `rt/lowstate` and `rt/secondary_imu` only; perception capability `unsupported` |
| Freshness | none (nothing to age) |
| Robot-specific assumptions | Booster camera names, YOLO / face / pose pipeline stages, waist depth camera, K1/T1 SDK note |

## 2. Common perception snapshot (`app/models/perception.py`)

`GET /api/robots/{robot_id}/perception`. Sections (each a Stage 23 `DataGroup`: supported,
available, state, freshness, timestamp, source, origin, reason, devices, values only for LIVE /
STALE): `camera` (frame metadata; `image_available: false`), `depth`, `detections`, `segmentation`,
`point_cloud`, `tracked_objects`; plus `sources`, `capability`, `origin` (ROBOT / MOCK / NONE),
`extensions`.

## 3. Detection model

`Detection{label (required), confidence 0..1, bbox {x, y, width, height, unit px | normalized},
track_id, timestamp, source_camera, extensions}`. Only `label` is required (tested). Detector
fields (e.g. YOLO `class_id`, `obj_conf`) go to `extensions` and are never shown or required.

## 4. Frame contract and normalizer (`app/robots/perception.py`)

A robot's own application publishes frames through a `PerceptionSource` (`robot_id`, `name`,
`origin`, `stale_after_ms`, `provides`, `latest()`). `parse_frame` validates the contract (camera
required; non-negative sizes; finite numbers; confidence 0..1; boxes complete with non-negative size;
depth min ≤ max; lists are lists) and refuses a broken frame **whole**: every published section
ERROR "Malformed frame metadata: …", nothing from it shown. Sections the source does not publish are
NOT_REPORTED; a published section absent from the frame is NO_DATA ("the frame carries no depth").
A source of another robot is refused.

## 5. Freshness

Stage 11 rule with the source's own threshold (`frame_freshness`: age > `stale_after_ms` = stale).
STALE keeps the values, marked (dashed amber boxes, "Stale:" banner); the page ages frames between
reads (`sensorAge`), so a frame that outlives its threshold on screen turns Stale before the next
response.

## 6. Booster

No source in production: every section NOT_REPORTED with the reason (no ROS 2 image topic; the SDK
VisionClient supports K1 / T1 only; no depth / point cloud published); camera devices "Head stereo
camera", "Waist stereo camera". The capability map stays `unsupported` (unchanged). A source can be
injected into `BoosterT2Adapter(perception_source=...)` (tests; a future Booster-side publisher); its
frames go through the common normalizer.

## 7. Unitree

No perception claimed: capability `unsupported`, every section UNSUPPORTED, no devices; a read builds
nothing (spy-tested).

## 8. Mock fixtures (`tests/perception_fixtures.py`)

Deterministic, origin MOCK, labelled "MOCK DATA" / "Mock perception fixture": no detections, one
detection (with YOLO-style extra fields), many detections (24), stale frame (5 s old), malformed
frame metadata (confidence 1.7, plus nine more malformed variants in tests), missing depth;
"integration pending" is the absence of a source. Test-only: the production mock feed publishes no
perception. Frontend fixtures are generated from these (8 JSON files, 52 KB).

## 9. Image transport

Not redesigned (Stage 40). No image bytes reach the dashboard; the camera panel shows frame
metadata and, when published, detection boxes drawn from the data over an empty frame, labelled
"No image transport (Stage 40)". No `<img>`, socket or object URL in perception code (tested).

## 10. Frontend

`useRobotPerception` (1 s REST metadata; shared robot-scoped read, store reset on switch, identity
gate). Page: PageHeader → Perception Availability (origin, section states, source age) → Primary
Camera → Detections & Segmentation → Objects → Depth & Point Cloud → Issues. The old display-option
checkboxes, view select and depth radio buttons (actionable-looking controls for data that does not
exist) are removed.

## 11. Performance

Polling 1 s, small payloads (< 64 KB, tested), no per-frame rerender, no image data.

## 12. Tests

Backend `tests/test_perception.py` (29): Booster not reported with reasons, Unitree unsupported,
Unitree read builds nothing, every fixture scenario through HTTP, minimal detection, 10 malformed
variants refused whole, nothing received, foreign source / snapshot refused, active Unitree never
shows the Booster frame, common code robot-neutral, **no perception stack anywhere in the backend**
(no cv2 / torch / ultralytics / onnxruntime / tensorflow / mediapipe / open3d / numpy import),
detection requires only a label. Frontend: Perception page (11), architecture (3). Backend 999,
package 114, frontend 329; `tsc -b`, build, pyflakes clean.

**C — `[IMPLEMENTED — TEST LATER]`**: a real robot-side perception publisher (none exists for
either robot; G51).

## 13. Break checks (restored after each)

All caught: detector-only field required (backend parser; page), stale frame shown fresh (backend
freshness; page ageing), old robot frame after a switch (identity gate removed), fake Unitree
perception support, robot-specific import in common perception code, robot A's perception served
as robot B.

Visual validation: **NOT PERFORMED** (no browser). G42 open.

## 14. Gaps

New **G51**: no perception source exists for either robot (Booster: no image topic, no T2 vision
pipeline; R1: none); the frame contract and normalizer are ready; image transport is Stage 40.
G14: Perception is capability-aware.

Stage 26 may start when this stage is committed and green.
