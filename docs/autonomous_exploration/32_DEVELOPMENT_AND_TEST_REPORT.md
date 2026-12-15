# Development And Test Report

Baseline git HEAD: ace1dbfcb2166b66b58c2ecdb89a2ad368a8f49e plus existing working-tree changes. Local development environment x86_64, ROS 2 Kilted, NumPy 1.26.4 and SciPy 1.11.4. The physical robot was unavailable.

| Verification | Result |
|---|---|
| Pure grid | Negative coordinate floor and cell round trip, BFS path, unsafe start, disconnected region and known-only grid passed. |
| Mock ROS messages and callbacks | Correct map area, preview path, stale TF zero, rotated map rejection, clear depth, obstacle flag, start and cancel passed. |
| Mock physical gate | Missing permit, valid gated output to a fake publisher, permit expiry zero and competing-publisher check passed. No middleware or SDK connection. |
| Malformed map | Short cell array raised ValueError in map_received; reproduced using message fields in the callback harness. |
| C++ bridge | Existing built test_ros_teleop_core passed deadman, dry-run, velocity limits, finite validation, release, watchdog and JSON status checks. Binary provenance is existing build, not rebuilt in this task. |
| Source-only bridge contract | Existing test_bridge_contract.py passed, including no command subscription in the status-only bridge node. Distinct from the teleop node. |
| Installed launch metadata | Existing integrated overlay resolved physical_frontier, autonomy_permit and rgbd_navigation_goal. Both exploration and Nav2 plan-only --show-args queries completed. |
| Complete simulator and physical mission | No fresh full Gazebo/MuJoCo corridor, ROS DDS live integration, ARM64 execution or hardware movement run. |

## Previously recorded simulator evidence inspected read-only

- The retained dashboard-to-Gazebo validation log recorded a goal from (0, 0) to (1, 0) against a 159×113 RTAB-Map grid. It reported a two-point route and 0.123 m of localized displacement before the test was canceled. This supports route and initial movement only. The bounded run required forced teardown, and its opened database had 35 Node rows and no Admin opt_map payload.
- The existing corridor survey record under .booster-runtime/corridor-tests reached waypoint 15 of 46 in the sampled log. SQLite was opened read-only and immutable. The associated database had 460 Node rows, 474 Link rows, and an optimized occupancy payload at approximately .05 m resolution. These are saved mapping and partial survey evidence. Waypoint 15 does not establish corridor completion.
- The physical exploration launch query exposed child SLAM declarations, including database_path. That output comes from nested launch introspection. The top-level physical exploration source does not explicitly forward that value, so the commissioning instructions use a dedicated SLAM launch to set the database path without ambiguity.

## Proposed regression matrix

| Area | Fixture and expected result |
|---|---|
| Parsing and coordinate transforms | Fresh valid grid, invalid length, bad frame/stamp and non-finite poses; invalid inputs fail without throwing. Test 90° map-origin round trip if rotation is implemented. |
| Frontier clustering and scoring | Synthetic clusters with different area and travel cost; deterministic tie-breaking, disconnected regions excluded, failed goal cooldown does not consume reachable alternatives. |
| Map changes | Block a corridor after planning; route clears and a new safe route appears only if reachable. |
| Completion | Stable fully observed map vs blocked unknown vs temporary stale map produce distinct final outcomes. |
| Nav2 integration | Fake planner action accepts/rejects/times out; cancellation is acknowledged and stale results cannot replace a newer goal. |
| Velocity adapter | Twists and stamped Twists require explicit types and clock checks; reject NaN, out-of-range and stale velocities. |
| Mock SDK and watchdog | Inject transport and response faults; expired commands never issue new nonzero forwards; verify the simulated stop path and fault state. |
| Loss and restart | Simulate sensor, TF and DDS loss independently, then reconnect; ownership starts invalid and requires intentional rearm. |

## Development sequence

1. Validate message shape, origin orientation, staleness and invalidation. Add pure tests and replay fixtures.
2. Define status semantics for preview/potential execution, fault transitions and session ownership; validate every hold, pause, cancel, failure and restart condition.
3. Measure the physical sensor and firmware contract passively. Confirm operation profile and offline dependency closure.
4. Choose whether the custom planner or a separate Nav2 integration owns route/controller state, and add reachability ranking, failure handling and terminal coverage criteria.
5. Prove live obstacle sensing, controlled stop and fault response through mock and simulation, then advance through the supervised acceptance stages only with the robot available.
6. Save the map and mission results independently, and display state, coverage, freshness and stop reason in the dashboard.

## Reproduction harness

The Python below is the offline callback harness used for the 17 pass assertions and parser defect reproduction. Save only to a temporary location and run from the repository root with the Kilted underlay sourced. It does not initialize rclpy or open a graph. Its Fake motion field is an in-memory list-backed probe. The code intentionally expects the known parser failure on this worktree.

