# Booster T2 walking in MuJoCo

The commands in this guide are for a **native simulation runtime** started from the repository root (`$HOME/Booster_T2`). They require Booster Deploy, a compatible `t2_walk.pt` policy, MuJoCo/PyTorch dependencies, and a working display for graphical views. The current Compose service mounts only `Booster_T2/`; its default `.booster-runtime` location outside that tree is unavailable inside the container. For the conditional container workflow and dashboard, see [Docker scenarios](DOCKER_SCENARIOS.md#virtual-booster-t2-slam-and-dashboard).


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

RTAB-Map registers RGB-D observations using timestamped simulated odometry and
the current head camera pose. It builds a 2D occupancy grid and an accumulated
colored 3D point cloud of the surfaces the robot has seen. Both maps use the
`map` frame. In RViz, you can toggle the live cloud and the SLAM 3D map
independently to see the difference between a single camera view and the
accumulated map.

RViz opens with these displays.

| Display | ROS topic |
|---|---|
| RGB | `/boostercamera/head/rgb` |
| Depth | `/booster_t2/gazebo/depth_view` |
| Live RGB-D cloud | `/booster_t2/gazebo/cloud` |
| SLAM occupancy grid | `/rtabmap/map` |
| SLAM 3D map | `/rtabmap/cloud_map` |

Raw metric depth is available on `/boostercamera/head/depth`. The point
cloud uses the camera's optical frame. Close either window or press Ctrl+C
to end the demo and save the RTAB-Map database. Each run gets a new database
under `~/.ros/booster_t2_walk_*.db` by default. The launcher prints its path.
Use `--headless` to walk and map without windows or `--database-path` to
choose the output file.

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --headless \
  --database-path "$HOME/.ros/corridor_survey.db"
```

## Five-step staircase in Gazebo

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --stairs
```

The optional stair course cuts a recessed crossing into the south corridor.
The route goes down five steps, crosses a level two-meter landing, and goes
up five steps to the original floor. With 25 cm risers, the floor of the
landing is 1.25 m below the corridor. The T2 recognizes the descending
profile, walks along the level approach, and stops before the first drop.
The controller begins stopping about 60 cm from the stair lip. The
current walking policy cannot cross a 25 cm staircase.

To see the T2 step down, cross the landing, and step back up on the
same 25 cm geometry, run the kinematic preview:

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --steep-stairs-preview
```

The preview places the feet on each tread using the T2 model's joint
limits. Gazebo renders the changing poses and RTAB-Map maps from the
moving head camera. The preview uses planned footholds and position
kinematics. It does not run the torque-driven walking policy, simulate
balance recovery, or validate a physical stair gait. The original
`--stairs` mode remains the RGB-D recognition and stop-at-edge demo.

### Test the walking gait with stair contact and gravity

Run the stock T2 policy against the same MuJoCo collision geometry.
This trial drives joint targets through the normal motor controller.
MuJoCo computes the base trajectory and foot contacts. The trial stops
on non-foot impacts, large body tilt, or departure from the stair lane.
It reports completion only after foot contact on the lower landing and
the far floor, followed by a standing check.

```bash
OPENBLAS_NUM_THREADS=1 bash Booster_T2/tools/run_t2_walk.sh \
  --stair-physics-trial --output /tmp/t2-stair-25cm.json
```

The 25 cm run returns a failing status with the stock policy. At
0.16 m/s it reached the lower landing, then struck the stairwell with
its upper arm. The 0.22 and 0.30 m/s trials struck the stairwell before
reaching the landing. As a comparison, `--rise 0.06 --speeds 0.30`
completed under the same physics checks. The 25 cm result calls for a
terrain-aware gait that coordinates foot placement, weight transfer and
upper-body balance. These trials run wholly in MuJoCo.

To navigate the same geometry with 6 cm risers:

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --shallow-stairs
```

The T2 checks the descending treads with live RGB-D before crossing.
Gazebo renders the stairs and MuJoCo simulates foot contact. Use
`--headless` to exit after the run, or `--dashboard` to stream the two GUI windows. The main survey uses the flat
corridor so all four exhibits remain reachable with the current gait.

## Click a walking destination in Gazebo or RViz2

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk
```

The T2 first surveys the corridor loop and all four side passages while
RTAB-Map builds the map. During the survey, it sweeps its head and records
detected objects, AprilTags, sports balls and reference portraits with map
coordinates in the run's `.landmarks.json` file. It returns to its starting
position and faces down the original corridor. The detector then stops,
the planner keeps the survey grid, and RTAB-Map switches to localization
when its localization service is available. Live depth still guards
against collisions. Allow about 12 minutes of simulation time for the survey.
Wait for `Click-to-walk ready`. Clicks made during the survey are ignored.

In **Gazebo**, left-click a mapped floor point. Drag to pan and use the scroll
wheel to zoom. The first GUI launch builds the click plugin using the local
development packages.
If that build fails, the launcher prints a message and you can still use RViz2.

In **RViz2**, choose **2D Goal Pose** and click the floor on the occupancy map. You can also choose
**Publish Point** and click a rendered floor point in the 3D view. Keep the
RViz2 fixed frame set to `map`. The goal specifies the destination's X and Y
coordinates. The robot chooses its heading as it walks.

The **Walking route** display shows the path. Watch the T2 move in Gazebo.
It settles within 10 cm of reachable clicked coordinates and waits for
the next click. A new click replaces an active destination. Toggle
**SLAM occupancy grid** or **Live RGB-D cloud** in RViz2 if needed.
The default **SLAM 3D map** shows the accumulated colored points.
Surfaces outside the camera's coverage remain absent from the cloud.
A goal needs a connected route through observed free space. If a distant
part of the corridor is still unmapped, use nearer goals to extend the map
or start the exploration mode below.

For direct coordinate input in the same ROS domain, use the clicked-point topic.
Choose X and Y coordinates on your current map.

```bash
source /opt/ros/kilted/setup.bash
ros2 topic pub --once /booster_t2/explore/clicked_point geometry_msgs/msg/PointStamped \
  '{header: {frame_id: map}, point: {x: 0.85, y: 0.0, z: 0.0}}'
```

## Run the dashboard tasks after the survey

Start the project dashboard with `bash Booster_T2/dashboard/scripts/start_dashboard.sh`
and open **Simulation**. In a second terminal, launch the walking demo
with the paired Gazebo and RViz2 window streams:

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --click-to-walk --dashboard
```

The **Give me the task** field opens when the survey finishes. Try
**Find the first person in the demo** to walk to the observed first demo
portrait, or **Find the football and then fetch it** to approach the
observed football and carry it back to the start. The portrait requires
the installed demo portraits. The task status explains when an object was
missed or the observed route is blocked.

The Revo2 pickup uses arm inverse kinematics, finger closure, and a
simulated attachment of the ball at the grasp. MuJoCo still runs the
walking controller. The attachment demonstrates visible transport in
Gazebo and does not model physical grasp forces.

## Explore the corridor autonomously in Gazebo

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --explore
```

The T2 starts with a fresh map. It uses the head RGB-D camera and simulated
odometry to find boundaries between observed floor and unexplored space.
It plans a walking route across observed free cells and keeps clearance from
obstacles. The **Walking route** display in RViz shows the current plan.
If fresh depth or the occupancy map blocks the route, the T2 stops and
plans again. When it cannot find a reachable frontier, it scans for more
floor and stands if the scan yields no route.

To test with a changed layout, add a desk to the corridor after the T2
starts walking.

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --explore --insert-desk
```

In exploration mode, use **2D Goal Pose** in RViz to send the T2 to a
specific point on the observed map. The T2 stands if that point is
unreachable. Start a new exploration run to return to automatic frontier
selection. This mode uses the Gazebo corridor and simulated pose feedback.

## Watch Gazebo and RViz in the dashboard

Start the [dashboard](../dashboard/README.md) locally, then run this from the
repository root in an X11 session such as WSLg.

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --explore --dashboard
```

Open [Simulation](http://127.0.0.1:8000/simulation) to see the two live views
together. Keep the Gazebo and RViz windows open. Use the native windows for
camera controls and RViz goal selection. The dashboard can serve the live
views with the rest of its panels in mock mode.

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

## Send a task and review saved observations

With `--explore --dashboard`, enter a task on the **Simulation** page.
Examples include `Explore`, `Stop`, `Return to start`, and
`Go to hardware desk`. Named goals use known corridor coordinates and the
planner requires an observed route. Use `Explore` to resume mapping.
RTAB-Map records RGB-D keyframes and the map in its database. The
`.observations.jsonl` file alongside it records map coverage, occupied
cells, simulation timestamps, and the active task. Both paths appear in
the dashboard while the simulation runs.

## Survey the full corridor and remember landmarks

Run the full 46-waypoint corridor survey with landmark recording enabled.

```bash
bash Booster_T2/tools/run_t2_walk.sh --gazebo --dashboard --landmarks
```

The survey follows the corridor route through its branches. The camera
recognizes tag36h11 AprilTag IDs and matches known corridor portrait images.
RGB and depth identify the corridor's football, volleyball, and basketball
designs. The object detector also reports a generic **sports ball** class.
Each recognized item
with valid registered depth is projected into RTAB-Map's `map` frame using
the camera pose at the image timestamp. Repeated detections close to the
same position are merged.

The launcher prints the `.landmarks.json` path next to the RTAB-Map database.
Each entry records the label, position in meters, and simulation timestamp.
The full survey uses the known route. Use `--explore --landmarks` for
frontier exploration with the same landmark recorder.

After the full `--dashboard --landmarks` survey, the T2 stands at the
start and accepts dashboard tasks. Type `Go to the football` or
`Go to the football and fetch it`. The T2 uses a recorded football position
and chooses a reachable stopping point on the occupancy grid. An unobserved
football or disconnected route produces a status message. A fetch request
reports pickup as blocked after arrival until a simulated grasp controller
is integrated.
