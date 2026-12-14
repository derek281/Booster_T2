# Bring up the physical Booster T2 without internet access

Use the isolated Ubuntu development PC as the initial ROS and SLAM host.
The T2 and the PC communicate over their local Ethernet link. Internet
access is unnecessary for this link. The robot keeps its factory
controller and services. Start by verifying sensors and telemetry with
the robot stationary, then validate mapping. The historical Gazebo and
MuJoCo task demos remain separate from physical bring-up.

Use the vendor network and safety instructions with this guide.
[T2 wired connection](https://docs.booster.tech/docs/product-manual/t2/basic-operations/terminal-connection/) · [T2 safety instructions](https://docs.booster.tech/docs/product-manual/t2/getting-started/safety-warnings/)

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
find "$T2_DEBS" -maxdepth 1 -name '*.deb' -print | sort
find "$T2_WHEELS" -maxdepth 1 -name '*.whl' -print | sort
```

If a checksum manifest was supplied with the packages, verify it from
the bundle's root with `sha256sum --check SHA256SUMS`. Keep the
original package sets, manifests and SDK documentation on the isolated
machine for repeatable installs.

## 2. Install the local Debian packages

The passive SLAM host needs the matching ROS 2 Kilted runtime, Python ROS
packages, TF2, colcon, RTAB-Map and RViz2. Verify your bundle contains
the full dependency closure for anything missing. Gazebo is needed for
simulation on the computer and can stay out of the physical mapping
environment. The optional native SDK probe needs a C++ toolchain and CMake.

Inspect the package metadata and preview the transaction before making
changes. Use absolute paths when passing local files to apt.

```bash
T2_DEBS="$(realpath "$T2_DEBS")"
mapfile -d '' -t T2_LOCAL_DEBS < <(find "$T2_DEBS" -maxdepth 1 -type f -name '*.deb' -print0)
printf 'Local Debian packages: %s\n' "${#T2_LOCAL_DEBS[@]}"

for package in "${T2_LOCAL_DEBS[@]}"; do
  dpkg-deb -W --showformat='${Package} ${Version} ${Architecture}\n' "$package"
done

sudo apt-get -s --no-download install "${T2_LOCAL_DEBS[@]}"
```

Confirm the package list is nonempty and the architectures are
`amd64` (or `all`) for the WSL PC. For ARM64, use `arm64` or
`all`. Review apt's planned changes and the list of unmet
dependencies. If apt needs a missing package, obtain its matching
`.deb` and any transitive dependencies through your approved offline
transfer process, then repeat the preview. Onboard, also check that
the transaction preserves the vendor's existing controller packages.

Once the preview resolves successfully, apply the same transaction:

```bash
sudo apt-get --no-download install "${T2_LOCAL_DEBS[@]}"
dpkg --audit
source /opt/ros/kilted/setup.bash
ros2 pkg prefix rtabmap_launch
ros2 pkg prefix rtabmap_slam
ros2 pkg prefix rviz2
```

The procedure uses the local file set and already-installed packages.
It does not need an online apt index refresh.

## 3. Install Python wheels only for features that use them

The passive SLAM launch uses ROS 2 and the packaged RTAB-Map nodes. It
does not require BoosterOS or the Booster Python SDK installation.
If a separate tool needs the Python SDKs, use a local virtual environment
and its compatible wheelhouse. Use the robot firmware compatibility
documentation to select the SDK versions.

```bash
python3 -m venv --system-site-packages "$HOME/t2-offline-venv"
source "$HOME/t2-offline-venv/bin/activate"
python -m pip debug --verbose
```

If your verified bundle has these exact SDK versions and all required
dependencies, install from the wheelhouse. Retain local file names and
distribution versions in your commissioning record.

```bash
python -m pip --isolated install --no-index --only-binary=:all: \
  --find-links "$T2_WHEELS" 'boosteros==1.2.5' 'booster_robotics_sdk_python==1.6.5'
python -m pip check
```

A missing compatible wheel is a bundle problem to resolve before
deployment. Check architecture, Python tags and exact package version.
Apply the same local-wheel procedure for optional AI features only when
needed. Copy each feature's required model weights and assets with the
source. Test model loading on the isolated PC before using it live.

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