```python
from pathlib import Path
from types import SimpleNamespace as NS
import importlib
import inspect
import sys
import time
import numpy as np
from collections import deque
from rclpy.time import Time
from rclpy.clock import ClockType
from nav_msgs.msg import OccupancyGrid
from sensor_msgs.msg import Image
from std_msgs.msg import Bool
from std_srvs.srv import Trigger
from geometry_msgs.msg import Twist
root=Path.cwd()/'Booster_T2/ros2_ws/src/booster_t2_slam'
sys.path.insert(0,str(root))
from booster_t2_slam.frontier_route import FrontierGrid
from booster_t2_slam.physical_frontier import PhysicalFrontier as Node

def result(name, check):
    assert check, name
    print('PASS', name)

cells=np.zeros((28,32),dtype=np.int8)
cells[:,23:]=-1
grid=FrontierGrid(cells,.1,(-1.,-1.),.25)
result('negative coordinate uses floor; cell center round trips', grid.cell((-1.01,-.9))[0]==-1 and grid.cell(grid.point((4,5)))==(4,5))
route=grid.route((0.,0.),[])
result('BFS finds reachable frontier via clear segments', bool(route) and all(grid.segment_clear(a,b) for a,b in zip([(0.,0.),*route],route)))
result('unsafe start produces no route', grid.route((-2.,-1.),[])==[])
split=np.zeros((30,30),dtype=np.int8); split[:,13]=100; split[:,26:]=-1
result('obstacle disconnects unknown region', FrontierGrid(split,.1,(0,0),.25).route((.6,1.5),[])==[])
result('known-only grid has no frontiers', not FrontierGrid(np.zeros((20,20)),.1,(0,0),.25).frontiers.any())

class Probe:
    def __init__(self): self.messages=[]
    def publish(self,v): self.messages.append(v)
class Fake:
    def __init__(self):
        self.clock=NS(clock_type=ClockType.SYSTEM_TIME,now=lambda:Time(seconds=10,clock_type=ClockType.SYSTEM_TIME))
        self.coverage=Probe();self.preview=Probe();self.motion=Probe();self.status=Probe();self.path=Probe()
        self.clearance=.35;self.base='base_footprint';self.owns_motion=False;self.stalled=False
        self.exploration_enabled=True;self.route=deque();self.visited=deque();self.next_plan=0
        self.last_status='';self.drive=False;self.motion=None;self.permit_at=float('-inf')
        pose=NS(translation=NS(x=0.,y=0.),rotation=NS(x=0.,y=0.,z=0.,w=1.))
        self.estimate=NS(header=NS(stamp=Time(seconds=9.9).to_msg()),transform=pose)
        self.tf=NS(lookup_transform=lambda *_: self.estimate)
    def get_clock(self):return self.clock
    def count_publishers(self,_):return 1
for k,v in Node.__dict__.items():
    if inspect.isfunction(v) and not k.startswith('_'):setattr(Fake,k,v)
f=Fake()
msg=OccupancyGrid()
msg.header.frame_id='map';msg.header.stamp=Time(seconds=9.9).to_msg()
msg.info.width=32;msg.info.height=28;msg.info.resolution=.1
msg.info.origin.position.x=msg.info.origin.position.y=-1.
msg.info.origin.orientation.w=1.
msg.data=cells.ravel().tolist()
f.map_received(msg)
result('fresh frame accepted and coverage matches area', f.grid is not None and abs(f.coverage.messages[-1].data-6.44)<1e-5)
f.tick()
result('preview computes and publishes a route without motion publisher', bool(f.path.messages[-1].poses) and f.motion is None and 'Previewing' in f.last_status)
f.estimate.header.stamp=Time(seconds=9.0).to_msg()
f.tick()
result('stale TF produces zero preview', f.preview.messages[-1].linear.x==0 and 'stale' in f.last_status)
msg.info.origin.orientation.z=.7071;msg.info.origin.orientation.w=.7071
f.map_received(msg)
result('rotated origin is rejected', f.grid is None)
msg.info.origin.orientation.z=0.;msg.info.origin.orientation.w=1.
msg.data=[0]
try:
    f.map_received(msg)
except ValueError:
    print('REPRODUCED malformed grid length raises ValueError before graceful rejection')
else:
    raise AssertionError('malformed data unexpectedly accepted')
depth=Image()
depth.header.stamp=Time(seconds=9.9).to_msg()
depth.height=depth.width=16;depth.step=32;depth.encoding='16UC1'
depth.data=np.full((16,16),1000,dtype='<u2').tobytes()
f.depth_received(depth)
result('clear depth updates freshness', f.depth_at>0)
depth.data=np.full((16,16),600,dtype='<u2').tobytes()
f.depth_received(depth)
result('near-center obstacle invalidates depth', f.depth_at==float('-inf'))
resp=f.cancel_exploration(None,Trigger.Response())
result('cancel clears path and disables exploration', resp.success and not f.exploration_enabled and not f.route and not f.path.messages[-1].poses)
resp=f.start_exploration(None,Trigger.Response())
result('start re-enables preview', resp.success and f.exploration_enabled and f.motion is None)
print('No ROS node, participant, publisher, subprocess, SDK client, or robot command was created.')

g=Fake();g.drive=True;g.motion=Probe()
msg.data=cells.ravel().tolist()
g.map_received(msg)
depth.data=np.full((16,16),1000,dtype='<u2').tobytes()
g.depth_received(depth)
g.tick()
result('missing permit never forwards on mock bridge publisher', not g.motion.messages)
g.permit_received(Bool(data=True))
g.tick()
result('fresh permit, depth and TF permit mock forwarding', len(g.motion.messages)==1 and g.owns_motion)
g.permit_at=time.monotonic()-1.
g.tick()
result('expired permit emits mock zero and clears ownership', len(g.motion.messages)==2 and g.motion.messages[-1].linear.x==0 and g.motion.messages[-1].angular.z==0 and not g.owns_motion)
g.permit_received(Bool(data=True))
g.count_publishers=lambda _:2
g.tick()
result('competing publisher count inhibits mock forwarding', len(g.motion.messages)==2)
```

[test_ros_teleop_core.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_ros_teleop_core.cpp) · [test_bridge_contract.py](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py) · [validate_slam.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/validate_slam.py) · [benchmark_slam.py](../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py)

[Start here](00_START_HERE.md)
