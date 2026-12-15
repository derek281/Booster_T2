# Practical debugging methods

Find the first producer–consumer boundary that loses evidence. In VS Code use Explorer to find the package, Go to Definition for implementation, Go to Declaration for the interface, Find All References and Call Hierarchy to explore known imports or compiled calls. Global search can locate a string remap that the language server misses.

| Read-only inspection command | What to learn and how to interpret it |
|---|---|
| rg --files Booster_T2/ros2_ws/src | Index files available in source. |
| rg -n 'create_subscription|image_callback' Booster_T2/ros2_ws/src | Locate endpoint declarations and callbacks. Dynamic endpoints need runtime corroboration. |
| git log --oneline -- PATH / git blame PATH | Compare changes and provenance. A worktree may differ from HEAD. |
| ros2 pkg list / ros2 pkg prefix PACKAGE / ros2 pkg executables PACKAGE | Discover installed packages, active prefix and wrappers. A missing entry can signal a stale overlay. |
| ros2 node list / ros2 node info NODE | Inspect discovered nodes and their reported interfaces. |
| ros2 topic list -t / ros2 topic info TOPIC --verbose | List names/types and identify endpoints/QoS. |
| ros2 topic echo TOPIC --once / ros2 topic hz TOPIC / ros2 topic bw TOPIC | Observe one message, sample rate and bandwidth. A probe can affect a constrained link. |
| ros2 interface show TYPE | Print fields and dependency types. |
| ros2 service list -t / ros2 service type SERVICE / ros2 action list -t | Inspect service and action interfaces without issuing a request. |
| ros2 param list NODE / ros2 param get NODE KEY / ros2 param dump NODE | Inspect runtime configuration and compare it to intended launch values. |
| ros2 launch PACKAGE FILE --show-args | Print launch arguments without launching the graph. |
| ros2 run tf2_ros tf2_echo map base_footprint | Observe the transform if both frames exist. |
| nm -C BINARY / readelf -h BINARY / ldd TRUSTED_BINARY | Inspect symbols, machine architecture and dynamic dependencies of trusted binaries. |

Illustrative result: one publisher and one subscriber on a camera topic can coexist with zero received frames if QoS is incompatible or source has paused. Measure actual samples. A stamped data transform can fail while a latest transform succeeds; inspect the observation-time window.

Use Python debugger breakpoints in an offline callback or pure function. Use C++ source breakpoints with debug symbols and compile_commands.json from the build for include settings. Stopping a realtime or live hardware loop changes its timing, so study breakpoints offline.
