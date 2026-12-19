# WSL development on Ubuntu 24.04 with ROS 2 Kilted

From the repository root in WSL, run `./docker/start.sh`. Enter your WSL
sudo password in the terminal if Docker requires it. The script builds the
image, starts the service, compiles the core and ROS workspace, checks imports
and opens a shell. The first build needs internet access.

The inner Booster_T2 directory is mounted at /workspace/Booster_T2.
Edits and build outputs persist on WSL with UID and GID 1000. Rebuild changed
C++ or ROS packages by running the script again. Exclude build, install, log,
node_modules and virtual environments when transferring source to ARM64.

To start the mock dashboard from the container shell, run

```bash
cd dashboard/frontend
npm ci && npm run build
cd ../backend
/opt/dashboard/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open http://127.0.0.1:8000 on your PC. Docker publishes this port only on
host loopback. This setup does not enable GPU passthrough, GUI forwarding,
optional ML models or physical robot access.

Exit the shell with `exit`. From WSL, use `docker compose exec dev bash`
to return or `docker compose down` to stop and remove the container.
Prefix those commands with `sudo` if required.

The development image includes ROS 2 Kilted Desktop, RViz, Gazebo integration,
RTAB-Map, Nav2, OpenCV, image transport, and robotics build tools. It installs
Ultralytics, MediaPipe, and MuJoCo in /opt/vision. The C++ Booster SDK archive and robot models stay in the mounted project tree. The image copies the existing offline YOLO and OCR model files to `/opt/booster-t2/models/` at build time. Face and pose model weights are not bundled; place them in the bind-mounted project tree. No
local .deb or .whl bundle is present in this checkout, so Debian packages and
Python wheels are resolved from APT and PyPI when the image is built. The
separate Jetson ARM64 Dockerfile uses its own offline ARM64 package bundle.

See [BUILD_AND_RUN_GUIDE.md](BUILD_AND_RUN_GUIDE.md) for all package builds and launch commands.
