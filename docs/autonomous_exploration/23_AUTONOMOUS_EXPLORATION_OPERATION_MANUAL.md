# Autonomous Exploration Operation Manual

In an unknown room, start from a small observed patch. A map with enough clear floor around the base can produce a route to a near-unknown doorway. RViz should show the path in map frame and the status should report preview. In a preview with a stationary physical robot, a proposed command will not change its pose; new observations or an offline event stream are needed to test replanning. If all separable known-free corridors are blocked by inflation, the status may say no reachable frontier even when the visual map has unknown areas.

In an isolated preview graph the start/cancel services can exercise state transitions. Check a cleared Path, zero preview Twist and “Exploration cancelled” after cancellation. On restart check which map database was selected, confirm publishers and ensure a new session cannot inherit an old physical authorization. Preserve final map and logs as separate evidence.

[Complete Physical Startup Guide](22_COMPLETE_PHYSICAL_STARTUP_GUIDE.md) · [Exploration Completion And Map Saving](25_EXPLORATION_COMPLETION_AND_MAP_SAVING.md) · [Complete Command Reference](31_COMPLETE_COMMAND_REFERENCE.md)



[Start here](00_START_HERE.md)
