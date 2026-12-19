# Install the project directly on the ARM64 Booster T2

This is a **native onboard installation procedure**, separate from the current bind-mounted Jetson container workflow in [the deployment guide](PHYSICAL_ROBOT_DEPLOYMENT.md). Its transfer bundle and native ROS commands need to be prepared on the target; the old `booster_t2_merged` example path is not the current WSL checkout.


This procedure installs the project as an application under the onboard
user's home directory. The first milestone is stationary RGB-D mapping
with the onboard computer doing the processing. Keep the factory
controller and camera services in place. The source bundle and included
AArch64 SDK archive have been checked on the PC. The native build and
runtime still need validation on your T2.

These steps build on the onboard operating system. For an ARM64 Jetson
container, use the separate [Docker build guide](docker_build.md). Its
image has an isolated Kilted overlay, both Booster SDKs, the dashboard,
and the perception environments.

## 1. Identify the onboard environment

Connect over Ethernet and use the SSH account and address assigned to your
T2. Booster's wired example uses `ssh booster@192.168.10.102`. Check the
address against your robot and use your own credentials.
[Booster T2 terminal connection](https://docs.booster.tech/docs/product-manual/t2/basic-operations/terminal-connection/)

In the onboard SSH terminal, run:

```bash
cat /etc/os-release
uname -m
dpkg --print-architecture
python3 --version
printf 'ROS_DISTRO=%s ROS_DOMAIN_ID=%s\n' "${ROS_DISTRO:-unset}" "${ROS_DOMAIN_ID:-unset}"
ls -1 /opt/ros
df -h "$HOME"
```

Record the robot firmware version from its settings. Match the bundle to
this environment. The project's Kilted Debian build targets Ubuntu 24.04
Noble. The ARM version requires `arm64` Debian packages and wheels with
tags compatible with the onboard Python and any GPU runtime the feature
uses. If the robot runs another Ubuntu or ROS release, stop at the
inventory and check compatibility before selecting a deployment. Kilted
Debian packages target Noble. A different onboard release requires a
separately validated build or runtime rather than changing the factory OS
to match the WSL PC.
[ROS 2 target platforms](https://github.com/ros-infrastructure/rep/blob/master/rep-2000.rst)
[Booster SDK quick start](https://docs.booster.tech/docs/developer-guide/cpp/quick-start/)

## 2. Transfer and verify the ARM64 source bundle

Transfer the current source checkout for the full physical dashboard and
body odometry features. The existing archive is a snapshot for passive
mapping. For that workflow, use the prepared archive in
`.booster-runtime/onboard-arm64/`. It includes the project ROS sources,
native C++ sources, AArch64 SDK archive, dashboard sources and this guide.
The Gazebo–MuJoCo desktop assets and personal motion datasets stay in the
PC checkout. The source archive does not include an installable ROS
overlay or the target's Debian dependencies.

```bash
cd "$HOME/Booster_T2"
read -r -p 'Robot SSH destination (user@address): ' T2_SSH
cd .booster-runtime/onboard-arm64
archive=Booster_T2_onboard_arm64_source.tar.gz
sha256sum -c "$archive.sha256"
ssh "$T2_SSH" 'mkdir -p ~/t2-onboard/incoming ~/t2-onboard/src ~/t2-onboard/packages/debs'
scp "$archive" "$archive.sha256" "$T2_SSH:t2-onboard/incoming/"
```

In the robot SSH terminal, verify the transfer before extracting. The
example assumes this is a fresh `~/t2-onboard/src` directory.

```bash
cd "$HOME/t2-onboard/incoming"
archive=Booster_T2_onboard_arm64_source.tar.gz
sha256sum -c "$archive.sha256"
tar -xzf "$archive" -C "$HOME/t2-onboard/src"
bash "$HOME/t2-onboard/src/Booster_T2/tools/onboard_arm64_preflight.sh"
```

The preflight checks the target and reports missing ROS packages without
installing anything. A nonzero exit identifies an incompatible environment
or missing prerequisites. Save the output for your dependency inventory.

## 3. Install missing compatible dependencies offline

In the robot SSH terminal, use Bash. If the required packages are already
installed, skip the apt transaction.

The local ARM64 Debian inventory includes colcon and several Kilted ROS
packages. The audited folder lacked RTAB-Map and `cv_bridge` for mapping
and Nav2 for route preview. RViz2 can stay on the PC. Check the preflight
output to see which dependencies your T2 already has. Resolve missing
packages and their dependencies on a staging system that matches the
target OS and architecture. Transfer the resulting curated ARM64 bundle to
`~/t2-onboard/packages/debs/`. The available Revo2 ARM64 Python 3.12 wheels
are for the hand SDK environment. Perception runtimes need their own wheels
and model assets.

For the first mapping install, check `ros-kilted-rtabmap-launch`,
`ros-kilted-rtabmap-slam`, `ros-kilted-rtabmap-odom`,
`ros-kilted-rtabmap-sync`, `ros-kilted-rtabmap-util`,
`ros-kilted-cv-bridge`, `ros-kilted-message-filters`,
`ros-kilted-robot-state-publisher`, and
`python3-colcon-common-extensions` along with the ROS Kilted and TF
dependencies. Add `ros-kilted-nav2-planner`, `ros-kilted-nav2-navfn-planner`,
and `ros-kilted-nav2-lifecycle-manager` for the navigation preview.

Use the [local APT repository procedure](physical_t2_offline.md#2-set-up-apt-for-a-large-offline-bundle)
with the ARM64 repository and replace its example package list with the
specific missing packages from your preflight. Preview the transaction on
the robot before applying it. Ubuntu 24.04 compatibility alone does not
make an AMD64 deb or wheel usable on the ARM64 T2.

Keep the existing vendor controller, camera drivers, core system and GPU
packages intact. Use a fresh terminal for the project and source one ROS
distribution.

For SLAM, check that the target has a compatible ROS installation, colcon,
RTAB-Map and TF. Add Nav2 for route preview. The passive mapping run uses
`rviz:=false` onboard, and desktop visualization can run on the PC.
Gazebo and MuJoCo are separate PC simulation workflows.

Rerun `onboard_arm64_preflight.sh` after installing the missing packages.
Proceed to the build when it confirms the compatible runtime and mapping
prerequisites are present.

## 4. Build the onboard ROS overlay

The commands below assume the robot has a compatible Kilted installation.

```bash
export T2_ROOT="$HOME/t2-onboard/src/Booster_T2"
source /opt/ros/kilted/setup.bash
cd "$T2_ROOT/ros2_ws"

colcon --log-base log-onboard build --symlink-install \
  --build-base build-onboard --install-base install-onboard \
  --packages-select booster_t2_slam

source install-onboard/local_setup.bash
ros2 pkg prefix booster_t2_slam
ros2 pkg prefix rtabmap_slam
ros2 launch booster_t2_slam physical_robot.launch.py --show-args
```

Use the target's system Python to build. Transfer source and model assets
instead of reusing WSL's `build/`, `install/` or virtual environments.

## 5. Validate the stationary robot before mapping

Match the robot camera's ROS domain and DDS profile. Check the actual
published topic names and the TF chain rather than assuming they match a
simulation. The defaults below can be overridden with the flags shown
by `t2_sensor_preflight.py --help`.

```bash
ros2 topic list --no-daemon -t
python3 "$T2_ROOT/tools/t2_sensor_preflight.py" --timeout 20
```

Verify aligned depth, matching CameraInfo and acquisition timestamps.
Check the transform from the verified tracking frame to the camera optical
frame. With a moving head, the transform must account for measured joint
angles at the image timestamps. For TF odometry, also verify the tracking
frame has a valid odometry transform. See the detailed
[physical bring-up guide](physical_t2.md#7-start-live-rgb-d-mapping) and
[Booster T2 camera documentation](https://docs.booster.tech/docs/developer-guide/cpp/low-level-topics/cameras/t2/camera-hardware/).

## 6. Start the first map on the onboard computer

Use the frame names and topics you verified. The example below assumes
the onboard graph provides `odom → base_footprint → camera optical frame`
and the project default camera topics. If the verified setup uses
different names or needs RGB-D odometry, use the shared launch overrides
from the physical guide.

```bash
mkdir -p "$HOME/t2-onboard/maps"
database="$HOME/t2-onboard/maps/onboard_$(date +%Y%m%d_%H%M%S).db"
ros2 launch booster_t2_slam physical_robot.launch.py \
  rviz:=false frame_id:=base_footprint odom_frame_id:=odom odometry:=tf \
  database_path:="$database"
```

Check `/rtabmap/info`, `/rtabmap/map` and `/rtabmap/cloud_map` from another
terminal. A PC with working ROS discovery on the same local network and
ROS domain can open RViz while the T2 performs mapping onboard. Stop the
first run with Ctrl+C and confirm the database was saved under
`~/t2-onboard/maps/`.

## 7. Add optional features one at a time

- **Route preview.** Add the matching Nav2 packages and run
  [physical navigation preview](physical_t2.md#preview-click-to-walk-on-the-physical-map).
  Start with an observed goal on the 2D map. The launch outputs a path.
- **Perception.** Copy the perception package, approved models and
  compatible wheels, add the package to the colcon build and run its
  test fixture. Use a separate venv and install wheels with
  `pip --no-index --find-links`. See the [project guide](project_guide.md).
- **Native SDK and ROS bridge.** Transfer the relevant project sources,
  vendored SDK and ROS interfaces. Verify SDK compatibility with the
  onboard firmware. The repository selects the ARM64 SDK archive under
  `sdk/booster_robotics_sdk/lib/aarch64/`. Build `booster_t2_core` in
  `Booster_T2/build/` before colcon builds the C++ bridge, then validate
  telemetry and the read-only probe. See the [native and ROS build steps](project_guide.md#1-build-the-ros-workspace-on-ubuntu-2404-or-wsl).
- **Booster Python SDK.** If running standalone Python SDK programs
  onboard, use the ARM64 wheel compatible with the native OS and Python
  version. For Ubuntu 24.04 with Python 3.12, see the
  [native offline Python SDK setup](physical_t2_offline.md#install-the-booster-python-sdk-on-a-native-host-when-needed).
- **Dashboard.** Start the UI on the PC for initial commissioning.
  It can read ROS data over the local network with matching settings.
  Moving the dashboard onto the board is optional and requires a matching
  wheelhouse and frontend build. See the [dashboard guide](dashboard_guide.md).

An onboard map, a route preview and physical motion are separate acceptance
checks. The current physical preview does not execute the route. Autonomous
obstacle avoidance in an unknown environment and 25 cm stair traversal
still need a hardware motion and terrain workflow with supervised
validation. Read the [Booster safety instructions](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)
before commissioning movement.
