# Complete project gap analysis

**Readiness: passive preparation only.** This plan does not authorize physical movement. Branch baseline `dev2 / ace1dbf` plus the current working-tree changes. This pass spot-checked the command, sensor and deployment boundaries and reused the prior exhaustive source atlas and the later risk audit. No runtime robot probe or movement test was performed.

| Scope | Count and basis |
| --- | --- |
| ROS workspace baseline | 9 packages, 176 source/config/interface files and 33 launches previously statically scanned |
| Existing ROS registrations | 89 node declaration candidates and 107 endpoint registration candidates (49 publishers, 46 subscribers, 11 service registrations and 1 action registration) from the prior scoped audit |
| Independent requirements | 25 |
| Classifications | already implemented 2; conditionally required 3; optional 1; partially implemented 3; provided by external package 2; recommended 3; required 6; requires hardware verification 5 |
| Hardware verification needed | 15 |
| New production ROS nodes approved or required immediately | 0 |
| Proposed existing-file modifications | 4 unapplied, apply-checked diff slices |
| New optional example artifacts | One previously documented mock node; 4 new-file examples in that tutorial (implementation, launch, config and test) |
| Drafted launch/config additions in this plan | No new production units. Reuse profiles and optional mock example |
| Offline dependencies | 0 newly mandated; target closure in five dependency groups remains unverified |

The counters for prior inspection are static candidates, not hardware graph counts or newly completed line-by-line verification. The [prior complete source atlas](../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) inventories project source beyond the ROS workspace. The [fault report](../physical_robot_troubleshooting/01_COMPLETE_PROJECT_FAULT_REPORT.md) records the previous scope and present hardware blockers.

## Requirement register

