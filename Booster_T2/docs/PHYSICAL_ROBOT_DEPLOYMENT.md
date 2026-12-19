# Physical Booster T2 deployment on Jetson Thor

The WSL Docker image is a development image. For Jetson Thor, build the Dockerfile on a native Ubuntu 24.04 ARM64 host or ARM64 builder. Copy the `Booster_T2` source tree, `compose.yaml`, and `docker/` to the Jetson, then build there. The project is bind mounted outside the container at `/workspace/Booster_T2`. Keep robot data and models in the mounted project tree or another persistent volume.

The current `compose.yaml` publishes only `127.0.0.1:8000` and mounts WSLg paths. Before deploying to the Jetson, adapt it to Jetson GPU, camera devices, robot Ethernet, DDS discovery, and the dashboard's intended local access path. Do not copy an amd64 image to ARM64. The Dockerfile includes ROS Kilted and development dependencies; it does not provide missing face models, the walking policy, camera calibration or robot credentials.

## Commissioning sequence

1. Review [native interfaces](BOOSTER_T2_NATIVE_INTERFACES.md). Prepare an ARM64 Docker build and the required offline assets if the Jetson has no network access. The [native onboard installation](physical_t2_onboard.md) and [native offline installation](physical_t2_offline.md) are separate options, not prerequisites for the container. Build the core and all ROS packages inside the Jetson container using [BUILD_AND_RUN_GUIDE.md](../../docker/BUILD_AND_RUN_GUIDE.md).
2. Verify ROS and SDK DDS domains, the correct Ethernet interface, camera RGB/depth/CameraInfo, head joint states, TF and odometry. Keep SDK motion disabled while inspecting these inputs.
3. Launch passive mapping using the physical launch documented in [physical_t2.md](physical_t2.md). Inspect the map and its database while an operator drives under the robot's normal controls.
4. Complete the physical commissioning and stop procedure in [physical_t2.md](physical_t2.md) before enabling SDK locomotion or exploration. Configure the dashboard with the same ROS domain as the robot graph.

The cart and virtual T2 examples in [Docker scenarios](DOCKER_SCENARIOS.md) are simulations; their successful run does not validate physical sensors or motion.
