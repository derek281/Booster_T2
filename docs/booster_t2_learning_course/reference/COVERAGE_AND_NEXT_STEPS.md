# Coverage, evidence and continuation

Baseline HEAD ace1dbfcb2166b66b58c2ecdb89a2ad368a8f49e, including working-tree additions and modifications. Previous reference material reviewed through its project sections, indexes and matching execution sources. No code, configuration or deployment changes were required for this course.

| Measure | Count and method |
|---|---:|
| ROS packages inventoried | 9 manifest names |
| Project files in baseline | 2833 Git tracked or non-ignored untracked paths present on disk |
| Source-file denominator | 1734 listed programming-language source paths under Booster_T2, including SDK and tests |
| ROS workspace source subset | 123 |
| SDK subtree source subset | 689 |
| Selected individual source labs | 29 |
| Individual source lab coverage | 1.6% of the source-file denominator; static indexed lines and filename inventory are excluded from the numerator |
| Launch files indexed | 34 |
| Build target / wrapper declaration lines | 42; CMake multiline and test declarations still need target-level review |
| ROS source files with symbol or endpoint evidence | 72 |
| Static ROS endpoint / parameter call candidates | 357 |
| Indexed source definitions or signatures | 739 |
| ROS manifest, config and interface definition paths | 48 |
| Test filename/path candidates | 161; no test suite was executed for this documentation task |
| Glossary entries | 44 |
| Algorithm and equation entries in the shared reference | 10 |
| Explicit foundation worked-example headings | 10; subsystem numerical chapters and inline examples are additional |
| Mermaid diagrams across the course | 76 |
| Suggested study schedule | 19 sessions at 60–90 min, plus source laboratories |

| Course | Source labs | Algorithm focus | Lessons | Remaining detail |
|---|---:|---|---:|---|
| Dashboard | 4 | A click is transformed with the inverse SVG screen matrix | 20 | Complete tutorials for additional implementation files and conditional paths. |
| RGB-D SLAM | 5 | An aligned depth pixel projects into meters using its focal lengths and principal point | 20 | Complete tutorials for additional implementation files and conditional paths. |
| Perception | 4 | Track pixel encoding and scale through preprocessing | 20 | Complete tutorials for additional implementation files and conditional paths. |
| Motion retargeting | 4 | Parent and child transforms compose in hierarchy order | 20 | Complete tutorials for additional implementation files and conditional paths. |
| Sim-to-Real | 4 | Observation compatibility means checking both element order and dimensions, then signs, units, stamps and frame IDs | 20 | Complete tutorials for additional implementation files and conditional paths. |
| Autonomous exploration | 4 | Distance to obstacles restricts the admissible grid | 20 | Complete tutorials for additional implementation files and conditional paths. |
| Interfaces, bringup and SDK bridge | 4 | ROS service request IDs and vendor RPC results belong to different boundaries | 20 | Complete tutorials for additional implementation files and conditional paths. |

## Documentation verification

The official ROS documentation domain presented an access-denied page during external checking. ROS concepts in the lessons are tied to locally inspected declarations and the linked upstream documentation is provided for follow-up.

## Continue from this exact source

Start with [the Gazebo path follower](../../../Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/gazebo_path_follower.py). Trace its route subscriber, command timing and stop behavior. Then extend the SLAM source laboratories with omitted non-reference launch files in the order they appear in the launch inventory. Continue with perception camera/model helpers, motion solvers, dashboard ROS and robot adapters, and SDK examples. The current course covers selected representative streams and code excerpts. It does not claim a line-by-line review of all enumerated source files or complete caller graphs.

External boundaries include vendor firmware, installed RTAB-Map implementation and optimizer, inference weights and external runtime kernels, MuJoCo implementation and deployed SDK library internals. Verify physical interfaces on the actual firmware, actual ROS offer/receive matrix, transforms and timestamps, input calibration, and operator/permit conditions. The documentation task did not connect to hardware or activate physical motion.

## Prior material

- [BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md)
- [00_README.md](../../physical_robot_troubleshooting/00_README.md)
- [00_README.md](../../physical_robot_development_requirements/00_README.md)
- [00_START_HERE.md](../../sim2real/00_START_HERE.md)
- [00_START_HERE.md](../../motion_retargeting/00_START_HERE.md)
