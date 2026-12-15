# Dashboard test and integration report

| Check | Evidence |
|---|---|
| Frontend baseline | 422 of 426 tests passed before repair. Three existing architecture guards and the design-token guard failed. |
| Repaired frontend | TypeScript and production Vite build passed. All 426 tests passed. Vite emitted a nonfatal bundle-size warning. |
| Targeted backend | 43 targeted tests passed, including profile isolation, default guard, simulator datagram routing, BVH library, mapping planning and robot state. Five tests outside the selected subset were deselected. |
| Backend suite | Existing suite did not complete in this environment; the TestClient run stalled after initial tests. Targeted tests used direct application and policy calls. |
| Local HTTP and WebSocket | FastAPI served all 14 SPA routes and the WebSocket handshake returned hello in the live backend check. |
| Local ROS isolation | A localhost-only rclpy fixture reached the dashboard camera, simulated joint, scan and OCR observations using the real ROS message types and verified zero dashboard publishers on the physical velocity topic. A separate-process fixture did not meet its discovery deadline. |
| Gazebo | First live attempt hit Cyclone DDS participant allocation failure. A Fast DDS retry published Gazebo and RViz snapshots, but the run remained at “Waiting for RGB-D and the first map.” Full walking and control acknowledgement did not pass this run. |
| Browser automation | No working Linux browser harness in the environment. The Windows Edge executable could not run from this session. HTTP/SSR checks are not interactive browser validation. |
| Physical validation | Hardware unavailable. No physical movement was enabled or sent. |

## Manual browser procedure

Open each tab from the same local URL and inspect the browser console, Network requests and /ws/telemetry messages. For Overview verify explicit profile and connection hops. In Sensors check live/pause and stale samples. For Simulation verify the displayed windows and camera/joint source; start with virtual manual Stop and recheck after reload. In Navigation wait for the surveyed phase, then select a mapped free cell, start and cancel. In Motions open the batch selector and confirm preview instructions. In Perception compare OCR text with its ROS publisher. In Safety and Logs verify mock/monitoring labels and recorded reasons. Change robot identity and check that previous robot data does not reappear. Restart in --ros and confirm virtual routes are rejected and no physical bridge processes start.


[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
