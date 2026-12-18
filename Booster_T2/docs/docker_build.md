# Build the Booster T2 Docker environments

| Dockerfile | What it builds | Architecture |
| --- | --- | --- |
| [Dockerfile.jetson](../Dockerfile.jetson) | Ubuntu 24.04 with ROS 2 Kilted, Gazebo Ionic, RViz2, Nav2, RTAB-Map, YOLO, MediaPipe, MuJoCo retargeting, the Booster C++ SDK, ROS bridge, and dashboard | ARM64 |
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
    │   └── *.whl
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
  MuJoCo, and their dependencies. Use Linux ARM64 wheels for compiled
  packages and Python 3.12-compatible tags. The two AI environments use
  NumPy 1.x for the packaged ROS `cv_bridge`. Keep wheel versions that
  resolve with `numpy<2`. The build creates the venvs inside the container.
- **Models and data.** The project already supplies its YOLO detection weights in
  `ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/`. Supply the two
  pose models shown above. Copy any personal datasets you intend to use.
  The container reads them under `/opt/t2-assets/datasets/`.
- **SDK.** Keep the vendored ARM64 Booster archive and headers in
  `sdk/booster_robotics_sdk/`. The Dockerfile compiles the project and
  bridge from source.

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

The inspection must print `linux/arm64`. Transfer the archive and current
project with its populated `offline/` directories and `frontend/dist/` to
the lab. Docker Engine and BuildKit must already be available on the Jetson.
Keep the base archive outside the project build context to avoid sending it
to the builder a second time.

## 2. Build on the offline Jetson

Run from the transferred project directory. The example uses a project
checkout under the Jetson user's home directory and an archive in the home
directory. Adjust the paths if you stored them elsewhere.

```bash
cd "$HOME/booster_t2_merged/Booster_T2"
uname -m
docker load -i "$HOME/booster-ubuntu24.04-arm64.tar"
docker image inspect --format '{{.Os}}/{{.Architecture}}' booster-ubuntu24.04-arm64:local

test -s offline/debs/Packages.gz
test -s offline/assets/models/pose_landmarker_lite.task
test -s offline/assets/models/yolov8n-pose.pt
test -s dashboard/frontend/dist/index.html

DOCKER_BUILDKIT=1 docker build \
  --platform linux/arm64 --pull=false --network none \
  --build-arg BASE_IMAGE=booster-ubuntu24.04-arm64:local \
  --build-arg BUILD_JOBS=2 \
  -f Dockerfile.jetson -t booster-t2-jetson:24.04 .
```

Expect `aarch64` from `uname -m`. The Dockerfile checks the container's Ubuntu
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
docker run --rm booster-t2-jetson:24.04 bash -ec '
  source /opt/ros/kilted/setup.bash
  source "$BOOSTER_ROS_INSTALL/local_setup.bash"
  gz sim --versions
  for pkg in booster_t2_slam nav2_planner booster_t2_perception \
    booster_t2_retarget booster_t2_sim2real booster_t2_ros_bridge; do
    ros2 pkg prefix "$pkg"
  done
'
```

### Gazebo cart, SLAM, navigation, and dashboard

The image runs Gazebo headless by default. Use the dashboard to see the
camera feeds and occupancy map. For Gazebo or RViz desktop windows,
provide an authorized X11 display to the container and set
`T2_CART_GUI=true` or `T2_CART_RVIZ=true` respectively.

```bash
docker run --rm --init --network host \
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
docker run --rm --init --network host \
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
docker run --rm -it --init --network host -e ROS_DOMAIN_ID="$T2_CAMERA_DOMAIN" \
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

## 4. Build the full WSL filesystem snapshot

Use `Dockerfile.wsl2` on an AMD64 Docker host. The snapshot retains the
files inside the Ubuntu distribution, including its home directories,
SDKs, dependencies and venvs. Files in mounted Windows drives such as
`/mnt/d` are transferred separately. The container uses the Docker host's
kernel. Keep the archive and resulting image private because the
snapshot can contain credentials.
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
docker run --rm -it --platform linux/amd64 booster-wsl2:24.04
```

For native Jetson deployment, use the ARM64 build in section 2. The WSL
snapshot preserves AMD64 executables and cannot run natively on ARM64.
