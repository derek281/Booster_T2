# Dashboard Integration Guide

The Navigation tab's live occupancy-grid targets use the local simulation HTTP/socket path and are backed by the virtual walker's planner. The physical mapping view can show a physical map when configured, but consuming that map does not connect its buttons to physical_frontier. Physical frontier status/path/coverage are ROS outputs. Observe them in RViz and CLI today.

A future dashboard panel should bind explicit robot identity and launch mode, listen to frontier status/path/coverage and bridge status with freshness, and display command ownership and reason for inhibition. Start/cancel should use a verified, individually scoped backend contract with acknowledgement. The UI should never infer physical authorization from a preview readiness badge.

[simulation.py](../../Booster_T2/dashboard/backend/app/api/simulation.py) · [NavigationPage.tsx](../../Booster_T2/dashboard/frontend/src/pages/NavigationPage.tsx) · [physical_frontier.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/physical_frontier.py)

[Start here](00_START_HERE.md)
