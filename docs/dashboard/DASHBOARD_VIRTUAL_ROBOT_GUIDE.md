# Virtual Booster T2 guide

Open two WSL terminals. The first starts the local dashboard backend and selects a ROS domain for simulated images/joints. The second starts the existing Gazebo/MuJoCo walking pipeline on the same domain and optional runtime directory. Reuse an existing built frontend or run the dashboard launcher to rebuild it.

```bash
cd "$HOME/booster_t2_merged"
ROS_DOMAIN_ID=150 DASHBOARD_PORT=8001   bash Booster_T2/dashboard/scripts/start_dashboard.sh --simulation-ros
```

```bash
cd "$HOME/booster_t2_merged"
ROS_DOMAIN_ID=150 GZ_PARTITION="t2_dashboard_$(date +%s)"   bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard
```

Open http://127.0.0.1:8001 and select Booster T2. Simulation shows four panels on desktop: head depth, head RGB, Gazebo, and robot controls. The controls panel includes the task field, automation, manual movement and simulator status. The Teleoperation tab also offers the virtual movement controls. Navigation shows head depth next to the occupancy-map controls. Automation enables the walker's autonomous profile. Manual drive uses hold-to-move. Navigation lets you set a free mapped point during the goal-enabled phase. The task box uses mapped task targets and only accepts requests when the simulated controller reports readiness.

Use --simulation for IPC-only operation without ROS in the backend. Other pages in that profile use explicitly mock telemetry. Start the simulated stationary scan with its existing simulation tools to see its status. Use Ctrl+C in the terminal owning each process. If sharing the computer, set the same short absolute BOOSTER_DASHBOARD_SIM_DIR in both terminals to isolate sockets and snapshots. For physical RViz, use the project's separately documented capture directory.

[Complete guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
