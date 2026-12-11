# Booster T2 walking in MuJoCo

The simulation runs Booster Robotics' `t2_walk` policy on the project's
31-joint T2 model. The controller reads the robot's simulated state at 50 Hz,
runs the policy, and applies motor torques through MuJoCo. The demo walks
on a flat test floor. [Booster Deploy](https://github.com/BoosterRobotics/booster_deploy)

## Watch the walking demo

From the repository root, run:

```bash
bash Booster_T2/tools/run_t2_walk.sh
```

The T2 stands, walks forward, stops, turns left, and stands again. Close
the MuJoCo window to exit. Use `--headless` to run the same sequence without
a window and print travel and heading changes.

## Watch the T2 walk in the Gazebo corridor

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo
```

The T2 follows the same survey waypoints as the wheeled robot, including
the detours around the freestanding barriers. It visits the hardware,
both portraits, and the sports display. It crosses the west alley's
ramp, stops in front of the blocking desk, and returns to the start.
Allow about 12 minutes of simulation time for the full survey.

MuJoCo runs the walking policy and uses the corridor's collision geometry
for contacts. Contact with a solid obstacle stops the run. Gazebo renders
the synchronized T2 model and its head-mounted RGB-D camera. The survey
uses preset waypoints and simulated position feedback.

RViz opens with the following live displays:

| Display | ROS topic |
|---|---|
| RGB | `/boostercamera/head/rgb` |
| Depth | `/booster_t2/gazebo/depth_view` |
| Live RGB-D cloud | `/booster_t2/gazebo/cloud` |

Raw metric depth is available on `/boostercamera/head/depth`. The point
cloud uses the camera's optical frame. Close either window or
press Ctrl+C to end the demo. For a feed-only run, add `--headless` after
`--gazebo`.

## Drive the simulated T2 with ROS 2

```bash
bash Booster_T2/tools/run_t2_walk.sh --ros
```

In a second WSL terminal using the same ROS domain, run:

```bash
source /opt/ros/kilted/setup.bash
ros2 topic pub -r 10 /booster_t2/mujoco/cmd_vel geometry_msgs/msg/Twist \
  '{linear: {x: 0.4}}'
```

Use `angular: {z: 0.5}` for a left turn. Press Ctrl+C in the command terminal
to stop publishing. The simulator switches to a standing command after
0.5 seconds without a new message. The robot's pose and velocity are on
`/booster_t2/mujoco/odom` in the simulator's frame.

## Set up the runtime on another checkout

Install ROS 2 Kilted and use a Python environment with PyTorch and MuJoCo.
On the configured WSL workspace, the launcher uses the existing
`booster_t2_yolo_venv` for PyTorch and finds MuJoCo in `booster_t2_venv`.
On a fresh checkout, one environment can provide both:

```bash
mkdir -p .booster-runtime
git clone https://github.com/BoosterRobotics/booster_deploy.git .booster-runtime/booster_deploy
git -C .booster-runtime/booster_deploy checkout 7bb1462e2ac742eba5c01659b815e2e99fbe617f
python3 -m venv --system-site-packages .booster-runtime/walk-venv
.booster-runtime/walk-venv/bin/python -m pip install --index-url https://download.pytorch.org/whl/cpu torch
.booster-runtime/walk-venv/bin/python -m pip install mujoco scipy pyyaml
BOOSTER_T2_WALK_PYTHON="$PWD/.booster-runtime/walk-venv/bin/python" \
  bash Booster_T2/tools/run_t2_walk.sh
```
