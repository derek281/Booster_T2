# Dashboard source code guide

| File group | Role |
|---|---|
| frontend/src/app/routes.tsx, app/App.tsx | Route catalog and app-level telemetry/health setup |
| frontend/src/layouts/DashboardLayout.tsx | Shared shell, explicit runtime profile, stale and identity banners |
| frontend/src/pages | Feature composition and controls |
| frontend/src/hooks, stores | Polling, WebSocket lifecycle, identity checks, stale state and caches |
| frontend/src/services/apiClient.ts | Typed robot-scoped HTTP requests |
| backend/app/main.py, api/router.py | FastAPI lifespan, static assets and route composition |
| backend/app/services/container.py | App-owned services and runtime/adapter wiring |
| backend/app/robots/booster_t2/ros/ros_manager.py | One ROS context and executor; optional command publishers and observation bridges |
| backend/app/robots/booster_t2/ros/exploration_bridge.py | Bounded, passive OCR, exploration or simulated joint/scan samples |
| backend/app/api/simulation.py | Session/availability checks, frame/grid reads, simulation-only IPC |
| backend/app/services/retarget_library.py | Configured manifest validation, bounded metadata and local artifact names |
| tools/run_t2_gazebo_walk.py, dashboard_simulation_tasks.py | Simulation producer and control lifecycle |

Trace a Gazebo goal from SimulationNavigation's draft → the typed client → FastAPI simulation endpoint → scoped datagram → frontier planner → matching request ID, route and pose in controller status. The physical occupancy readings use a distinct mapping runtime. A frame named map on two different graphs is insufficient to overlay their paths.

Read native bridge CMake and source for actual types and SDK delegation. The dashboard launcher no longer owns those processes.

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
