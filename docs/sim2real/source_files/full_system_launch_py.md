# full_system.launch.py

**Current workspace source**

Path: Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py

[Open source](../../../Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py)

## Original lines

```python
   1  """Start a single simulation or physical observation graph."""
   2  
   3  from pathlib import Path
   4  
   5  from ament_index_python.packages import get_package_share_directory
   6  from launch import LaunchDescription
   7  from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription, OpaqueFunction
   8  from launch.launch_description_sources import PythonLaunchDescriptionSource
   9  from launch.substitutions import LaunchConfiguration
  10  from launch_ros.actions import Node, SetRemap
  11  
  12  
  13  def assemble(context):
  14      def value(name):
  15          return LaunchConfiguration(name).perform(context)
  16  
  17      def include(package, file, **arguments):
  18          launch = Path(get_package_share_directory(package)) / "launch" / file
  19          return IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch)),
  20                                          launch_arguments=arguments.items())
  21  
  22      mode = value("mode")
  23      sim = mode == "SIM"
  24      clock = {"use_sim_time": sim}
  25      if value("enable_auto_scan") == "true" and (not sim or value("start_simulator") == "false"):
  26          raise RuntimeError("Automatic head scanning requires the verified simulated head interface")
  27      rgb_topics = {key: value(key) for key in ("rgb_topic", "depth_topic", "camera_info_topic")}
  28      actions = [
  29          Node(package="booster_t2_native_adapter", executable="input_monitor", parameters=[clock, rgb_topics]),
  30          Node(package="booster_t2_sim2real", executable="capture", parameters=[clock, {
  31              "mode": mode, "joint_topic": value("joint_topic"), "motion_directory": value("motion_directory"),
  32          }]),
  33      ]
  34      args = {"rviz": value("enable_rviz"), **rgb_topics}
  35      if value("database_path"):
  36          args["database_path"] = value("database_path")
  37      if sim and value("start_simulator") == "true":
  38          actions.append(include("booster_t2_slam", "simulation.launch.py", **args,
  39                                 gazebo_gui=value("gazebo_gui"), keyboard=value("keyboard"),
  40                                 head_scan=value("enable_auto_scan"), enable_slam=value("enable_slam")))
  41          if value("enable_auto_scan") == "true":
  42              actions.append(Node(package="booster_t2_sim2real", executable="stationary_scan", parameters=[clock],
  43                                  remappings=[("/boostercamera/head/rgb", rgb_topics["rgb_topic"]),
  44                                              ("/boostercamera/head/depth", rgb_topics["depth_topic"]),
  45                                              ("/boostercamera/head/rgb/camera_info", rgb_topics["camera_info_topic"])]))
  46      elif not sim and value("enable_slam") == "true":
  47          actions.append(include("booster_t2_slam", "physical_robot.launch.py", **args, use_sim_time="false"))
  48      if value("enable_exploration") == "true":
  49          actions.append(Node(package="booster_t2_slam", executable="physical_frontier", parameters=[clock, {"depth_topic": rgb_topics["depth_topic"]}]))
  50      if value("enable_perception") == "true":
  51          actions.append(GroupAction([
  52              SetRemap(src="/camera/image_raw", dst=rgb_topics["rgb_topic"]),
  53              include("booster_t2_perception", "combined_perception.launch.py", use_fake_camera="false",
  54                      enable_ocr=value("enable_ocr"), enable_yolo=value("enable_yolo")),
  55          ]))
  56      return actions
  57  
  58  
  59  def generate_launch_description():
  60      return LaunchDescription([
  61          DeclareLaunchArgument("mode", default_value="SIM", choices=["SIM", "SHADOW", "REAL"]),
  62          DeclareLaunchArgument("enable_rviz", default_value="true"),
  63          DeclareLaunchArgument("gazebo_gui", default_value="true"),
  64          DeclareLaunchArgument("keyboard", default_value="false"),
  65          DeclareLaunchArgument("start_simulator", default_value="true"),
  66          DeclareLaunchArgument("enable_slam", default_value="true"),
  67          DeclareLaunchArgument("enable_auto_scan", default_value="false"),
  68          DeclareLaunchArgument("enable_exploration", default_value="false"),
  69          DeclareLaunchArgument("enable_perception", default_value="false"),
  70          DeclareLaunchArgument("enable_ocr", default_value="true"),
  71          DeclareLaunchArgument("enable_yolo", default_value="true"),
  72          DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),
  73          DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
  74          DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),
  75          DeclareLaunchArgument("database_path", default_value=""),
  76          DeclareLaunchArgument("joint_topic", default_value="/joint_states"),
  77          DeclareLaunchArgument("motion_directory", default_value="~/.ros/booster_motions"),
  78          OpaqueFunction(function=assemble),
  79      ])
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | """Start a single simulation or physical observation graph.""" | Statement or continuation | Contributes """Start a single simulation or physical observation graph.""" to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 2 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 3 | from pathlib import Path | Import | Loads the module and binds names via from pathlib import Path | — | Module dependency | Module / file scope |
| 4 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 5 | from ament_index_python.packages import get_package_share_directory | Import | Loads the module and binds names via from ament_index_python.packages import get_package_share_directory | — | Module dependency | Module / file scope |
| 6 | from launch import LaunchDescription | Import | Loads the module and binds names via from launch import LaunchDescription | — | Module dependency | Module / file scope |
| 7 | from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription, OpaqueFunction | Import | Loads the module and binds names via from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription, OpaqueFunction | — | Module dependency | Module / file scope |
| 8 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Import | Loads the module and binds names via from launch.launch_description_sources import PythonLaunchDescriptionSource | — | Module dependency | Module / file scope |
| 9 | from launch.substitutions import LaunchConfiguration | Import | Loads the module and binds names via from launch.substitutions import LaunchConfiguration | — | Module dependency | Module / file scope |
| 10 | from launch_ros.actions import Node, SetRemap | Import | Loads the module and binds names via from launch_ros.actions import Node, SetRemap | — | Module dependency | Module / file scope |
| 11 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 12 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 13 | def assemble(context): | Function declaration | Defines assemble(context); body runs on invocation | — | Caller or registered executor callback | assemble |
| 14 |     def value(name): | Function declaration | Defines value(name); body runs on invocation | — | Caller or registered executor callback | assemble.value |
| 15 |         return LaunchConfiguration(name).perform(context) | Return | Exits with LaunchConfiguration(name).perform(context) | — | Calling function or service transport | assemble.value |
| 16 |  | Blank line | Separates adjoining blocks | — | — | assemble |
| 17 |     def include(package, file, **arguments): | Function declaration | Defines include(package, file, **arguments); body runs on invocation | — | Caller or registered executor callback | assemble.include |
| 18 |         launch = Path(get_package_share_directory(package)) / "launch" / file | Assignment | Updates launch using Path(get_package_share_directory(package)) / 'launch' / file | — | Path, get_package_share_directory | assemble.include |
| 19 |         return IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch)), | Return | Exits with IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch)), launch_arguments=arguments.items()) | — | Calling function or service transport | assemble.include |
| 20 |                                         launch_arguments=arguments.items()) | API call | Invokes arguments.items with the configured arguments | — | arguments.items | assemble.include |
| 21 |  | Blank line | Separates adjoining blocks | — | — | assemble |
| 22 |     mode = value("mode") | Assignment | Updates mode using value('mode') | — | value | assemble |
| 23 |     sim = mode == "SIM" | Assignment | Updates sim using mode == 'SIM' | — | Enclosing state | assemble |
| 24 |     clock = {"use_sim_time": sim} | Assignment | Updates clock using {'use_sim_time': sim} | Record source or arrival time according to the named clock | Enclosing state | assemble |
| 25 |     if value("enable_auto_scan") == "true" and (not sim or value("start_simulator") == "false"): | Condition or loop | Evaluates value('enable_auto_scan') == 'true' and (not sim or value('start_simulator') == 'false') before executing the block | Predicate / bound test | Guarded body | assemble |
| 26 |         raise RuntimeError("Automatic head scanning requires the verified simulated head interface") | Statement or continuation | Contributes raise RuntimeError("Automatic head scanning requires the verified simulated head interface") to the enclosing expression or block | — | Adjacent lines | assemble |
| 27 |     rgb_topics = {key: value(key) for key in ("rgb_topic", "depth_topic", "camera_info_topic")} | Assignment | Updates rgb_topics using {key: value(key) for key in ('rgb_topic', 'depth_topic', 'camera_info_topic')} | — | value | assemble |
| 28 |     actions = [ | Assignment | Updates actions using [Node(package='booster_t2_native_adapter', executable='input_monitor', parameters=[clock, rgb_topics]), Node(package='booster_t2_sim2real', executable='capture', parameters=[clock, {'mode':  | — | Node, Node, value, value | assemble |
| 29 |         Node(package="booster_t2_native_adapter", executable="input_monitor", parameters=[clock, rgb_topics]), | API call | Invokes Node with the configured arguments | — | Node | assemble |
| 30 |         Node(package="booster_t2_sim2real", executable="capture", parameters=[clock, { | API call | Invokes Node with the configured arguments | — | Node | assemble |
| 31 |             "mode": mode, "joint_topic": value("joint_topic"), "motion_directory": value("motion_directory"), | API call | Invokes value with 'joint_topic' | — | value | assemble |
| 32 |         }]), | Statement or continuation | Contributes }]), to the enclosing expression or block | — | Adjacent lines | assemble |
| 33 |     ] | Statement or continuation | Contributes ] to the enclosing expression or block | — | Adjacent lines | assemble |
| 34 |     args = {"rviz": value("enable_rviz"), **rgb_topics} | Assignment | Updates args using {'rviz': value('enable_rviz'), **rgb_topics} | — | value | assemble |
| 35 |     if value("database_path"): | Condition or loop | Evaluates value('database_path') before executing the block | Predicate / bound test | Guarded body | assemble |
| 36 |         args["database_path"] = value("database_path") | Assignment | Updates args['database_path'] using value('database_path') | — | value | assemble |
| 37 |     if sim and value("start_simulator") == "true": | Condition or loop | Evaluates sim and value('start_simulator') == 'true' before executing the block | Predicate / bound test | Guarded body | assemble |
| 38 |         actions.append(include("booster_t2_slam", "simulation.launch.py", **args, | API call | Invokes actions.append with include('booster_t2_slam', 'simulation.launch.py', **args, gazebo_gui=value('gazebo_gui'), keyboard=value('keyboard'), head_scan=value('enable_auto_scan'), enable_slam=value('enable_slam')) | — | actions.append | assemble |
| 39 |                                gazebo_gui=value("gazebo_gui"), keyboard=value("keyboard"), | API call | Invokes value with 'gazebo_gui' | — | value | assemble |
| 40 |                                head_scan=value("enable_auto_scan"), enable_slam=value("enable_slam"))) | API call | Invokes value with 'enable_auto_scan' | — | value | assemble |
| 41 |         if value("enable_auto_scan") == "true": | Condition or loop | Evaluates value('enable_auto_scan') == 'true' before executing the block | Predicate / bound test | Guarded body | assemble |
| 42 |             actions.append(Node(package="booster_t2_sim2real", executable="stationary_scan", parameters=[clock], | API call | Invokes actions.append with Node(package='booster_t2_sim2real', executable='stationary_scan', parameters=[clock], remappings=[('/boostercamera/head/rgb', rgb_topics['rgb_topic']), ('/boostercamera/head/depth', rgb_topi | — | actions.append | assemble |
| 43 |                                 remappings=[("/boostercamera/head/rgb", rgb_topics["rgb_topic"]), | Statement or continuation | Contributes remappings=[("/boostercamera/head/rgb", rgb_topics["rgb_topic"]), to the enclosing expression or block | — | Adjacent lines | assemble |
| 44 |                                             ("/boostercamera/head/depth", rgb_topics["depth_topic"]), | Statement or continuation | Contributes ("/boostercamera/head/depth", rgb_topics["depth_topic"]), to the enclosing expression or block | — | Adjacent lines | assemble |
| 45 |                                             ("/boostercamera/head/rgb/camera_info", rgb_topics["camera_info_topic"])])) | Statement or continuation | Contributes ("/boostercamera/head/rgb/camera_info", rgb_topics["camera_info_topic"])])) to the enclosing expression or block | — | Adjacent lines | assemble |
| 46 |     elif not sim and value("enable_slam") == "true": | Condition or loop | Evaluates not sim and value('enable_slam') == 'true' before executing the block | Predicate / bound test | Guarded body | assemble |
| 47 |         actions.append(include("booster_t2_slam", "physical_robot.launch.py", **args, use_sim_time="false")) | API call | Invokes actions.append with include('booster_t2_slam', 'physical_robot.launch.py', **args, use_sim_time='false') | — | actions.append | assemble |
| 48 |     if value("enable_exploration") == "true": | Condition or loop | Evaluates value('enable_exploration') == 'true' before executing the block | Predicate / bound test | Guarded body | assemble |
| 49 |         actions.append(Node(package="booster_t2_slam", executable="physical_frontier", parameters=[clock, {"depth_topic": rgb_topics["depth_topic"]}])) | API call | Invokes actions.append with Node(package='booster_t2_slam', executable='physical_frontier', parameters=[clock, {'depth_topic': rgb_topics['depth_topic']}]) | — | actions.append | assemble |
| 50 |     if value("enable_perception") == "true": | Condition or loop | Evaluates value('enable_perception') == 'true' before executing the block | Predicate / bound test | Guarded body | assemble |
| 51 |         actions.append(GroupAction([ | API call | Invokes actions.append with GroupAction([SetRemap(src='/camera/image_raw', dst=rgb_topics['rgb_topic']), include('booster_t2_perception', 'combined_perception.launch.py', use_fake_camera='false', enable_ocr=value('enab | — | actions.append | assemble |
| 52 |             SetRemap(src="/camera/image_raw", dst=rgb_topics["rgb_topic"]), | API call | Invokes SetRemap with the configured arguments | — | SetRemap | assemble |
| 53 |             include("booster_t2_perception", "combined_perception.launch.py", use_fake_camera="false", | API call | Invokes include with 'booster_t2_perception', 'combined_perception.launch.py' | — | include | assemble |
| 54 |                     enable_ocr=value("enable_ocr"), enable_yolo=value("enable_yolo")), | API call | Invokes value with 'enable_ocr' | — | value | assemble |
| 55 |         ])) | Statement or continuation | Contributes ])) to the enclosing expression or block | — | Adjacent lines | assemble |
| 56 |     return actions | Return | Exits with actions | — | Calling function or service transport | assemble |
| 57 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 58 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 59 | def generate_launch_description(): | Function declaration | Defines generate_launch_description(); body runs on invocation | — | Caller or registered executor callback | generate_launch_description |
| 60 |     return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('mode', default_value='SIM', choices=['SIM', 'SHADOW', 'REAL']), DeclareLaunchArgument('enable_rviz', default_value='true'), DeclareLaunchArgument('g | — | Calling function or service transport | generate_launch_description |
| 61 |         DeclareLaunchArgument("mode", default_value="SIM", choices=["SIM", "SHADOW", "REAL"]), | API call | Invokes DeclareLaunchArgument with 'mode' | — | DeclareLaunchArgument | generate_launch_description |
| 62 |         DeclareLaunchArgument("enable_rviz", default_value="true"), | API call | Invokes DeclareLaunchArgument with 'enable_rviz' | — | DeclareLaunchArgument | generate_launch_description |
| 63 |         DeclareLaunchArgument("gazebo_gui", default_value="true"), | API call | Invokes DeclareLaunchArgument with 'gazebo_gui' | — | DeclareLaunchArgument | generate_launch_description |
| 64 |         DeclareLaunchArgument("keyboard", default_value="false"), | API call | Invokes DeclareLaunchArgument with 'keyboard' | — | DeclareLaunchArgument | generate_launch_description |
| 65 |         DeclareLaunchArgument("start_simulator", default_value="true"), | API call | Invokes DeclareLaunchArgument with 'start_simulator' | — | DeclareLaunchArgument | generate_launch_description |
| 66 |         DeclareLaunchArgument("enable_slam", default_value="true"), | API call | Invokes DeclareLaunchArgument with 'enable_slam' | — | DeclareLaunchArgument | generate_launch_description |
| 67 |         DeclareLaunchArgument("enable_auto_scan", default_value="false"), | API call | Invokes DeclareLaunchArgument with 'enable_auto_scan' | — | DeclareLaunchArgument | generate_launch_description |
| 68 |         DeclareLaunchArgument("enable_exploration", default_value="false"), | API call | Invokes DeclareLaunchArgument with 'enable_exploration' | — | DeclareLaunchArgument | generate_launch_description |
| 69 |         DeclareLaunchArgument("enable_perception", default_value="false"), | API call | Invokes DeclareLaunchArgument with 'enable_perception' | — | DeclareLaunchArgument | generate_launch_description |
| 70 |         DeclareLaunchArgument("enable_ocr", default_value="true"), | API call | Invokes DeclareLaunchArgument with 'enable_ocr' | — | DeclareLaunchArgument | generate_launch_description |
| 71 |         DeclareLaunchArgument("enable_yolo", default_value="true"), | API call | Invokes DeclareLaunchArgument with 'enable_yolo' | — | DeclareLaunchArgument | generate_launch_description |
| 72 |         DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"), | API call | Invokes DeclareLaunchArgument with 'rgb_topic' | — | DeclareLaunchArgument | generate_launch_description |
| 73 |         DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"), | API call | Invokes DeclareLaunchArgument with 'depth_topic' | — | DeclareLaunchArgument | generate_launch_description |
| 74 |         DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"), | API call | Invokes DeclareLaunchArgument with 'camera_info_topic' | — | DeclareLaunchArgument | generate_launch_description |
| 75 |         DeclareLaunchArgument("database_path", default_value=""), | API call | Invokes DeclareLaunchArgument with 'database_path' | — | DeclareLaunchArgument | generate_launch_description |
| 76 |         DeclareLaunchArgument("joint_topic", default_value="/joint_states"), | API call | Invokes DeclareLaunchArgument with 'joint_topic' | — | DeclareLaunchArgument | generate_launch_description |
| 77 |         DeclareLaunchArgument("motion_directory", default_value="~/.ros/booster_motions"), | API call | Invokes DeclareLaunchArgument with 'motion_directory' | — | DeclareLaunchArgument | generate_launch_description |
| 78 |         OpaqueFunction(function=assemble), | API call | Invokes OpaqueFunction with the configured arguments | — | OpaqueFunction | generate_launch_description |
| 79 |     ]) | Statement or continuation | Contributes ]) to the enclosing expression or block | — | Adjacent lines | generate_launch_description |

## Definitions

| Definition | Line | Parameters or bases | Statically visible calls |
| --- | ---: | --- | --- |
| assemble | 13 | context | value, LaunchConfiguration(name).perform, IncludeLaunchDescription, RuntimeError, Node, actions.append, PythonLaunchDescriptionSource, include, GroupAction, LaunchConfiguration, Path, str, a |
| value | 14 | name | LaunchConfiguration(name).perform, LaunchConfiguration |
| include | 17 | package, file, **arguments | IncludeLaunchDescription, PythonLaunchDescriptionSource, Path, str, arguments.items, get_package_share_directory |
| generate_launch_description | 59 |  | LaunchDescription, DeclareLaunchArgument, OpaqueFunction |
