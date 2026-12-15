# Simulation Testing Guide

## What was validated here

The fresh test used pure grid calculations and real callback functions bound to fake objects with real ROS message classes. It created no ROS graph or SDK client. The existing dry-run C++ core binary ran. No fresh full-corridor Gazebo/MuJoCo run was required to reproduce the parser fault, and this report does not claim one.

## Reproduce simulation evidence

Use a simulator-only ROS domain, a dedicated Gazebo partition and a new database. First run the existing walker with automatic exploration and dashboard enabled, observe map and status, then repeat the test using click-to-walk for mapped target behavior. Inspect camera/TF rates, route progress, obstacle response, stop behavior, database persistence, and whether a route truly reveals new space.

The command below starts the existing simulator profile with visible windows. Run it on the development host only when no simulator is already using the dashboard runtime socket.

```bash
cd "$HOME/booster_t2_merged"
ROS_DOMAIN_ID=173 GZ_PARTITION="t2_explore_audit_$(date +%s)"   bash Booster_T2/tools/run_t2_walk.sh --gazebo --explore --dashboard
```

For regression evidence, record position, path, goal, clock and occupancy coverage at fixed intervals. Include no-frontier, blocked-door, stale-TF, depth-loss and cancellation scenarios. The pure preview test procedure and results are in the test report.

[run_t2_walk.sh](../../Booster_T2/tools/run_t2_walk.sh) · [run_t2_gazebo_walk.py](../../Booster_T2/tools/run_t2_gazebo_walk.py) · [t2_frontier_explorer.py](../../Booster_T2/tools/t2_frontier_explorer.py)

[Start here](00_START_HERE.md)