| Requirement | Classification | Priority | Hardware evidence | Proposed step |
| --- | --- | --- | --- | --- |
| [COM-ADD-001 Discover original producers](requirements/COM-ADD-001_DISCOVER_ORIGINAL_PRODUCERS.md) | REQUIRES HARDWARE VERIFICATION | P1 | yes | Record firmware, domains, RMW, offered QoS, actual publishers and timestamps before writing a converter |
| [ROS-ADD-001 Normalize missing native feedback](requirements/ROS-ADD-001_NORMALIZE_MISSING_NATIVE_FEEDBACK.md) | CONDITIONALLY REQUIRED | P1 | yes | Start with direct ROS remapping. If standard feeds are absent, propose a read-only adapter after verifying units, covariance, indexing and epoch |
| [ROS-ADD-002 Monitor RGB-D readiness](requirements/ROS-ADD-002_MONITOR_RGB_D_READINESS.md) | ALREADY IMPLEMENTED | P1 | no | Use current diagnostics and remap the actual feeds. Avoid duplicating messages solely to rename them |
| [SDK-ADD-001 Retain high-level SDK bridge](requirements/SDK-ADD-001_RETAIN_HIGH_LEVEL_SDK_BRIDGE.md) | ALREADY IMPLEMENTED | P1 | yes | Reuse official high-level locomotion after verifying firmware and return semantics. No new joint/motor controller |
| [SDK-ADD-002 Bound SDK call and independent stop latency](requirements/SDK-ADD-002_BOUND_SDK_CALL_AND_INDEPENDENT_STOP_LATENCY.md) | PARTIALLY IMPLEMENTED | P0 | yes | Qualify manufacturer's independent stop boundary and inject SDK delays offline before deciding how to separate dispatch from timing |
| [DASH-ADD-001 Default ROS wrapper to execution off](requirements/DASH-ADD-001_DEFAULT_ROS_WRAPPER_TO_EXECUTION_OFF.md) | REQUIRED | P0 | no | Apply proposed patch A under approval and preserve read-only status services |
| [DASH-ADD-002 Add command-free dashboard observation profile](requirements/DASH-ADD-002_ADD_COMMAND_FREE_DASHBOARD_OBSERVATION_PROFILE.md) | REQUIRED | P0 | no | Apply staged patch B then qualify the response contract and explicit capabilities in the UI |
| [DASH-ADD-003 Display stale state separately from backend reachability](requirements/DASH-ADD-003_DISPLAY_STALE_STATE_SEPARATELY_FROM_BACKEND_REACHABILITY.md) | RECOMMENDED | P4 | no | Expose data source, last sample age and current graph readiness in existing dashboard status |
| [SLAM-ADD-001 Use upstream mapping and synchronization](requirements/SLAM-ADD-001_USE_UPSTREAM_MAPPING_AND_SYNCHRONIZATION.md) | PROVIDED BY EXTERNAL PACKAGE | P2 | yes | Use compatible upstream raw/transport sync and RTAB-Map output; avoid a redundant mapper or conversion if messages already match |
| [SLAM-ADD-002 Verify aligned depth and CameraInfo](requirements/SLAM-ADD-002_VERIFY_ALIGNED_DEPTH_AND_CAMERAINFO.md) | REQUIRES HARDWARE VERIFICATION | P1 | yes | Compare source streams against camera revision. Add a converter only for a confirmed unsupported encoding or calibration mismatch |
| [SLAM-ADD-003 Select a verified odometry profile](requirements/SLAM-ADD-003_SELECT_A_VERIFIED_ODOMETRY_PROFILE.md) | CONDITIONALLY REQUIRED | P1 | yes | Prefer a verified external TF or ROS Odometry path. Consider a read-only adapter only if neither input is available and native semantics are measured |
| [SLAM-ADD-004 Surface mapper failure and map freshness](requirements/SLAM-ADD-004_SURFACE_MAPPER_FAILURE_AND_MAP_FRESHNESS.md) | RECOMMENDED | P4 | no | Track mapper lifecycle, first map receipt and output age in existing diagnostic path. Do not automatically reopen the user's map file |
| [PER-ADD-001 Use verified perception RGB transport](requirements/PER-ADD-001_USE_VERIFIED_PERCEPTION_RGB_TRANSPORT.md) | CONDITIONALLY REQUIRED | P2 | yes | Keep target configuration and native image pipeline; use standard bridge or republisher only for a proven mismatch |
| [RET-ADD-001 Qualify joint model mapping before physical use](requirements/RET-ADD-001_QUALIFY_JOINT_MODEL_MAPPING_BEFORE_PHYSICAL_USE.md) | REQUIRES HARDWARE VERIFICATION | P0 | yes | Keep JointState preview isolated; qualify exact names, order, axes, limits and default pose before considering an approved SDK action |
| [SIM-ADD-001 Qualify physical SHADOW state freshness](requirements/SIM-ADD-001_QUALIFY_PHYSICAL_SHADOW_STATE_FRESHNESS.md) | PARTIALLY IMPLEMENTED | P0 | yes | Apply proposed D in staging for source-age validation, then measure hardware clock relation and source identity |
| [SIM-ADD-002 Add isolated educational mock audit](requirements/SIM-ADD-002_ADD_ISOLATED_EDUCATIONAL_MOCK_AUDIT.md) | OPTIONAL | P3 | no | Reuse that proposal if richer offline mock workflow is needed. No SDK import or physical command publisher |
| [EXP-ADD-001 Reject malformed occupancy payloads](requirements/EXP-ADD-001_REJECT_MALFORMED_OCCUPANCY_PAYLOADS.md) | REQUIRED | P1 | no | Apply proposed C in an isolated mock fixture before promotion |
| [EXP-ADD-002 Reuse planner and existing route interfaces](requirements/EXP-ADD-002_REUSE_PLANNER_AND_EXISTING_ROUTE_INTERFACES.md) | PROVIDED BY EXTERNAL PACKAGE | P3 | yes | Do not add duplicate A-star or a new physical bridge solely to preview. Qualify humanoid footprint and turn clearance before physical routing |
| [EXP-ADD-003 Separate hazard assurance from depth-window gate](requirements/EXP-ADD-003_SEPARATE_HAZARD_ASSURANCE_FROM_DEPTH_WINDOW_GATE.md) | PARTIALLY IMPLEMENTED | P0 | yes | Keep drive disabled until a site-approved independent hazard and physical response boundary is verified |
| [EXP-ADD-004 Clear retained paths when validity is lost](requirements/EXP-ADD-004_CLEAR_RETAINED_PATHS_WHEN_VALIDITY_IS_LOST.md) | RECOMMENDED | P4 | no | Clear or mark invalid on map and TF loss, publish explicit validity, require fresh route before display as active |
| [TF-ADD-001 Calibrate stamped head and optical TF](requirements/TF-ADD-001_CALIBRATE_STAMPED_HEAD_AND_OPTICAL_TF.md) | REQUIRES HARDWARE VERIFICATION | P0 | yes | Use native TF if authoritative. Otherwise generate one calibrated robot_state_publisher chain from measured joints; do not reuse simulator extrinsics |
| [SAFE-ADD-001 Centralize source-bound motion ownership](requirements/SAFE-ADD-001_CENTRALIZE_SOURCE_BOUND_MOTION_OWNERSHIP.md) | REQUIRED | P0 | yes | Design one command authority with short source-bound leases, revocation, manual priority and explicit reconnection handling; qualify independent stop |
| [INT-ADD-001 Enforce passive profile and simulation isolation](requirements/INT-ADD-001_ENFORCE_PASSIVE_PROFILE_AND_SIMULATION_ISOLATION.md) | REQUIRED | P1 | no | Document distinct launch profiles and domains, reject mixed authorities in dry-run checks. Preserve current SIM and SHADOW behavior |
| [OFF-ADD-001 Qualify complete offline ARM64 artifact set](requirements/OFF-ADD-001_QUALIFY_COMPLETE_OFFLINE_ARM64_ARTIFACT_SET.md) | REQUIRES HARDWARE VERIFICATION | P1 | yes | Generate a pinned and hashed target manifest for only enabled roles. Build/rehearse on matching approved staging |
| [TEST-ADD-001 Add end-to-end dry-run fault fixtures](requirements/TEST-ADD-001_ADD_END_TO_END_DRY_RUN_FAULT_FIXTURES.md) | REQUIRED | P1 | no | Add isolated recorded or synthetic tests for RGB-D/TF gaps, writer conflicts, blocked mock dispatch and reconnect |

## Coverage checklist

- [x] Inventory all nine existing packages and identify reused interfaces.
- [x] Recheck safety-critical launch and command authority code against the working tree.
- [x] Classify which additions need code, a configuration override, or only hardware evidence.
- [x] Link a guide for each registered requirement and prepare four non-applied patches.
- [ ] Verify Jetson, original ROS endpoints, native SDK and firmware, clocks, pose/axis, and loading of staged models.
- [ ] Apply changes only after authorization and run isolated acceptance fixtures.
- [ ] Complete vendor-approved supervised motion criteria before expanding scope.

Coverage is **25/25 registered requirements with their own guide (100%)**. This denominator covers the current register. It does not estimate undiscovered faults, full semantic code coverage, or physical commissioning readiness.
