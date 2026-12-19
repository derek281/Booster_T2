# Legacy offline Jetson and WSL snapshot build notes

For the **current WSL Docker Compose environment**, use [docker/BUILD_AND_RUN_GUIDE.md](../../docker/BUILD_AND_RUN_GUIDE.md). Its Dockerfile is [`docker/Dockerfile`](../../docker/Dockerfile), and its Compose file is [`compose.yaml`](../../compose.yaml). This page describes separate offline Jetson and WSL snapshot builds; its `$HOME/booster_t2_merged` paths and Dockerfile names do not describe the current Compose service. Verify those files and assets before using the legacy procedures.

| Dockerfile | What it builds | Architecture |
| --- | --- | --- |
| [Dockerfile.jetson](../Dockerfile.jetson) | Ubuntu 24.04 with ROS 2 Kilted, Gazebo Ionic, RViz2, Nav2, RTAB-Map, YOLO, MediaPipe, MuJoCo retargeting, both Booster Robotics SDKs, the ROS bridge, and the dashboard | ARM64 |
| [Dockerfile.wsl2](../Dockerfile.wsl2) | Your exported Ubuntu 24.04 filesystem with its installed packages, home directories, Python environments, and local project files | AMD64 |

## 1. Prepare the Jetson build on staging

### Build the dashboard frontend

Run this on the staging computer with Node.js, npm, and the project checkout.
The frontend output can be transferred to Jetson because it consists of web
assets. Use the same source revision for the Python backend and frontend.

```bash
cd "$HOME/booster_t2_merged/Booster_T2/dashboard/frontend"
npm ci
npm run build
test -s dist/index.html
```

### Prepare the offline build context

Use the `Booster_T2/` directory as the build context. Arrange your files as follows.

```text
Booster_T2/
├── Dockerfile.jetson
├── dashboard/frontend/dist/
│   └── index.html
└── offline/
    ├── debs/
    │   ├── Packages.gz
    │   └── *.deb
    ├── wheels/
    │   ├── booster_robotics_sdk_python-1.6.5-cp312-cp312-manylinux_2_34_aarch64.whl
    │   └── other required ARM64 or pure-Python wheels
    └── assets/
        ├── models/
        │   ├── pose_landmarker_lite.task
        │   └── yolov8n-pose.pt
        ├── pose_demo/           # Optional demo clips, including squat.mp4
        ├── face_video_demo/     # Optional clips and corridor portrait assets
        └── datasets/            # Optional BVH and other local datasets
```

