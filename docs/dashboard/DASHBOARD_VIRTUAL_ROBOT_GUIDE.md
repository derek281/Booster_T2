# Virtual Booster T2 dashboard guide

Run commands on the WSL host from `~/Booster_T2`, which contains `compose.yaml`. The project is mounted at `/workspace/Booster_T2` inside the `dev` container. ROS Kilted is installed in the container.

The walking T2 simulator needs the Booster Deploy checkout, `t2_walk.pt`, and a Python environment with its PyTorch and MuJoCo dependencies. These are not supplied by the current Compose mount. See [Docker scenarios](../../Booster_T2/docs/DOCKER_SCENARIOS.md#virtual-booster-t2-slam-with-dashboard) before starting the walker. The cart SLAM simulator is available separately and does not simulate T2 walking.

Build the project and frontend with the [Docker build guide](../../docker/BUILD_AND_RUN_GUIDE.md). For a dashboard using simulated ROS data, start this in one WSL terminal:

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && cd /workspace/Booster_T2/dashboard/backend && DASHBOARD_MOCK_MODE=false DASHBOARD_PROFILE=simulation_ros /opt/dashboard/bin/python -m uvicorn app.main:app --no-proxy-headers --host 0.0.0.0 --port 8000'
```

Open <http://localhost:8000>. In another WSL terminal, start the verified walking runner from the Docker scenarios guide. Use the same `ROS_DOMAIN_ID` in both terminals. Check camera and map topics with `ros2 topic list` inside the container if a panel is empty. The dashboard can show only data that the runner actually publishes.

[Complete dashboard guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
