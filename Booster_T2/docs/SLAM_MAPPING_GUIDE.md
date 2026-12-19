# Integrated RGB-D mapping in Docker

Build the image, core and ROS workspace using [BUILD_AND_RUN_GUIDE.md](../../docker/BUILD_AND_RUN_GUIDE.md). Run Docker Compose on the WSL host from `~/Booster_T2`; run ROS Kilted inside the `dev` container. The source remains in the host checkout through the bind mount.

## Cart SLAM

```bash
cd "$HOME/Booster_T2"
sudo docker compose exec dev bash -lc 'source /opt/ros/kilted/setup.bash && source /workspace/Booster_T2/ros2_ws/install/local_setup.bash && export ROS_DOMAIN_ID=20 GZ_PARTITION=t2_cart_20 && ros2 launch booster_t2_slam simulation.launch.py gazebo_gui:=false rviz:=false keyboard:=false odometry:=gazebo database_path:=/workspace/Booster_T2/data/cart-map.db'
```

Create `Booster_T2/data` on the host first if absent. For WSLg GUI use `gazebo_gui:=true rviz:=true` after verifying display access. The cart uses Gazebo pose and articulated head TF. Its `/odom` wheel estimate is available for comparison. Stop with Ctrl+C and allow RTAB-Map to flush the database. Start with a new database for a fresh map. See the [SLAM package guide](../ros2_ws/src/booster_t2_slam/README.md).

## Dashboard and virtual T2

For cart plus dashboard, walking virtual T2, and walking virtual T2 plus dashboard, follow [Docker scenarios](DOCKER_SCENARIOS.md). The walking simulator needs a policy and other assets that are not in this image. The cart is a surrogate and should not be described as a walking virtual T2.

## Physical RGB-D mapping

Use [physical deployment](PHYSICAL_ROBOT_DEPLOYMENT.md) after verifying real RGB, aligned depth, CameraInfo, TF and odometry. Start passive mapping before motion control. The WSL Compose configuration does not connect to a physical robot by itself.