- **Debs.** Use Ubuntu 24.04 Noble `arm64` and `all` packages. Include the
  dependencies needed on a clean Ubuntu base, including build tools and all
  ROS packages named in the Dockerfile. Packages already installed on your
  staging PC may still be missing from the container. Debs can be in
  subdirectories under `offline/debs`. See the
  [offline package guide](physical_t2_offline.md#2-set-up-apt-for-a-large-offline-bundle).
- **Wheels.** Put compatible wheels in one directory. Include the dashboard
  requirements, CPU Torch and matching TorchVision, Ultralytics, MediaPipe,
  MuJoCo, the Booster Robotics Python SDK, and their dependencies. Use
  ARM64 wheels for compiled packages and Python 3.12-compatible tags. The two AI environments use
  NumPy 1.x for the packaged ROS `cv_bridge`. Keep wheel versions that
  resolve with `numpy<2`. The build creates the venvs inside the container.
- **Models and data.** The build installs the project's `yolov8n.pt`,
  `yolov8n-seg.pt`, and `yolo26m-objv1-150.pt` from
  `ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/`. The dashboard
  uses `yolov8n.pt` for object detection. Stage `yolov8n-pose.pt` for
  dashboard pose and `pose_landmarker_lite.task` for MediaPipe before going
  offline. The build checks that all five weights are present in the image.
  Copy any personal datasets you intend to use. The container reads them under
  `/opt/t2-assets/datasets/`.
  [Ultralytics model release](https://github.com/ultralytics/assets/releases/tag/v8.3.0)
  · [Google MediaPipe pose model download](https://github.com/google-ai-edge/mediapipe-samples/blob/main/examples/pose_landmarker/ios/RunScripts/download_models.sh)
- **SDKs.** Keep the vendored ARM64 Booster archive, headers, and examples in
  `sdk/booster_robotics_sdk/`. The Dockerfile compiles the project and bridge
  against the C++ SDK. Stage
  `booster_robotics_sdk_python-1.6.5-cp312-cp312-manylinux_2_34_aarch64.whl`
  in `offline/wheels/`. The build installs it into
  `/opt/booster-sdk-python/` and checks the import. Use that environment's
  `bin/python` for Python SDK programs. If your firmware requires a different
  verified version, pass `--build-arg BOOSTER_PYTHON_SDK_VERSION=<version>`
  and provide the matching wheel. Copy the staged wheel with the offline
  bundle because `offline/` is excluded from Git.
  [Official Booster Robotics SDK wheels](https://pypi.org/project/booster-robotics-sdk-python/1.6.5/#files)

### Verify the staged Python SDK wheel

The ARM64 Python 3.12 wheel was staged in the current workspace. Run this
check from `Booster_T2/` before copying `offline/wheels/` to the lab.
The checksum is for the default SDK version, 1.6.5.

```bash
sdk_wheel=offline/wheels/booster_robotics_sdk_python-1.6.5-cp312-cp312-manylinux_2_34_aarch64.whl
printf '%s  %s\n' a949514f5f000f9a6a525b6541beb890828aa6d161333105a7941aeb4e45b24c "$sdk_wheel" |
  sha256sum --check
```

This verifies one wheel. The complete wheelhouse, the indexed deb bundle,
and the two pose models must also be present before the full build.

Once the debs are staged, generate the local package index on a machine with
`dpkg-scanpackages`. Preserve the relative paths in the deb directory when
transferring it. Rebuild the index whenever the deb contents change.

```bash
cd "$HOME/booster_t2_merged/Booster_T2"
(
  set -euo pipefail
  cd offline/debs
  dpkg-scanpackages --multiversion . /dev/null | gzip -n > Packages.gz.tmp
  mv Packages.gz.tmp Packages.gz
)
```

### Transfer the ARM64 Ubuntu base

On the connected staging machine, save the ARM64 base in a Docker archive.

```bash
docker pull --platform linux/arm64 ubuntu:24.04
docker tag ubuntu:24.04 booster-ubuntu24.04-arm64:local
docker image inspect --format '{{.Os}}/{{.Architecture}}' booster-ubuntu24.04-arm64:local
docker save -o booster-ubuntu24.04-arm64.tar booster-ubuntu24.04-arm64:local
```

The inspection must print `linux/arm64`. If it reports `linux/amd64`, fix the
base archive before transferring it. Transfer the archive and current
project with its populated `offline/` directories and `frontend/dist/` to
the lab. Docker Engine and BuildKit must already be available on the Jetson.
Keep the base archive outside the project build context to avoid sending it
to the builder a second time.

## 2. Build on the offline Jetson

Use the Jetson Docker daemon's default builder so the locally loaded image
is visible to it. Check `docker buildx ls` for the `docker` driver. The
`--network none` flag blocks network access for build commands. Base-image
resolution happens separately, so load and inspect the local tag first.
[Docker build options](https://docs.docker.com/reference/cli/docker/buildx/build/)

Run from the transferred project directory. The example uses a project
checkout under the Jetson user's home directory and an archive in the home
directory. Adjust the paths if you stored them elsewhere.

```bash
cd "$HOME/booster_t2_merged/Booster_T2"
docker load -i "$HOME/booster-ubuntu24.04-arm64.tar"
(
  set -e
  test "$(uname -m)" = aarch64
  test "$(docker image inspect --format '{{.Os}}/{{.Architecture}}' booster-ubuntu24.04-arm64:local)" = linux/arm64
  test -s offline/debs/Packages.gz
  test -s offline/wheels/booster_robotics_sdk_python-1.6.5-cp312-cp312-manylinux_2_34_aarch64.whl
  test -s offline/assets/models/pose_landmarker_lite.task
  test -s offline/assets/models/yolov8n-pose.pt
  test -s dashboard/frontend/dist/index.html

  DOCKER_BUILDKIT=1 docker build \
    --platform linux/arm64 --pull=false --network none \
    --build-arg BASE_IMAGE=booster-ubuntu24.04-arm64:local \
    --build-arg BUILD_JOBS=2 \
    -f Dockerfile.jetson -t booster-t2-jetson:24.04 .
)
```

Expect `aarch64` from `uname -m`. If you selected a different Python SDK
version, update the wheel check and pass
`--build-arg BOOSTER_PYTHON_SDK_VERSION=<version>` to this build.
The Dockerfile checks the container's Ubuntu
release, APT architecture, ROS package prefixes, and Python imports during
the build. It uses a local APT index and offline wheelhouse.
[Docker build options](https://docs.docker.com/reference/cli/docker/buildx/build/)

If APT reports a missing candidate or unmet dependency, add the matching debs
and regenerate the index. If pip cannot find a usable distribution, check
the Python tag and CPU architecture, then add the missing wheel or resolve
the incompatible versions on staging. If the build is killed while
compiling, retry with `--build-arg BUILD_JOBS=1`.

## 3. Verify the image and run the features

Check the image architecture and installed packages without starting a
simulation, dashboard, or robot control process.

```bash
docker image inspect --format '{{.Os}}/{{.Architecture}}' booster-t2-jetson:24.04
docker run --pull=never --rm --network none booster-t2-jetson:24.04 bash -ec '
  source /opt/ros/kilted/setup.bash
  source "$BOOSTER_ROS_INSTALL/local_setup.bash"
  gz sim --versions
  /opt/booster-sdk-python/bin/python -c "from booster_robotics_sdk_python import B1LocoClient, ChannelFactory"
  for pkg in booster_t2_slam nav2_planner booster_t2_perception \
    booster_t2_retarget booster_t2_sim2real booster_t2_ros_bridge; do
    ros2 pkg prefix "$pkg"
  done
'
```

### Paths inside the Jetson image

| Component | Container path |
| --- | --- |
| Project | `/opt/Booster_T2` |
| ROS 2 overlay | `/opt/Booster_T2/ros2_ws/install-physical` |
| Booster C++ SDK headers, archive, and examples | `/opt/Booster_T2/sdk/booster_robotics_sdk` |
| Booster Python SDK interpreter | `/opt/booster-sdk-python/bin/python` |
| Dashboard backend interpreter | `/opt/Booster_T2/dashboard/backend/.venv/bin/python` |
| YOLO interpreter | `/opt/t2-yolo/bin/python` |
| MediaPipe and MuJoCo interpreter | `/opt/t2-pose/bin/python` |
| Staged models and datasets | `/opt/t2-assets` |
| Prebuilt frontend | `/opt/Booster_T2/dashboard/frontend/dist` |
| Maps, ROS logs, and dashboard state | `/data`, persisted through the named volumes below |

Use the Python SDK interpreter for standalone Booster Python SDK scripts.
The dashboard uses its backend interpreter and sends guarded motion
commands through the ROS bridge linked against the C++ SDK. The Python SDK
import check does not contact the physical robot.

### Gazebo cart, SLAM, navigation, and dashboard

The image runs Gazebo headless by default. Use the dashboard to see the
camera feeds and occupancy map. For Gazebo or RViz desktop windows,
provide an authorized X11 display to the container and set
`T2_CART_GUI=true` or `T2_CART_RVIZ=true` respectively.

```bash
docker run --pull=never --rm --init --network host \
  -v booster-cart-data:/data \
  -e ROS_DOMAIN_ID=203 -e GZ_PARTITION=t2_jetson_cart -e DASHBOARD_PORT=8003 \
  booster-t2-jetson:24.04 bash tools/run_t2_cart_dashboard.sh
```

Open `http://127.0.0.1:8003` on the Jetson. Enable **Detections** or
**Pose Skeletons** in the dashboard for its YOLO inference. The named volume
keeps the databases under `/data/ros` after the container exits.

### Physical T2 dashboard and SLAM

Use the robot's verified ROS domain and DDS configuration. This first run
uses the physical launch's default RGB-D odometry and keeps motion disabled.
Pass your robot's verified topics or frame names when they differ from
the defaults. See the [physical T2 guide](physical_t2.md).

```bash
read -r -p 'Robot ROS domain ID: ' T2_ROS_DOMAIN
docker run --pull=never --rm --init --network host \
  -v booster-physical-data:/data -e ROS_DOMAIN_ID="$T2_ROS_DOMAIN" \
  booster-t2-jetson:24.04
```

Open `http://127.0.0.1:8000` on the Jetson. To view it from your lab PC
while keeping the physical backend on the Jetson's loopback address,
use a local SSH tunnel if SSH is available.

```bash
read -r -p 'Jetson SSH destination (user@address): ' T2_JETSON_SSH
ssh -N -L 8000:127.0.0.1:8000 "$T2_JETSON_SSH"
```

With the tunnel open, browse to `http://127.0.0.1:8000` on the lab PC.
Verify live RGB, depth, and map data before using the guarded motion path.

### 33-point pose and MuJoCo BVH retargeting

Open a shell in the container. To attach to an existing cart or live
camera stream, use host networking and match that stream's ROS domain.
For cart input, enter `203` when using the configuration above.

```bash
read -r -p 'Camera ROS domain ID: ' T2_CAMERA_DOMAIN
docker run --pull=never --rm -it --init --network host -e ROS_DOMAIN_ID="$T2_CAMERA_DOMAIN" \
  booster-t2-jetson:24.04 bash
```

Inside the container, source ROS and the project overlay.

```bash
source /opt/ros/kilted/setup.bash
source "$BOOSTER_ROS_INSTALL/local_setup.bash"
```

Run MediaPipe on the live head camera with its ROS image viewer disabled.

```bash
ros2 launch booster_t2_perception human_pose.launch.py \
  'video_path:=' camera_topic:=/boostercamera/head/rgb viewer:=false
```

Run a BVH retarget preview from a clip already copied into the image.
Use a second shell or stop the pose launch before running this example.

```bash
find /opt/t2-assets/datasets -type f -iname '*.bvh' | head
read -r -e -p 'BVH clip path inside the container: ' T2_BVH
ros2 launch booster_t2_retarget bvh_retarget.launch.py \
  bvh_path:="$T2_BVH" mode:=whole viewer:=false \
  python_executable:=/opt/t2-pose/bin/python \
  model_path:=/opt/Booster_T2/assets/booster_assets/robots/T2/T2_31dof/T2_31dof.xml
```

## 4. Offline acceptance check before going to the lab

Run the build on the actual Jetson with internet disconnected and its local
base image loaded. Build without a previous image build cache if you are
validating the bundle from scratch. Do a container smoke check without any
network, then reconnect only the local robot network for physical ROS
discovery. ROS and the dashboard use local communications during operation.

| Check | Pass condition |
| --- | --- |
| Offline APT | The image builds on a clean ARM64 base with the local `Packages.gz` and the complete tree of debs. |
| Python wheels | The build installs all four environments with `--no-index` and passes their ROS, vision, and MuJoCo import checks. |
| Dashboard | The complete `dist/` loads. An offline npm cache is needed only if rebuilding the frontend in the lab. |
| Perception data | Local YOLO detection, YOLO pose, and MediaPipe weights load and process a test frame. Bring any additional face models or demo inputs for features you plan to use. |
| Virtual T2 walker | The separate Booster Deploy checkout, walking policy, Python environment, and Gazebo/RViz display pass the [walker runbook](offline_runbook.md#3-gazebo-virtual-booster-t2-with-slam-and-dashboard). |
| Physical T2 | On the isolated local LAN, live images, TF, odometry, and maps work with motion disabled. Commission guarded walking separately. |
| WSL snapshot | The AMD64 filesystem tar imports on the intended Docker host. Bring any files from Windows mounts separately. |

The Dockerfiles define local-only installation paths. A package list or an
existing WSL install cannot establish that the Jetson bundle resolves.
The lab build and test-frame checks are the acceptance tests.

## 5. Build the full WSL filesystem snapshot

Use `Dockerfile.wsl2` on an AMD64 Docker host. The snapshot retains the
files inside the Ubuntu distribution, including its home directories,
SDKs, dependencies and venvs. Files in mounted Windows drives such as
`/mnt/d` are transferred separately. The container uses the Docker host's
kernel. Keep the archive and resulting image private because the
snapshot can contain credentials. Keep the archive in its separate private
build context and off source-control remotes. The offline Docker runtime must
already be installed on the AMD64 machine that will import or run it.
[WSL export reference](https://learn.microsoft.com/en-us/windows/wsl/basic-commands#export-a-distribution)

From Windows PowerShell, confirm the distribution name, create a private
working folder, and export a tar. Copy `Booster_T2/Dockerfile.wsl2` into the
same folder. The Dockerfile defaults to the existing `goshawk` account.

```powershell
wsl --list --verbose
New-Item -ItemType Directory -Force "$env:USERPROFILE\wsl-docker"
wsl --export Ubuntu-24.04 "$env:USERPROFILE\wsl-docker\wsl-rootfs.tar"
Set-Location "$env:USERPROFILE\wsl-docker"
docker build --platform linux/amd64 --network none -f Dockerfile.wsl2 -t booster-wsl2:24.04 .
docker run --pull=never --rm -it --platform linux/amd64 booster-wsl2:24.04
```

For native Jetson deployment, use the ARM64 build in section 2. The WSL
snapshot preserves AMD64 executables and cannot run natively on ARM64.
