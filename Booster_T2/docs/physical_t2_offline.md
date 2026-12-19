# Bring up the physical Booster T2 without internet access

This is a **native offline installation procedure**, separate from the current WSL Compose service. Use [the deployment guide](PHYSICAL_ROBOT_DEPLOYMENT.md) for the Jetson container workflow and [the Docker guide](../../docker/BUILD_AND_RUN_GUIDE.md) for WSL. Run native ROS commands only on a host where ROS Kilted has been installed.


Use the isolated Ubuntu development PC as the initial ROS and SLAM host.
The T2 and the PC communicate over their local Ethernet link. Internet
access is unnecessary for this link. The robot keeps its factory
controller and services. Start by verifying sensors and telemetry with
the robot stationary, then validate mapping. The historical Gazebo and
MuJoCo task demos remain separate from physical bring-up.

Use the vendor network and safety instructions with this guide.
[T2 wired connection](https://docs.booster.tech/docs/product-manual/t2/basic-operations/terminal-connection/) · [T2 safety instructions](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)

## Choose the deployment

- **Jetson container.** Use the [Docker build guide](docker_build.md). Stage
  the ARM64 Ubuntu base archive, the indexed `Booster_T2/offline/debs/`,
  `offline/wheels/`, `offline/assets/`, and the prebuilt dashboard.
  The Dockerfile creates the ROS overlay, installs both Booster SDKs,
  and creates the backend and perception environments inside the image.
  Use the commands below to understand or prepare local inputs. The
  container installs its own packages during the build.
- **Native Ubuntu host.** Follow the remaining sections to install packages
  and build an overlay directly on a PC or a compatible onboard Ubuntu
  installation. Match the bundles to that host's architecture. See the
  [onboard guide](physical_t2_onboard.md) before installing on the T2.

## 1. Identify the offline target and package folders

Run these commands on the exact Linux environment that will run ROS.

```bash
cat /etc/os-release
uname -m
dpkg --print-architecture
python3 --version
python3 -m pip --version
```

On the WSL PC, Ubuntu 24.04, `amd64` and Python 3.12 are the expected
combination. A later ARM64/JetPack install must use packages built for
that processor, onboard OS release and Python ABI. Do not reuse the
workstation's native packages or copy its build or install overlay to the
T2. CMake selects the bundled native SDK archive for the build target.
The ARM64 build and passive ROS runtime still need validation with the
onboard firmware and matching ROS 2 packages.

Set paths to the project, the matching Debian package set, and the
matching Python wheelhouse. Use separate folders for the PC and for any
future onboard bundle.

```bash
read -r -e -p 'Path to local project checkout: ' T2_REPO
read -r -e -p 'Path to local Debian packages for this host: ' T2_DEBS
read -r -e -p 'Path to local Python wheels for this host: ' T2_WHEELS
cd "$T2_REPO"
git rev-parse --short HEAD
find "$T2_DEBS" -type f -name '*.deb' -print | wc -l
find "$T2_WHEELS" -type f -name '*.whl' -print | wc -l
```

If a checksum manifest was supplied with the packages, verify it from
the bundle's root with `sha256sum --check SHA256SUMS`. Keep the
original package sets, manifests and SDK documentation on the isolated
machine for repeatable installs.

## 2. Set up APT for a large offline bundle

APT can resolve dependencies and install packages offline when its source
is a local repository. With thousands of debs, index them once and request
only the packages for the features you are deploying. Keep separate Ubuntu
24.04 repositories for the PC architecture and onboard ARM64. Include
`Architecture: all` packages from the same release as needed. Verify the
bundle against its trusted checksum manifest before indexing and transfer.

### Prepare the index on staging

Put the debs under a single directory for one target. They can be in
subdirectories. Run this where `dpkg-scanpackages` (from `dpkg-dev`) is
available. Transfer the entire directory with its relative paths intact,
including `Packages.gz`. Repeat for ARM64 if building onboard.

```bash
(
  set -euo pipefail
  cd "$T2_DEBS"
  dpkg-scanpackages --multiversion . /dev/null | gzip -n > Packages.gz.tmp
  mv Packages.gz.tmp Packages.gz
)
```

### Use only that source on the offline target

Use a local path without spaces for the repository in this example. Set
`T2_DEBS` to the transferred repository on this target. The commands use
a separate source list and index directory. The machine's existing APT
sources are outside this configuration. The `trusted=yes` option applies
only to this local repository and relies on the bundle verification above.

```bash
T2_DEBS="$(realpath "$T2_DEBS")"
test -r "$T2_DEBS/Packages.gz"
T2_APT_STATE="$(mktemp -d)"
chmod 755 "$T2_APT_STATE"
mkdir "$T2_APT_STATE/lists"
printf 'deb [arch=%s trusted=yes] file:%s ./\n' \
  "$(dpkg --print-architecture)" "$T2_DEBS" > "$T2_APT_STATE/sources.list"

T2_APT_OPTIONS=(
  -o "Dir::Etc::sourcelist=$T2_APT_STATE/sources.list"
  -o Dir::Etc::sourceparts=-
  -o "Dir::State::lists=$T2_APT_STATE/lists"
)
sudo apt-get "${T2_APT_OPTIONS[@]}" -o APT::Update::Error-Mode=any update
```

This `update` reads the USB or disk index via `file:`. Leave
`--no-download` off the indexed-repository install because APT must
acquire package files from that local source. For a small curated set,
absolute paths to individual debs with `--no-download` also work.

### Preview and install by package name

This example targets the PC running physical mapping and the dashboard.
The Kilted ROS base meta-package is useful on a fresh PC. On an existing
robot, start with the missing packages identified by the onboard preflight
and omit RViz2 if visualization runs on the PC. Use the same option array
and package list for the preview and the install.

```bash
T2_PACKAGES=(
  build-essential cmake python3-colcon-common-extensions python3-venv
  python3-numpy python3-scipy
  ros-kilted-ros-base ros-kilted-rtabmap-launch ros-kilted-cv-bridge
  ros-kilted-rtabmap-slam ros-kilted-rtabmap-odom ros-kilted-rtabmap-sync
  ros-kilted-rtabmap-util ros-kilted-rtabmap-viz
  ros-kilted-message-filters ros-kilted-tf2-ros ros-kilted-robot-state-publisher
  ros-kilted-rviz2
)

sudo apt-get "${T2_APT_OPTIONS[@]}" --no-remove -s install "${T2_PACKAGES[@]}"
# After reviewing the plan on this target:
sudo apt-get "${T2_APT_OPTIONS[@]}" --no-remove install "${T2_PACKAGES[@]}"
dpkg --audit
```

Review any planned upgrades, especially on the factory image. If the
preview reports a missing candidate or dependency, transfer the matching
deb and its dependencies, regenerate `Packages.gz`, and rerun the local
update and preview. Add the Nav2 planner packages only for the Nav2
preview workflow. Add `ros-kilted-ros-gz` for Gazebo on the PC. These
features have separate dependency sets.
[Ubuntu Noble APT sources reference](https://manpages.ubuntu.com/manpages/noble/man5/sources.list.5.html)

## 3. Install Python wheels only for features that use them

The passive SLAM launch uses ROS 2 and the packaged RTAB-Map nodes. It
does not require BoosterOS or the Booster Python SDK installation.
For the physical dashboard, install the project's backend requirements
and their transitive wheels. Use the target system Python with access to
ROS and Ubuntu's Python packages. Point `T2_WHEELS` to a flat directory
containing the compatible wheel set. Repeat `--find-links` if your wheels
are split across directories. pip resolves requested packages from the
wheelhouse without using an index.

```bash
cd "$T2_REPO/Booster_T2"
python3 -m venv --system-site-packages dashboard/backend/.venv
dashboard/backend/.venv/bin/python -m pip --isolated install \
  --no-index --only-binary=:all: --find-links "$T2_WHEELS" \
  -r dashboard/backend/requirements.txt
dashboard/backend/.venv/bin/python -m pip check
source /opt/ros/kilted/setup.bash
dashboard/backend/.venv/bin/python -c 'import fastapi, uvicorn, rclpy; import sensor_msgs.msg'
```

Match compiled wheels to the target CPU architecture and Python ABI.
A missing compatible wheel or model is a staging bundle problem. Verify
the separate perception environment with the intended model files before
transferring it. Transfer wheels and weights, then recreate the venv
locally. The C++ SDK control path needs the vendored native SDK archive
for the target. If you want the official Booster Python bindings on a
native host, use a separate venv with the correct wheel for that host.
`Dockerfile.jetson` already installs the ARM64 wheel in
`/opt/booster-sdk-python`. BoosterOS is a separate SDK and is unnecessary
for these launchers.

### Install the Booster Python SDK on a native host when needed

Use the Python 3.12 wheel that matches this machine's architecture.
The staged Jetson wheel is ARM64. Use an AMD64 wheel if running these
commands on an x86-64 PC.

```bash
python3 -m venv "$HOME/booster-sdk-python"
"$HOME/booster-sdk-python/bin/python" -m pip --isolated install \
  --no-index --only-binary=:all: --find-links "$T2_WHEELS" \
  'booster_robotics_sdk_python==1.6.5'
"$HOME/booster-sdk-python/bin/python" -m pip check
"$HOME/booster-sdk-python/bin/python" -c 'from booster_robotics_sdk_python import B1LocoClient, ChannelFactory'
```

These commands install the bindings and verify the import without opening
a robot connection.
[Official Booster Robotics SDK wheels](https://pypi.org/project/booster-robotics-sdk-python/1.6.5/#files)

### Transfer the matching dashboard frontend

Build `dashboard/frontend/dist/` on staging from the source revision
you will take into the lab.

```bash
cd "$T2_REPO/Booster_T2/dashboard/frontend"
npm ci
npm run build
```

Copy the entire `dist/` directory into the
same location in the offline checkout. Python wheels and debs do not
supply npm's dependency cache. Start in prebuilt mode to skip npm entirely.

```bash
export DASHBOARD_USE_PREBUILT=1
test -r "$T2_REPO/Booster_T2/dashboard/frontend/dist/index.html"
```

## 4. Build the passive SLAM package locally

Use a fresh terminal and the system Python for colcon. Build from source
with the ROS runtime already installed. The build uses a dedicated
overlay so it can coexist with the existing simulation workspace.

```bash
source /opt/ros/kilted/setup.bash
cd "$T2_REPO/Booster_T2/ros2_ws"
colcon --log-base log-offline build --symlink-install \
  --build-base build-offline --install-base install-offline \
  --packages-select booster_t2_slam
source install-offline/local_setup.bash
ros2 pkg prefix booster_t2_slam
ros2 launch booster_t2_slam physical_robot.launch.py --show-args
```

Build the native C++ telemetry probe on the **x86-64 PC** if desired.
This project target uses its vendored SDK and does not download during
the build. A future onboard build selects the ARM64 archive from the
same checkout and still needs validation against the installed firmware.

```bash
cd "$T2_REPO/Booster_T2"
cmake -S . -B build
cmake --build build --target booster_real_readonly_probe
```

## 5. Connect locally and validate read-only data

1. Follow the wired Ethernet settings shipped with your T2. Assign the
   host IP to the PC Ethernet adapter and check Linux's route to the
   robot. A working LAN route can coexist with outbound internet
   isolation.
2. Set `ROS_DOMAIN_ID` and the DDS middleware and profile to the
   settings for the robot's camera streams. Keep Gazebo in a different
   domain and remove an inherited localhost-only discovery setting in
   the hardware terminal if the vendor profile requires LAN discovery.
3. Check `ros2 topic list --no-daemon -t` and run
   `python3 tools/t2_sensor_preflight.py` from `Booster_T2`.
   Pass `--rgb-topic`, `--depth-topic` and `--camera-info-topic` to
   match the observed topics. Verify all three sample checks before
   mapping.
4. Run the optional SDK probe using the verified interface and SDK DDS
   domain. Positive low-state counts verify receipt. They do not prove
   that the robot exposes a ROS `nav_msgs/msg/Odometry` publisher.
5. Inspect the actual base and head TF, odometry type and camera
   timestamps. The vendor `Odometer` DDS message is planar and is not
   wire-compatible with ROS `Odometry`. Use the verified native ROS
   interface if present. Any missing physical state conversion or
   transform needs hardware validation before using external odometry.

The [detailed physical bring-up guide](physical_t2.md) gives commands,
expected output and failure checks for this stage.

## 6. Run and save the first map

In the offline hardware shell, source the overlay from step 4. Enter
the verified frame names and camera topics from step 5 before launching.
The following profile assumes the physical source owns the
`odom → base` transform. Use your measured frame IDs and a new database
path for each first mapping run.

```bash
mkdir -p "$HOME/.ros"
ros2 launch booster_t2_slam physical_robot.launch.py \
  frame_id:="${T2_BASE_FRAME:?Set the verified base frame}" \
  odom_frame_id:="${T2_ODOM_FRAME:?Set the verified odometry frame}" \
  rgb_topic:="${T2_RGB_TOPIC:?Set the verified RGB topic}" \
  depth_topic:="${T2_DEPTH_TOPIC:?Set the verified depth topic}" \
  camera_info_topic:="${T2_CAMERA_INFO_TOPIC:?Set the verified CameraInfo topic}" \
  rviz:=true database_path:="$HOME/.ros/physical_t2_$(date +%Y%m%d_%H%M%S).db"
```

If external odometry is unavailable, the official RGB-D odometry fallback
can be selected with `odometry:=rgbd`. Use a verified camera/body frame
and keep the fallback TF chain separate from any existing base-odometry
publisher. The physical launch consumes sensors and starts RTAB-Map.
It does not start a locomotion bridge or send motor commands.

Write down the installation bundle, project commit, network settings,
camera topic names, TF frames, decision on odometry source, and map
database location. Physical movement, autonomous navigation, hand
grasping, and speech sequences each require separate acceptance tests.


## 7. Start the physical dashboard

For dashboard navigation and guarded C++ SDK control, build the dedicated
`install-physical` overlay and native core using
[the physical bring-up guide](physical_t2.md#3-prepare-ros-2-and-the-project-on-the-computer).
Use the offline dependency steps above in place of its connected-host
package installation. The passive `install-offline` overlay in section 4
only builds SLAM. Bring the current checkout so it includes the dashboard
launcher, native body odometry adapter, and physical map-label integration.

```bash
cd "$T2_REPO"
DASHBOARD_USE_PREBUILT=1 bash Booster_T2/tools/run_t2_physical_dashboard.sh
```

The launcher starts with hardware motion disabled. In this mode verify
the live images, occupancy map, and route preview. Select the verified
odometry and camera frames using the
[body-motion setup](physical_t2.md#match-the-cart-controls-and-preserve-biped-body-motion).
For live labels, transfer the model weights and compatible perception
wheels as a separate feature bundle. If using Revo2, include the data
pointed to by the [setup directory's links](../revo2_setup/README.md)
when packing the project. Open the browser on the PC running
the physical dashboard backend.
