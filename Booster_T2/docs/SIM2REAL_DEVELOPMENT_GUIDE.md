# Sim2Real bringup in Docker

Build the image and workspace using [the Docker guide](../../docker/BUILD_AND_RUN_GUIDE.md). Run Docker commands on the WSL host from `~/Booster_T2`. The project is mounted at `/workspace/Booster_T2` and ROS Kilted is inside the container.

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 launch booster_t2_bringup full_system.launch.py --show-args'
```

For integrated SIM bringup:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && export ROS_DOMAIN_ID=20 GZ_PARTITION=booster_integrated_sim && ros2 launch booster_t2_bringup full_system.launch.py mode:=SIM gazebo_gui:=false enable_rviz:=false keyboard:=false enable_auto_scan:=true motion_directory:=/workspace/Booster_T2/data/motions'
```

GUI windows require a working WSLg display. For the cart use [the cart scenario](DOCKER_SCENARIOS.md#cart-slam); integrated bringup uses a separate simulator and may require additional assets. Virtual T2 walking requires the Booster Deploy policy described in [mujoco_walking.md](mujoco_walking.md).

Use a separate ROS domain for physical SHADOW or REAL. Start SHADOW with `enable_slam:=false` to inspect sensor readiness. Verify robot networking and DDS using [the deployment guide](PHYSICAL_ROBOT_DEPLOYMENT.md) before physical launch.

Optional inference requires the selected model files in the bind-mounted project. Set `enable_perception:=true` and select `enable_yolo` or `enable_ocr` only after verifying their launch arguments and model paths.
