# Physical Booster T2 monitoring guide

Use this only after the Jetson image, camera, DDS network, and robot interfaces have been commissioned as described in the [physical deployment guide](../../Booster_T2/docs/PHYSICAL_ROBOT_DEPLOYMENT.md). The WSL Compose configuration does not expose robot networking, cameras, or Jetson GPU devices by itself.

On the machine running the Jetson Compose service, verify the project overlay has been built and that real camera, IMU, odometry, and TF samples are present. Then start the monitoring dashboard from the directory containing `compose.yaml`:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && cd /workspace/Booster_T2/dashboard/backend && DASHBOARD_MOCK_MODE=false DASHBOARD_PROFILE=monitoring /opt/dashboard/bin/python -m uvicorn app.main:app --no-proxy-headers --host 0.0.0.0 --port 8000'
```

Set `ROS_DOMAIN_ID` for the actual robot graph in the Compose environment before starting the container. The configured port is published on host loopback only; open <http://localhost:8000> on that computer. Compare dashboard sensor freshness with `ros2 topic hz` and `ros2 topic echo --once` inside the same container. This profile is for observation; robot movement requires a separately commissioned control setup.

[Complete dashboard guide](BOOSTER_T2_COMPLETE_DASHBOARD_GUIDE.md)
