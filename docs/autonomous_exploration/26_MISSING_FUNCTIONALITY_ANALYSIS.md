# Missing Functionality Analysis

| Severity | Evidence-backed issue | Required resolution |
|---|---|---|
| High | Reproduced malformed map array raises ValueError at reshape | Reject dimensions/length/invalid representations and clear stale route state safely |
| High | Preview returns before physical depth or permit checks | Add explicit would-execute status under all gates in an offline-only mock, with no bridge forwarding |
| High | SDK stop, communication loss, reconnect and hardware gait response unavailable | Establish monitored firmware/link behavior and supervised validation |
| High | Central depth gate has limited FOV and samples | Add verified hazard sensing and scoped route exclusions |
| High | Publisher count and Bool permits are weak ownership evidence | Single controller owner with a leased, fault-latched arbitration layer |
| Medium | Rotated map origin explicitly rejected | Document the contract or implement and test both directions of the transform |
| Medium | No physical frontier clusters, failure memory across runs or terminal completion | Build deterministic ranking, retry and completion state |
| Medium | Separate Nav2 planner preview, no physical Nav2 execution graph | Decide whether to keep the custom controller or implement verified Nav2 controller handoff |
| Medium | Exploration wrapper does not expose database_path despite older guide suggestion | Keep split launch or forward documented arguments in authorized change |
| Medium | Target manifest declares NumPy/SciPy but the inspected ARM64 manifest lacks SciPy | Resolve and provision target dependencies with ARM64 closure |
| Medium | Existing dashboard simulator controls can be mistaken for physical navigation | Add explicit physical monitoring, acknowledgement, owner and stale-state reporting |

[Additional Code Implementation Guide](27_ADDITIONAL_CODE_IMPLEMENTATION_GUIDE.md) · [Offline Installation Guide](28_OFFLINE_INSTALLATION_GUIDE.md) · [Physical Validation Checklist](30_PHYSICAL_VALIDATION_CHECKLIST.md)

[physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py) · [physical_exploration.launch.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py) · [package.xml](../../Booster_T2/ros2_ws/src/booster_t2_slam/package.xml)

[Start here](00_START_HERE.md)
