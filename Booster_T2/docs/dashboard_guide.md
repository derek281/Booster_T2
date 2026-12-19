# Booster T2 dashboard guide

The WSL Docker workflow is in [Docker scenarios](DOCKER_SCENARIOS.md). It covers dashboard alone, cart SLAM, virtual Booster T2 SLAM, face detection, YOLO, and their dashboard combinations. Build the image, ROS workspace and frontend first using [BUILD_AND_RUN_GUIDE.md](../../docker/BUILD_AND_RUN_GUIDE.md).

The repository is `~/Booster_T2` on the WSL host. Compose bind mounts `~/Booster_T2/Booster_T2` into `/workspace/Booster_T2` in the container. Run `sudo docker compose ...` on the host. Run `ros2`, `colcon`, Python and dashboard processes inside the container. Every new ROS shell needs `/opt/ros/kilted/setup.bash` and `/workspace/Booster_T2/ros2_ws/install/local_setup.bash`.

## Start the dashboard

From the WSL host, with the frontend built, run the live ROS dashboard:

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && cd /workspace/Booster_T2/dashboard/backend && DASHBOARD_MOCK_MODE=false DASHBOARD_PROFILE=monitoring /opt/dashboard/bin/python -m uvicorn app.main:app --no-proxy-headers --host 0.0.0.0 --port 8000'
```

Open <http://localhost:8000>. Check <http://localhost:8000/api/health>. Only the WSL host's loopback port 8000 is published by `compose.yaml`. The backend's local access middleware checks the browser Host header and Docker gateway. If it returns `LOCAL_ONLY`, use `localhost` on this computer and inspect the gateway handling in `dashboard/backend/app/local_only.py`.

For demonstration fixtures, run the same backend command with `DASHBOARD_MOCK_MODE=true DASHBOARD_PROFILE=demonstration` and without the ROS setup lines. For the walking simulation use `DASHBOARD_PROFILE=simulation_ros`. Start only one dashboard backend on port 8000 at a time.

## What the pages receive

| Page | Source |
| --- | --- |
| Overview and Sensors | ROS telemetry and discovered sensor topics in live profiles |
| Cameras | Discovered image topics; restrict with comma-separated `DASHBOARD_CAMERA_TOPICS` if needed |
| Navigation | Dashboard mapping namespace `/booster_t2/mapping`, or the virtual T2 runner's simulation navigation data |
| Perception | Dashboard perception runtime and configured models; standalone YOLO also publishes `/yolo/results` and `/yolo/image` |
| Simulation | Virtual T2 runner's captured windows and state when its assets and GUI are available |

A standalone cart SLAM launch publishes `/rtabmap/map`. That does not automatically populate the dashboard mapping runtime namespace. Inspect the cart grid directly with ROS tools if the dashboard mapping view is empty. A face or YOLO image topic appearing in Cameras does not establish that the corresponding Perception widget consumes its result topic.

## Cart and virtual robot

For cart SLAM alone or cart SLAM alongside the dashboard, follow [Docker scenarios](DOCKER_SCENARIOS.md#gazebo-slam-cart). The cart uses Gazebo stamped pose and an articulated head for RGB-D mapping. It is a simulator surrogate. The old `run_t2_cart_dashboard.sh` defaults to port 8003 and host Python paths, so its integrated dashboard needs separate compose and bind configuration.

The walking virtual T2 requires Booster Deploy and its `t2_walk.pt` policy, plus a compatible Python environment and WSLg for `--dashboard`. These assets are not in the current image. Follow [Docker scenarios](DOCKER_SCENARIOS.md#virtual-booster-t2-slam-with-dashboard) and [walking setup](mujoco_walking.md) before starting it.

## Perception

For [face detection with dashboard](DOCKER_SCENARIOS.md#face-detection-with-dashboard), supply the video and face models listed in [face_recognition.md](face_recognition.md). For [YOLO with dashboard](DOCKER_SCENARIOS.md#yolo-with-dashboard), run the bundled model on CPU in WSL unless a GPU runtime is configured. Check topic names inside the container with:

```bash
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && ros2 topic list | grep -E "image|face|yolo|rtabmap"'
```

## Physical robot

The physical Jetson workflow needs a native ARM64 image, real camera/TF/odometry data, SDK network access and robot commissioning. Follow [physical deployment](PHYSICAL_ROBOT_DEPLOYMENT.md). The WSL Compose file is a development setup; its local dashboard port and cart simulator do not establish physical robot readiness.
