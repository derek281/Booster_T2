# Source atlas · Part 16

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_015.md) · [Next part](part_017.md)

<a id="f-7681604cc3607f"></a>

#### 10.174 Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py

- Package and format booster_t2_slam · python · simulation. 195 lines.
- Role ROS launch graph for gazebo corridor.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.config](part_015.md#f-506ad7939b0c27), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.rviz](part_015.md#f-2e49cb6f394e72), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_navigation.yaml](part_015.md#f-b99c5dd7cb0051), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor_survey.yaml](part_015.md#f-3686d74b8cdfa3), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd_bridge.yaml](part_015.md#f-671a77059e065b), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py](part_015.md#f-59f27621275924), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](#f-8942c0cf4469fc), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py](#f-7a98e7cead08cc).
- Referenced by No incoming static filename match.
- Definitions check_gazebo_dependencies L28, generate_launch_description L47.

**Original source with line numbers**

```python
    1  """Survey the Gazebo corridor with RGB-D SLAM and follow an independent Nav2 route."""
    2  
    3  from pathlib import Path
    4  from shutil import which
    5  
    6  from ament_index_python.packages import get_package_share_directory
    7  from ament_index_python.resources import has_resource
    8  from launch import LaunchDescription
    9  from launch.actions import (
   10      AppendEnvironmentVariable,
   11      DeclareLaunchArgument,
   12      ExecuteProcess,
   13      IncludeLaunchDescription,
   14      OpaqueFunction,
   15      Shutdown,
   16  )
   17  from launch.conditions import IfCondition
   18  from launch.launch_description_sources import PythonLaunchDescriptionSource
   19  from launch.substitutions import IfElseSubstitution, LaunchConfiguration
   20  from launch_ros.actions import Node
   21  from launch_ros.parameter_descriptions import ParameterValue
   22  
   23  
   24  CAMERA_HEIGHT = "1.362322"
   25  CAMERA_PITCH = "0.436332313"
   26  
   27  
   28  def check_gazebo_dependencies(context):
   29      packages = (
   30          "ros_gz_bridge",
   31          "nav2_planner",
   32          "nav2_navfn_planner",
   33          "nav2_lifecycle_manager",
   34      )
   35      missing = [package for package in packages if not has_resource("packages", package)]
   36      if which("gz", path=context.environment.get("PATH")) is None:
   37          missing.insert(0, "gz")
   38      if missing:
   39          raise RuntimeError(
   40              f"Missing corridor runtime dependencies ({', '.join(missing)}). Source the "
   41              "workspace's .gazebo-runtime/setup.bash if available, or install "
   42              "ros-kilted-ros-gz ros-kilted-nav2-planner ros-kilted-nav2-navfn-planner "
   43              "ros-kilted-nav2-lifecycle-manager and source /opt/ros/kilted/setup.bash."
   44          )
   45  
   46  
   47  def generate_launch_description():
   48      """Connect the simulated wheeled base, RGB-D mapper, and map-based follower."""
   49      share = Path(get_package_share_directory("booster_t2_slam"))
   50      models = share / "models"
   51      world = share / "worlds" / "booster_rgbd_corridor.sdf"
   52      config = share / "config"
   53      mapping_route = LaunchConfiguration("survey")
   54      six_dof = LaunchConfiguration("six_dof")
   55      sim_time = {"use_sim_time": True}
   56  
   57      return LaunchDescription([
   58          DeclareLaunchArgument("gazebo_gui", default_value="false"),
   59          DeclareLaunchArgument("rviz", default_value="false"),
   60          DeclareLaunchArgument(
   61              "six_dof", default_value="false",
   62              description="Use wheel/IMU 3D odometry and unconstrained RGB-D map registration",
   63          ),
   64          DeclareLaunchArgument("survey", default_value="true"),
   65          DeclareLaunchArgument("auto_navigate", default_value="true"),
   66          DeclareLaunchArgument("apriltags", default_value="true"),
   67          DeclareLaunchArgument(
   68              "portrait_assets",
   69              default_value=str(
   70                  Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets"
   71              ),
   72              description="Directory containing corridor_demo_portraits/person-{1,2}.png",
   73          ),
   74          DeclareLaunchArgument(
   75              "database_path",
   76              default_value=IfElseSubstitution(
   77                  six_dof,
   78                  if_value=str(Path.home() / ".ros" / "booster_t2_corridor_6dof.db"),
   79                  else_value=str(Path.home() / ".ros" / "booster_t2_corridor.db"),
   80              ),
   81          ),
   82          OpaqueFunction(function=check_gazebo_dependencies),
   83          AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", str(models), prepend=True),
   84          AppendEnvironmentVariable(
   85              "GZ_SIM_RESOURCE_PATH", LaunchConfiguration("portrait_assets"), prepend=True,
   86          ),
   87          ExecuteProcess(
   88              cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)],
   89              on_exit=[Shutdown(reason="Gazebo corridor server stopped")],
   90              output="screen",
   91          ),
   92          ExecuteProcess(
   93              cmd=["gz", "sim", "-g", "--gui-config", str(config / "gazebo_corridor.config")],
   94              condition=IfCondition(LaunchConfiguration("gazebo_gui")),
   95              output="screen",
   96          ),
   97          Node(
   98              package="ros_gz_bridge",
   99              executable="parameter_bridge",
  100              name="corridor_rgbd_bridge",
  101              parameters=[{"config_file": str(config / "gazebo_rgbd_bridge.yaml")}],
  102              output="screen",
  103          ),
  104          Node(
  105              package="ros_gz_bridge",
  106              executable="parameter_bridge",
  107              name="corridor_wheel_bridge",
  108              arguments=[
  109                  "/booster_corridor/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist",
  110                  "/booster_corridor/wheel_odom@nav_msgs/msg/Odometry[gz.msgs.Odometry",
  111                  "/booster_corridor/imu@sensor_msgs/msg/Imu[gz.msgs.IMU",
  112              ],
  113              output="screen",
  114          ),
  115          Node(
  116              package="booster_t2_slam",
  117              executable="gazebo_corridor_odometry",
  118              parameters=[sim_time, {"six_dof": ParameterValue(six_dof, value_type=bool)}],
  119              output="screen",
  120          ),
  121          IncludeLaunchDescription(
  122              PythonLaunchDescriptionSource(str(share / "launch" / "camera_tf.launch.py")),
  123          ),
  124          Node(
  125              package="tf2_ros",
  126              executable="static_transform_publisher",
  127              name="corridor_camera_mount",
  128              arguments=[
  129                  "--z", CAMERA_HEIGHT, "--pitch", CAMERA_PITCH,
  130                  "--frame-id", "base_footprint", "--child-frame-id", "camera_link",
  131              ],
  132          ),
  133          IncludeLaunchDescription(
  134              PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_mapping.launch.py")),
  135              launch_arguments={
  136                  "use_sim_time": "true",
  137                  "approx_rgbd_sync": "false",
  138                  "frame_id": "base_footprint",
  139                  "odom_frame_id": "wheel_odom",
  140                  "visual_odometry": "false",
  141                  "database_path": LaunchConfiguration("database_path"),
  142                  "rviz": LaunchConfiguration("rviz"),
  143                  "rviz_cfg": str(config / "gazebo_corridor.rviz"),
  144                  "slam_args": [
  145                      IfElseSubstitution(
  146                          six_dof,
  147                          if_value="--Reg/Force3DoF false --Mem/UseOdomGravity true ",
  148                          else_value="--Reg/Force3DoF true ",
  149                      ),
  150                      "--RGBD/CreateOccupancyGrid true "
  151                      "--Grid/Sensor 1 --Grid/3D true --Grid/RangeMax 6.0 "
  152                      "--Grid/CellSize 0.05 --Grid/MaxGroundHeight 0.16 "
  153                      "--Grid/MaxObstacleHeight 1.65 --RGBD/LinearUpdate 0.20 "
  154                      "--RGBD/AngularUpdate 0.14 --Rtabmap/DetectionRate 2.0 "
  155                      "--Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 "
  156                      "--RGBD/ProximityOdomGuess true --RGBD/LocalRadius 0.65 "
  157                      "--RGBD/ProximityAngle 12 --RGBD/ProximityPathFilteringRadius 0.25 "
  158                      "--RGBD/MaxLoopClosureDistance 0.40 --RGBD/OptimizeMaxError 0.15"
  159                  ],
  160              }.items(),
  161          ),
  162          IncludeLaunchDescription(
  163              PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_navigation.launch.py")),
  164              launch_arguments={
  165                  "navigation_config": str(config / "gazebo_corridor_navigation.yaml"),
  166              }.items(),
  167          ),
  168          Node(
  169              package="booster_t2_slam",
  170              executable="gazebo_path_follower",
  171              parameters=[sim_time, {
  172                  "wheel_control": True,
  173                  "wait_for_mapping_route": ParameterValue(mapping_route, value_type=bool),
  174              }],
  175              output="screen",
  176          ),
  177          Node(
  178              package="booster_t2_slam",
  179              executable="gazebo_corridor_mission",
  180              condition=IfCondition(mapping_route),
  181              parameters=[str(config / "gazebo_corridor_survey.yaml"), sim_time, {
  182                  "auto_navigate": ParameterValue(
  183                      LaunchConfiguration("auto_navigate"), value_type=bool,
  184                  ),
  185              }],
  186              output="screen",
  187          ),
  188          Node(
  189              package="booster_t2_slam",
  190              executable="corridor_apriltags",
  191              condition=IfCondition(LaunchConfiguration("apriltags")),
  192              parameters=[sim_time],
  193              output="screen",
  194          ),
  195      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Survey the Gazebo corridor with RGB-D SLAM and follow an independent Nav2 route.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from shutil import which | Python import | from shutil import which | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from ament_index_python.resources import has_resource | Python import | from ament_index_python.resources import has_resource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.actions import ( | Python import | from launch.actions import AppendEnvironmentVariable, DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription, OpaqueFunction, Shutdown | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | AppendEnvironmentVariable, | Statement / continuation | Contributes AppendEnvironmentVariable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | DeclareLaunchArgument, | Statement / continuation | Contributes DeclareLaunchArgument, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ExecuteProcess, | Statement / continuation | Contributes ExecuteProcess, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | IncludeLaunchDescription, | Statement / continuation | Contributes IncludeLaunchDescription, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | OpaqueFunction, | Statement / continuation | Contributes OpaqueFunction, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | Shutdown, | Statement / continuation | Contributes Shutdown, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from launch.substitutions import IfElseSubstitution, LaunchConfiguration | Python import | from launch.substitutions import IfElseSubstitution, LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | CAMERA_HEIGHT = "1.362322" | Assignment / annotation | Updates CAMERA_HEIGHT from '1.362322'. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_HEIGHT |
| 25 | CAMERA_PITCH = "0.436332313" | Assignment / annotation | Updates CAMERA_PITCH from '0.436332313'. | Evaluated in module / file scope; state changes may affect later calls. | CAMERA_PITCH |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def check_gazebo_dependencies(context): | Function definition | Binds check_gazebo_dependencies with arguments context . | Defines the callable during module or class initialization; body runs on invocation. | check_gazebo_dependencies |
| 29 | packages = ( | Assignment / annotation | Updates packages from ('ros_gz_bridge', 'nav2_planner', 'nav2_navfn_planner', 'nav2_lifecycle_manager'). | Evaluated in check_gazebo_dependencies; state changes may affect later calls. | packages |
| 30 | "ros_gz_bridge", | Statement / continuation | Contributes "ros_gz_bridge", to the surrounding expression, declaration or configuration. | Interpreted in check_gazebo_dependencies; effects depend on adjacent lines. | Enclosing construct |
| 31 | "nav2_planner", | Statement / continuation | Contributes "nav2_planner", to the surrounding expression, declaration or configuration. | Interpreted in check_gazebo_dependencies; effects depend on adjacent lines. | Enclosing construct |
| 32 | "nav2_navfn_planner", | Statement / continuation | Contributes "nav2_navfn_planner", to the surrounding expression, declaration or configuration. | Interpreted in check_gazebo_dependencies; effects depend on adjacent lines. | Enclosing construct |
| 33 | "nav2_lifecycle_manager", | Statement / continuation | Contributes "nav2_lifecycle_manager", to the surrounding expression, declaration or configuration. | Interpreted in check_gazebo_dependencies; effects depend on adjacent lines. | Enclosing construct |
| 34 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | missing = [package for package in packages if not has_resource("packages", package)] | Assignment / annotation | Updates missing from [package for package in packages if not has_resource('packages', package)]. | Evaluated in check_gazebo_dependencies; state changes may affect later calls. | missing |
| 36 | if which("gz", path=context.environment.get("PATH")) is None: | Conditional | Checks which('gz', path=context.environment.get('PATH')) is None. | Only the matching branch executes in check_gazebo_dependencies. | Branch body |
| 37 | missing.insert(0, "gz") | Function or method call | Applies missing.insert to 0, 'gz'. | Runs when check_gazebo_dependencies reaches the expression. | missing.insert |
| 38 | if missing: | Conditional | Checks missing. | Only the matching branch executes in check_gazebo_dependencies. | Branch body |
| 39 | raise RuntimeError( | Exception | Raises RuntimeError(f"Missing corridor runtime dependencies ({', '.join(missing)}). Source the workspace's .gazebo-runtime/setup.bash if available, or …. | Unwinds until a compatible handler catches it. | Exception handlers |
| 40 | f"Missing corridor runtime dependencies ({', '.join(missing)}). Source the " | Function or method call | Applies ', '.join to missing. | Runs when check_gazebo_dependencies reaches the expression. | ', '.join |
| 41 | "workspace's .gazebo-runtime/setup.bash if available, or install " | Statement / continuation | Contributes "workspace's .gazebo-runtime/setup.bash if available, or install " to the surrounding expression, declaration or configuration. | Interpreted in check_gazebo_dependencies; effects depend on adjacent lines. | Enclosing construct |
| 42 | "ros-kilted-ros-gz ros-kilted-nav2-planner ros-kilted-nav2-navfn-planner " | Statement / continuation | Contributes "ros-kilted-ros-gz ros-kilted-nav2-planner ros-kilted-nav2-navfn-planner " to the surrounding expression, declaration or configuration. | Interpreted in check_gazebo_dependencies; effects depend on adjacent lines. | Enclosing construct |
| 43 | "ros-kilted-nav2-lifecycle-manager and source /opt/ros/kilted/setup.bash." | Statement / continuation | Contributes "ros-kilted-nav2-lifecycle-manager and source /opt/ros/kilted/setup.bash." to the surrounding expression, declaration or configuration. | Interpreted in check_gazebo_dependencies; effects depend on adjacent lines. | Enclosing construct |
| 44 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 48 | """Connect the simulated wheeled base, RGB-D mapper, and map-based follower.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 49 | share = Path(get_package_share_directory("booster_t2_slam")) | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 50 | models = share / "models" | Assignment / annotation | Updates models from share / 'models'. | Evaluated in generate_launch_description; state changes may affect later calls. | models |
| 51 | world = share / "worlds" / "booster_rgbd_corridor.sdf" | Assignment / annotation | Updates world from share / 'worlds' / 'booster_rgbd_corridor.sdf'. | Evaluated in generate_launch_description; state changes may affect later calls. | world |
| 52 | config = share / "config" | Assignment / annotation | Updates config from share / 'config'. | Evaluated in generate_launch_description; state changes may affect later calls. | config |
| 53 | mapping_route = LaunchConfiguration("survey") | Assignment / annotation | Updates mapping_route from LaunchConfiguration('survey'). | Evaluated in generate_launch_description; state changes may affect later calls. | mapping_route |
| 54 | six_dof = LaunchConfiguration("six_dof") | Assignment / annotation | Updates six_dof from LaunchConfiguration('six_dof'). | Evaluated in generate_launch_description; state changes may affect later calls. | six_dof |
| 55 | sim_time = {"use_sim_time": True} | Assignment / annotation | Updates sim_time from {'use_sim_time': True}. | Evaluated in generate_launch_description; state changes may affect later calls. | sim_time |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('gazebo_gui', default_value='false'), DeclareLaunchArgument('rviz', default_value='false'), DeclareLaun…. | Control and any result return to the caller. | Caller |
| 58 | DeclareLaunchArgument("gazebo_gui", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gazebo_gui', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 59 | DeclareLaunchArgument("rviz", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 60 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'six_dof', default_value='false', description='Use wheel/IMU 3D odometry and unconstrained RGB-D map registration'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 61 | "six_dof", default_value="false", | Statement / continuation | Contributes "six_dof", default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 62 | description="Use wheel/IMU 3D odometry and unconstrained RGB-D map registration", | Statement / continuation | Contributes description="Use wheel/IMU 3D odometry and unconstrained RGB-D map registration", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 63 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | DeclareLaunchArgument("survey", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'survey', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 65 | DeclareLaunchArgument("auto_navigate", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'auto_navigate', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 66 | DeclareLaunchArgument("apriltags", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'apriltags', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 67 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'portrait_assets', default_value=str(Path.home() / '.local/share/booster_t2/face_video_demo/corridor_assets'), description='Directory containing corridor_demo_portraits/perso…. Runs in generate_launch_description. | DeclareLaunchArgument |
| 68 | "portrait_assets", | Statement / continuation | Contributes "portrait_assets", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 69 | default_value=str( | Function or method call | Applies str to Path.home() / '.local/share/booster_t2/face_video_demo/corridor_assets'. | Runs when generate_launch_description reaches the expression. | str |
| 70 | Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets" | Function or method call | Applies Path.home to the configured arguments. | Runs when generate_launch_description reaches the expression. | Path.home |
| 71 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | description="Directory containing corridor_demo_portraits/person-{1,2}.png", | Statement / continuation | Contributes description="Directory containing corridor_demo_portraits/person-{1,2}.png", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 73 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value=IfElseSubstitution(six_dof, if_value=str(Path.home() / '.ros' / 'booster_t2_corridor_6dof.db'), else_value=str(Path.home() / '.ros' / 'booster_…. Runs in generate_launch_description. | DeclareLaunchArgument |
| 75 | "database_path", | Statement / continuation | Contributes "database_path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 76 | default_value=IfElseSubstitution( | Function or method call | Applies IfElseSubstitution to six_dof. | Runs when generate_launch_description reaches the expression. | IfElseSubstitution |
| 77 | six_dof, | Statement / continuation | Contributes six_dof, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 78 | if_value=str(Path.home() / ".ros" / "booster_t2_corridor_6dof.db"), | Function or method call | Applies str to Path.home() / '.ros' / 'booster_t2_corridor_6dof.db'. | Runs when generate_launch_description reaches the expression. | str |
| 79 | else_value=str(Path.home() / ".ros" / "booster_t2_corridor.db"), | Function or method call | Applies str to Path.home() / '.ros' / 'booster_t2_corridor.db'. | Runs when generate_launch_description reaches the expression. | str |
| 80 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | OpaqueFunction(function=check_gazebo_dependencies), | Function or method call | Applies OpaqueFunction to the configured arguments. | Runs when generate_launch_description reaches the expression. | OpaqueFunction |
| 83 | AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", str(models), prepend=True), | Function or method call | Applies AppendEnvironmentVariable to 'GZ_SIM_RESOURCE_PATH', str(models). | Runs when generate_launch_description reaches the expression. | AppendEnvironmentVariable |
| 84 | AppendEnvironmentVariable( | Function or method call | Applies AppendEnvironmentVariable to 'GZ_SIM_RESOURCE_PATH', LaunchConfiguration('portrait_assets'). | Runs when generate_launch_description reaches the expression. | AppendEnvironmentVariable |
| 85 | "GZ_SIM_RESOURCE_PATH", LaunchConfiguration("portrait_assets"), prepend=True, | Function or method call | Applies LaunchConfiguration to 'portrait_assets'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 86 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | ExecuteProcess( | API call | Invokes ExecuteProcess with the resolved arguments. | cmd=['gz', 'sim', '-s', '-r', '--headless-rendering', str(world)], on_exit=[Shutdown(reason='Gazebo corridor server stopped')], output='screen'. Runs in generate_launch_description. | ExecuteProcess |
| 88 | cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)], | Function or method call | Applies str to world. | Runs when generate_launch_description reaches the expression. | str |
| 89 | on_exit=[Shutdown(reason="Gazebo corridor server stopped")], | Function or method call | Applies Shutdown to the configured arguments. | Runs when generate_launch_description reaches the expression. | Shutdown |
| 90 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 91 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | ExecuteProcess( | API call | Invokes ExecuteProcess with the resolved arguments. | cmd=['gz', 'sim', '-g', '--gui-config', str(config / 'gazebo_corridor.config')], condition=IfCondition(LaunchConfiguration('gazebo_gui')), output='screen'. Runs in generate_launch_description. | ExecuteProcess |
| 93 | cmd=["gz", "sim", "-g", "--gui-config", str(config / "gazebo_corridor.config")], | Function or method call | Applies str to config / 'gazebo_corridor.config'. | Runs when generate_launch_description reaches the expression. | str |
| 94 | condition=IfCondition(LaunchConfiguration("gazebo_gui")), | Function or method call | Applies IfCondition to LaunchConfiguration('gazebo_gui'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 95 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 96 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='ros_gz_bridge', executable='parameter_bridge', name='corridor_rgbd_bridge', parameters=[{'config_file': str(config / 'gazebo_rgbd_bridge.yaml')}], output='screen'. Runs in generate_launch_description. | Node |
| 98 | package="ros_gz_bridge", | Statement / continuation | Contributes package="ros_gz_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 99 | executable="parameter_bridge", | Statement / continuation | Contributes executable="parameter_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 100 | name="corridor_rgbd_bridge", | Statement / continuation | Contributes name="corridor_rgbd_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 101 | parameters=[{"config_file": str(config / "gazebo_rgbd_bridge.yaml")}], | Function or method call | Applies str to config / 'gazebo_rgbd_bridge.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 102 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 103 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='ros_gz_bridge', executable='parameter_bridge', name='corridor_wheel_bridge', arguments=['/booster_corridor/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist', '/booster_…. Runs in generate_launch_description. | Node |
| 105 | package="ros_gz_bridge", | Statement / continuation | Contributes package="ros_gz_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 106 | executable="parameter_bridge", | Statement / continuation | Contributes executable="parameter_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 107 | name="corridor_wheel_bridge", | Statement / continuation | Contributes name="corridor_wheel_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 108 | arguments=[ | Statement / continuation | Contributes arguments=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 109 | "/booster_corridor/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist", | Statement / continuation | Contributes "/booster_corridor/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 110 | "/booster_corridor/wheel_odom@nav_msgs/msg/Odometry[gz.msgs.Odometry", | Statement / continuation | Contributes "/booster_corridor/wheel_odom@nav_msgs/msg/Odometry[gz.msgs.Odometry", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 111 | "/booster_corridor/imu@sensor_msgs/msg/Imu[gz.msgs.IMU", | Statement / continuation | Contributes "/booster_corridor/imu@sensor_msgs/msg/Imu[gz.msgs.IMU", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 112 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 114 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='gazebo_corridor_odometry', parameters=[sim_time, {'six_dof': ParameterValue(six_dof, value_type=bool)}], output='screen'. Runs in generate_launch_description. | Node |
| 116 | package="booster_t2_slam", | Statement / continuation | Contributes package="booster_t2_slam", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 117 | executable="gazebo_corridor_odometry", | Statement / continuation | Contributes executable="gazebo_corridor_odometry", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 118 | parameters=[sim_time, {"six_dof": ParameterValue(six_dof, value_type=bool)}], | API call | Invokes ParameterValue with the resolved arguments. | six_dof, value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 119 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 120 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch' / 'camera_tf.launch.py')). Runs in generate_launch_description. | IncludeLaunchDescription |
| 122 | PythonLaunchDescriptionSource(str(share / "launch" / "camera_tf.launch.py")), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch' / 'camera_tf.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 123 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='tf2_ros', executable='static_transform_publisher', name='corridor_camera_mount', arguments=['--z', CAMERA_HEIGHT, '--pitch', CAMERA_PITCH, '--frame-id', 'base_footpr…. Runs in generate_launch_description. | Node |
| 125 | package="tf2_ros", | Statement / continuation | Contributes package="tf2_ros", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 126 | executable="static_transform_publisher", | Statement / continuation | Contributes executable="static_transform_publisher", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 127 | name="corridor_camera_mount", | Statement / continuation | Contributes name="corridor_camera_mount", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 128 | arguments=[ | Statement / continuation | Contributes arguments=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 129 | "--z", CAMERA_HEIGHT, "--pitch", CAMERA_PITCH, | Statement / continuation | Contributes "--z", CAMERA_HEIGHT, "--pitch", CAMERA_PITCH, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 130 | "--frame-id", "base_footprint", "--child-frame-id", "camera_link", | Statement / continuation | Contributes "--frame-id", "base_footprint", "--child-frame-id", "camera_link", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 131 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch' / 'rgbd_mapping.launch.py')), launch_arguments={'use_sim_time': 'true', 'approx_rgbd_sync': 'false', 'frame_id': 'base_foot…. Runs in generate_launch_description. | IncludeLaunchDescription |
| 134 | PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_mapping.launch.py")), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch' / 'rgbd_mapping.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 135 | launch_arguments={ | Function or method call | Applies {'use_sim_time': 'true', 'approx_rgbd_sync': 'false', 'frame_id': 'base_footprint', 'odom_frame_id': 'wheel_odom', 'visual_odometry': 'false', 'database_path': LaunchConfiguration('database_path'), 'rviz': LaunchConfiguration('rviz'), 'rviz_cfg': str(config / 'gazebo_corridor.rviz'), 'slam_args': [IfElseSubstitution(six_dof, if_value='--Reg/Force3DoF false --Mem/UseOdomGravity true ', else_value='--Reg/Force3DoF true '), '--RGBD/CreateOccupancyGrid true --Grid/Sensor 1 --Grid/3D true --Grid/RangeMax 6.0 --Grid/CellSize 0.05 --Grid/MaxGroundHeight 0.16 --Grid/MaxObstacleHeight 1.65 --RGBD/LinearUpdate 0.20 --RGBD/AngularUpdate 0.14 --Rtabmap/DetectionRate 2.0 --Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 --RGBD/ProximityOdomGuess true --RGBD/LocalRadius 0.65 --RGBD/ProximityAngle 12 --RGBD/ProximityPathFilteringRadius 0.25 --RGBD/MaxLoopClosureDistance 0.40 --RGBD/OptimizeMaxError 0.15']}.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | {'use_sim_time': 'true', 'approx_rgbd_sync': 'false', 'frame_id': 'base_footprint', 'odom_frame_id': 'wheel_odom', 'visual_odometry': 'false', 'database_path': LaunchConfiguration('database_path'), 'rviz': LaunchConfiguration('rviz'), 'rviz_cfg': str(config / 'gazebo_corridor.rviz'), 'slam_args': [IfElseSubstitution(six_dof, if_value='--Reg/Force3DoF false --Mem/UseOdomGravity true ', else_value='--Reg/Force3DoF true '), '--RGBD/CreateOccupancyGrid true --Grid/Sensor 1 --Grid/3D true --Grid/RangeMax 6.0 --Grid/CellSize 0.05 --Grid/MaxGroundHeight 0.16 --Grid/MaxObstacleHeight 1.65 --RGBD/LinearUpdate 0.20 --RGBD/AngularUpdate 0.14 --Rtabmap/DetectionRate 2.0 --Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 --RGBD/ProximityOdomGuess true --RGBD/LocalRadius 0.65 --RGBD/ProximityAngle 12 --RGBD/ProximityPathFilteringRadius 0.25 --RGBD/MaxLoopClosureDistance 0.40 --RGBD/OptimizeMaxError 0.15']}.items |
| 136 | "use_sim_time": "true", | Statement / continuation | Contributes "use_sim_time": "true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 137 | "approx_rgbd_sync": "false", | Statement / continuation | Contributes "approx_rgbd_sync": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 138 | "frame_id": "base_footprint", | Statement / continuation | Contributes "frame_id": "base_footprint", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 139 | "odom_frame_id": "wheel_odom", | Statement / continuation | Contributes "odom_frame_id": "wheel_odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 140 | "visual_odometry": "false", | Statement / continuation | Contributes "visual_odometry": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 141 | "database_path": LaunchConfiguration("database_path"), | Function or method call | Applies LaunchConfiguration to 'database_path'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 142 | "rviz": LaunchConfiguration("rviz"), | Function or method call | Applies LaunchConfiguration to 'rviz'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 143 | "rviz_cfg": str(config / "gazebo_corridor.rviz"), | Function or method call | Applies str to config / 'gazebo_corridor.rviz'. | Runs when generate_launch_description reaches the expression. | str |
| 144 | "slam_args": [ | Statement / continuation | Contributes "slam_args": [ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 145 | IfElseSubstitution( | Function or method call | Applies IfElseSubstitution to six_dof. | Runs when generate_launch_description reaches the expression. | IfElseSubstitution |
| 146 | six_dof, | Statement / continuation | Contributes six_dof, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 147 | if_value="--Reg/Force3DoF false --Mem/UseOdomGravity true ", | Statement / continuation | Contributes if_value="--Reg/Force3DoF false --Mem/UseOdomGravity true ", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 148 | else_value="--Reg/Force3DoF true ", | Statement / continuation | Contributes else_value="--Reg/Force3DoF true ", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 149 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | "--RGBD/CreateOccupancyGrid true " | Statement / continuation | Contributes "--RGBD/CreateOccupancyGrid true " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 151 | "--Grid/Sensor 1 --Grid/3D true --Grid/RangeMax 6.0 " | Statement / continuation | Contributes "--Grid/Sensor 1 --Grid/3D true --Grid/RangeMax 6.0 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 152 | "--Grid/CellSize 0.05 --Grid/MaxGroundHeight 0.16 " | Statement / continuation | Contributes "--Grid/CellSize 0.05 --Grid/MaxGroundHeight 0.16 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 153 | "--Grid/MaxObstacleHeight 1.65 --RGBD/LinearUpdate 0.20 " | Statement / continuation | Contributes "--Grid/MaxObstacleHeight 1.65 --RGBD/LinearUpdate 0.20 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 154 | "--RGBD/AngularUpdate 0.14 --Rtabmap/DetectionRate 2.0 " | Statement / continuation | Contributes "--RGBD/AngularUpdate 0.14 --Rtabmap/DetectionRate 2.0 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 155 | "--Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 " | Statement / continuation | Contributes "--Vis/MinInliers 35 --Rtabmap/LoopThr 1.0 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 156 | "--RGBD/ProximityOdomGuess true --RGBD/LocalRadius 0.65 " | Statement / continuation | Contributes "--RGBD/ProximityOdomGuess true --RGBD/LocalRadius 0.65 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 157 | "--RGBD/ProximityAngle 12 --RGBD/ProximityPathFilteringRadius 0.25 " | Statement / continuation | Contributes "--RGBD/ProximityAngle 12 --RGBD/ProximityPathFilteringRadius 0.25 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 158 | "--RGBD/MaxLoopClosureDistance 0.40 --RGBD/OptimizeMaxError 0.15" | Statement / continuation | Contributes "--RGBD/MaxLoopClosureDistance 0.40 --RGBD/OptimizeMaxError 0.15" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 159 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | }.items(), | Statement / continuation | Contributes }.items(), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 161 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch' / 'rgbd_navigation.launch.py')), launch_arguments={'navigation_config': str(config / 'gazebo_corridor_navigation.yaml')}.it…. Runs in generate_launch_description. | IncludeLaunchDescription |
| 163 | PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_navigation.launch.py")), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch' / 'rgbd_navigation.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 164 | launch_arguments={ | Function or method call | Applies {'navigation_config': str(config / 'gazebo_corridor_navigation.yaml')}.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | {'navigation_config': str(config / 'gazebo_corridor_navigation.yaml')}.items |
| 165 | "navigation_config": str(config / "gazebo_corridor_navigation.yaml"), | Function or method call | Applies str to config / 'gazebo_corridor_navigation.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 166 | }.items(), | Statement / continuation | Contributes }.items(), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 167 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='gazebo_path_follower', parameters=[sim_time, {'wheel_control': True, 'wait_for_mapping_route': ParameterValue(mapping_route, value_type…. Runs in generate_launch_description. | Node |
| 169 | package="booster_t2_slam", | Statement / continuation | Contributes package="booster_t2_slam", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 170 | executable="gazebo_path_follower", | Statement / continuation | Contributes executable="gazebo_path_follower", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 171 | parameters=[sim_time, { | Statement / continuation | Contributes parameters=[sim_time, { to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 172 | "wheel_control": True, | Statement / continuation | Contributes "wheel_control": True, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 173 | "wait_for_mapping_route": ParameterValue(mapping_route, value_type=bool), | API call | Invokes ParameterValue with the resolved arguments. | mapping_route, value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 174 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 175 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 176 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='gazebo_corridor_mission', condition=IfCondition(mapping_route), parameters=[str(config / 'gazebo_corridor_survey.yaml'), sim_time, {'au…. Runs in generate_launch_description. | Node |
| 178 | package="booster_t2_slam", | Statement / continuation | Contributes package="booster_t2_slam", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 179 | executable="gazebo_corridor_mission", | Statement / continuation | Contributes executable="gazebo_corridor_mission", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 180 | condition=IfCondition(mapping_route), | Function or method call | Applies IfCondition to mapping_route. | Runs when generate_launch_description reaches the expression. | IfCondition |
| 181 | parameters=[str(config / "gazebo_corridor_survey.yaml"), sim_time, { | Function or method call | Applies str to config / 'gazebo_corridor_survey.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 182 | "auto_navigate": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('auto_navigate'), value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 183 | LaunchConfiguration("auto_navigate"), value_type=bool, | Function or method call | Applies LaunchConfiguration to 'auto_navigate'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 184 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 186 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 187 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='corridor_apriltags', condition=IfCondition(LaunchConfiguration('apriltags')), parameters=[sim_time], output='screen'. Runs in generate_launch_description. | Node |
| 189 | package="booster_t2_slam", | Statement / continuation | Contributes package="booster_t2_slam", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 190 | executable="corridor_apriltags", | Statement / continuation | Contributes executable="corridor_apriltags", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 191 | condition=IfCondition(LaunchConfiguration("apriltags")), | Function or method call | Applies IfCondition to LaunchConfiguration('apriltags'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 192 | parameters=[sim_time], | Statement / continuation | Contributes parameters=[sim_time], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 193 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 194 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e98706b933c47e"></a>

#### 10.175 Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py

- Package and format booster_t2_slam · python · simulation. 137 lines.
- Role ROS launch graph for gazebo rgbd mapping.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd.rviz](part_015.md#f-51ea4662c2019c), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd_bridge.yaml](part_015.md#f-671a77059e065b), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_room.config](part_015.md#f-51d516e0775b33), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py](part_015.md#f-59f27621275924), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](#f-8942c0cf4469fc), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py](#f-7a98e7cead08cc).
- Referenced by No incoming static filename match.
- Definitions reject_planar_navigation L23, generate_launch_description L27.

**Original source with line numbers**

```python
    1  """Run the Booster T2 head-height camera rig and RTAB-Map in Gazebo."""
    2  
    3  from pathlib import Path
    4  
    5  from ament_index_python.packages import get_package_share_directory
    6  from launch import LaunchDescription
    7  from launch.actions import (
    8      DeclareLaunchArgument,
    9      ExecuteProcess,
   10      IncludeLaunchDescription,
   11      OpaqueFunction,
   12      Shutdown,
   13  )
   14  from launch.conditions import IfCondition, UnlessCondition
   15  from launch.launch_description_sources import PythonLaunchDescriptionSource
   16  from launch.substitutions import (
   17      AndSubstitution, IfElseSubstitution, LaunchConfiguration, OrSubstitution,
   18  )
   19  from launch_ros.actions import Node
   20  from launch_ros.parameter_descriptions import ParameterValue
   21  
   22  
   23  def reject_planar_navigation(_context):
   24      raise RuntimeError("The six_dof camera survey requires navigation:=false and follow_path:=false.")
   25  
   26  
   27  def generate_launch_description():
   28      share = Path(get_package_share_directory("booster_t2_slam"))
   29      world = share / "worlds" / "booster_rgbd_room.sdf"
   30      six_dof = LaunchConfiguration("six_dof")
   31  
   32      return LaunchDescription([
   33          DeclareLaunchArgument("move_camera", default_value="true"),
   34          DeclareLaunchArgument(
   35              "gazebo_gui",
   36              default_value="false",
   37              description="Open a Gazebo window showing the camera rig and room",
   38          ),
   39          DeclareLaunchArgument("rviz", default_value="false"),
   40          DeclareLaunchArgument(
   41              "six_dof", default_value="false",
   42              description="Track the camera in six degrees of freedom with a varying-height route",
   43          ),
   44          DeclareLaunchArgument(
   45              "navigation", default_value="false", description="Enable Nav2 path planning",
   46          ),
   47          DeclareLaunchArgument(
   48              "follow_path", default_value="false", description="Move the simulated rig along the plan",
   49          ),
   50          DeclareLaunchArgument(
   51              "database_path",
   52              default_value=IfElseSubstitution(
   53                  six_dof,
   54                  if_value=str(Path.home() / ".ros" / "booster_t2_gazebo_6dof.db"),
   55                  else_value=str(Path.home() / ".ros" / "booster_t2_gazebo_rgbd.db"),
   56              ),
   57          ),
   58          OpaqueFunction(
   59              function=reject_planar_navigation,
   60              condition=IfCondition(AndSubstitution(six_dof, OrSubstitution(
   61                  LaunchConfiguration("navigation"), LaunchConfiguration("follow_path"),
   62              ))),
   63          ),
   64          ExecuteProcess(
   65              cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)],
   66              on_exit=[Shutdown(reason="Gazebo server stopped")],
   67              output="screen",
   68          ),
   69          ExecuteProcess(
   70              cmd=["gz", "sim", "-g", "--gui-config", str(share / "config" / "gazebo_room.config")],
   71              condition=IfCondition(LaunchConfiguration("gazebo_gui")),
   72              output="screen",
   73          ),
   74          Node(
   75              package="ros_gz_bridge",
   76              executable="parameter_bridge",
   77              arguments=["/world/booster_rgbd/set_pose@ros_gz_interfaces/srv/SetEntityPose"],
   78              parameters=[{
   79                  "config_file": str(share / "config" / "gazebo_rgbd_bridge.yaml"),
   80              }],
   81              output="screen",
   82          ),
   83          IncludeLaunchDescription(
   84              PythonLaunchDescriptionSource(str(share / "launch" / "camera_tf.launch.py")),
   85          ),
   86          Node(
   87              package="tf2_ros",
   88              executable="static_transform_publisher",
   89              name="gazebo_camera_mount_tf",
   90              condition=UnlessCondition(six_dof),
   91              arguments=[
   92                  "--z", "1.362322", "--pitch", "0.6084217732",
   93                  "--frame-id", "base_footprint", "--child-frame-id", "camera_link",
   94              ],
   95          ),
   96          IncludeLaunchDescription(
   97              PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_mapping.launch.py")),
   98              launch_arguments={
   99                  "use_sim_time": "true",
  100                  "approx_rgbd_sync": "false",
  101                  "frame_id": IfElseSubstitution(
  102                      six_dof, if_value="camera_link", else_value="base_footprint",
  103                  ),
  104                  "database_path": LaunchConfiguration("database_path"),
  105                  "rviz": LaunchConfiguration("rviz"),
  106                  "rviz_cfg": str(share / "config" / "gazebo_rgbd.rviz"),
  107              }.items(),
  108          ),
  109          IncludeLaunchDescription(
  110              PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_navigation.launch.py")),
  111              condition=IfCondition(LaunchConfiguration("navigation")),
  112          ),
  113          Node(
  114              package="booster_t2_slam",
  115              executable="gazebo_path_follower",
  116              parameters=[{
  117                  "use_sim_time": True,
  118                  "wait_for_mapping_route": ParameterValue(
  119                      LaunchConfiguration("move_camera"), value_type=bool,
  120                  ),
  121              }],
  122              condition=IfCondition(AndSubstitution(
  123                  LaunchConfiguration("navigation"), LaunchConfiguration("follow_path"),
  124              )),
  125              output="screen",
  126          ),
  127          Node(
  128              package="booster_t2_slam",
  129              executable="gazebo_camera_route",
  130              parameters=[{
  131                  "use_sim_time": True,
  132                  "six_dof": ParameterValue(six_dof, value_type=bool),
  133              }],
  134              condition=IfCondition(LaunchConfiguration("move_camera")),
  135              output="screen",
  136          ),
  137      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Run the Booster T2 head-height camera rig and RTAB-Map in Gazebo.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch.actions import ( | Python import | from launch.actions import DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription, OpaqueFunction, Shutdown | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | DeclareLaunchArgument, | Statement / continuation | Contributes DeclareLaunchArgument, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ExecuteProcess, | Statement / continuation | Contributes ExecuteProcess, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | IncludeLaunchDescription, | Statement / continuation | Contributes IncludeLaunchDescription, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | OpaqueFunction, | Statement / continuation | Contributes OpaqueFunction, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | Shutdown, | Statement / continuation | Contributes Shutdown, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | from launch.conditions import IfCondition, UnlessCondition | Python import | from launch.conditions import IfCondition, UnlessCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from launch.substitutions import ( | Python import | from launch.substitutions import AndSubstitution, IfElseSubstitution, LaunchConfiguration, OrSubstitution | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | AndSubstitution, IfElseSubstitution, LaunchConfiguration, OrSubstitution, | Statement / continuation | Contributes AndSubstitution, IfElseSubstitution, LaunchConfiguration, OrSubstitution, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | def reject_planar_navigation(_context): | Function definition | Binds reject_planar_navigation with arguments _context . | Defines the callable during module or class initialization; body runs on invocation. | reject_planar_navigation |
| 24 | raise RuntimeError("The six_dof camera survey requires navigation:=false and follow_path:=false.") | Exception | Raises RuntimeError('The six_dof camera survey requires navigation:=false and follow_path:=false.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 28 | share = Path(get_package_share_directory("booster_t2_slam")) | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 29 | world = share / "worlds" / "booster_rgbd_room.sdf" | Assignment / annotation | Updates world from share / 'worlds' / 'booster_rgbd_room.sdf'. | Evaluated in generate_launch_description; state changes may affect later calls. | world |
| 30 | six_dof = LaunchConfiguration("six_dof") | Assignment / annotation | Updates six_dof from LaunchConfiguration('six_dof'). | Evaluated in generate_launch_description; state changes may affect later calls. | six_dof |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('move_camera', default_value='true'), DeclareLaunchArgument('gazebo_gui', default_value='false', descri…. | Control and any result return to the caller. | Caller |
| 33 | DeclareLaunchArgument("move_camera", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'move_camera', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 34 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gazebo_gui', default_value='false', description='Open a Gazebo window showing the camera rig and room'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 35 | "gazebo_gui", | Statement / continuation | Contributes "gazebo_gui", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 36 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 37 | description="Open a Gazebo window showing the camera rig and room", | Statement / continuation | Contributes description="Open a Gazebo window showing the camera rig and room", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | DeclareLaunchArgument("rviz", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 40 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'six_dof', default_value='false', description='Track the camera in six degrees of freedom with a varying-height route'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 41 | "six_dof", default_value="false", | Statement / continuation | Contributes "six_dof", default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 | description="Track the camera in six degrees of freedom with a varying-height route", | Statement / continuation | Contributes description="Track the camera in six degrees of freedom with a varying-height route", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 43 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'navigation', default_value='false', description='Enable Nav2 path planning'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 45 | "navigation", default_value="false", description="Enable Nav2 path planning", | Statement / continuation | Contributes "navigation", default_value="false", description="Enable Nav2 path planning", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 46 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'follow_path', default_value='false', description='Move the simulated rig along the plan'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 48 | "follow_path", default_value="false", description="Move the simulated rig along the plan", | Statement / continuation | Contributes "follow_path", default_value="false", description="Move the simulated rig along the plan", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 49 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value=IfElseSubstitution(six_dof, if_value=str(Path.home() / '.ros' / 'booster_t2_gazebo_6dof.db'), else_value=str(Path.home() / '.ros' / 'booster_t2…. Runs in generate_launch_description. | DeclareLaunchArgument |
| 51 | "database_path", | Statement / continuation | Contributes "database_path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 52 | default_value=IfElseSubstitution( | Function or method call | Applies IfElseSubstitution to six_dof. | Runs when generate_launch_description reaches the expression. | IfElseSubstitution |
| 53 | six_dof, | Statement / continuation | Contributes six_dof, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 54 | if_value=str(Path.home() / ".ros" / "booster_t2_gazebo_6dof.db"), | Function or method call | Applies str to Path.home() / '.ros' / 'booster_t2_gazebo_6dof.db'. | Runs when generate_launch_description reaches the expression. | str |
| 55 | else_value=str(Path.home() / ".ros" / "booster_t2_gazebo_rgbd.db"), | Function or method call | Applies str to Path.home() / '.ros' / 'booster_t2_gazebo_rgbd.db'. | Runs when generate_launch_description reaches the expression. | str |
| 56 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | OpaqueFunction( | Function or method call | Applies OpaqueFunction to the configured arguments. | Runs when generate_launch_description reaches the expression. | OpaqueFunction |
| 59 | function=reject_planar_navigation, | Statement / continuation | Contributes function=reject_planar_navigation, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | condition=IfCondition(AndSubstitution(six_dof, OrSubstitution( | Function or method call | Applies IfCondition to AndSubstitution(six_dof, OrSubstitution(LaunchConfiguration('navigation'), LaunchConfiguration('follow_path'))). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 61 | LaunchConfiguration("navigation"), LaunchConfiguration("follow_path"), | Function or method call | Applies LaunchConfiguration to 'navigation'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 62 | ))), | Statement / continuation | Contributes ))), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 63 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | ExecuteProcess( | API call | Invokes ExecuteProcess with the resolved arguments. | cmd=['gz', 'sim', '-s', '-r', '--headless-rendering', str(world)], on_exit=[Shutdown(reason='Gazebo server stopped')], output='screen'. Runs in generate_launch_description. | ExecuteProcess |
| 65 | cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)], | Function or method call | Applies str to world. | Runs when generate_launch_description reaches the expression. | str |
| 66 | on_exit=[Shutdown(reason="Gazebo server stopped")], | Function or method call | Applies Shutdown to the configured arguments. | Runs when generate_launch_description reaches the expression. | Shutdown |
| 67 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 68 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | ExecuteProcess( | API call | Invokes ExecuteProcess with the resolved arguments. | cmd=['gz', 'sim', '-g', '--gui-config', str(share / 'config' / 'gazebo_room.config')], condition=IfCondition(LaunchConfiguration('gazebo_gui')), output='screen'. Runs in generate_launch_description. | ExecuteProcess |
| 70 | cmd=["gz", "sim", "-g", "--gui-config", str(share / "config" / "gazebo_room.config")], | Function or method call | Applies str to share / 'config' / 'gazebo_room.config'. | Runs when generate_launch_description reaches the expression. | str |
| 71 | condition=IfCondition(LaunchConfiguration("gazebo_gui")), | Function or method call | Applies IfCondition to LaunchConfiguration('gazebo_gui'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 72 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 73 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='ros_gz_bridge', executable='parameter_bridge', arguments=['/world/booster_rgbd/set_pose@ros_gz_interfaces/srv/SetEntityPose'], parameters=[{'config_file': str(share …. Runs in generate_launch_description. | Node |
| 75 | package="ros_gz_bridge", | Statement / continuation | Contributes package="ros_gz_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 76 | executable="parameter_bridge", | Statement / continuation | Contributes executable="parameter_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 77 | arguments=["/world/booster_rgbd/set_pose@ros_gz_interfaces/srv/SetEntityPose"], | Statement / continuation | Contributes arguments=["/world/booster_rgbd/set_pose@ros_gz_interfaces/srv/SetEntityPose"], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 78 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 79 | "config_file": str(share / "config" / "gazebo_rgbd_bridge.yaml"), | Function or method call | Applies str to share / 'config' / 'gazebo_rgbd_bridge.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 80 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 81 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 82 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch' / 'camera_tf.launch.py')). Runs in generate_launch_description. | IncludeLaunchDescription |
| 84 | PythonLaunchDescriptionSource(str(share / "launch" / "camera_tf.launch.py")), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch' / 'camera_tf.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 85 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='tf2_ros', executable='static_transform_publisher', name='gazebo_camera_mount_tf', condition=UnlessCondition(six_dof), arguments=['--z', '1.362322', '--pitch', '0.608…. Runs in generate_launch_description. | Node |
| 87 | package="tf2_ros", | Statement / continuation | Contributes package="tf2_ros", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 88 | executable="static_transform_publisher", | Statement / continuation | Contributes executable="static_transform_publisher", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 89 | name="gazebo_camera_mount_tf", | Statement / continuation | Contributes name="gazebo_camera_mount_tf", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 90 | condition=UnlessCondition(six_dof), | Function or method call | Applies UnlessCondition to six_dof. | Runs when generate_launch_description reaches the expression. | UnlessCondition |
| 91 | arguments=[ | Statement / continuation | Contributes arguments=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 92 | "--z", "1.362322", "--pitch", "0.6084217732", | Statement / continuation | Contributes "--z", "1.362322", "--pitch", "0.6084217732", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 93 | "--frame-id", "base_footprint", "--child-frame-id", "camera_link", | Statement / continuation | Contributes "--frame-id", "base_footprint", "--child-frame-id", "camera_link", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 94 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch' / 'rgbd_mapping.launch.py')), launch_arguments={'use_sim_time': 'true', 'approx_rgbd_sync': 'false', 'frame_id': IfElseSubs…. Runs in generate_launch_description. | IncludeLaunchDescription |
| 97 | PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_mapping.launch.py")), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch' / 'rgbd_mapping.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 98 | launch_arguments={ | Function or method call | Applies {'use_sim_time': 'true', 'approx_rgbd_sync': 'false', 'frame_id': IfElseSubstitution(six_dof, if_value='camera_link', else_value='base_footprint'), 'database_path': LaunchConfiguration('database_path'), 'rviz': LaunchConfiguration('rviz'), 'rviz_cfg': str(share / 'config' / 'gazebo_rgbd.rviz')}.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | {'use_sim_time': 'true', 'approx_rgbd_sync': 'false', 'frame_id': IfElseSubstitution(six_dof, if_value='camera_link', else_value='base_footprint'), 'database_path': LaunchConfiguration('database_path'), 'rviz': LaunchConfiguration('rviz'), 'rviz_cfg': str(share / 'config' / 'gazebo_rgbd.rviz')}.items |
| 99 | "use_sim_time": "true", | Statement / continuation | Contributes "use_sim_time": "true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 100 | "approx_rgbd_sync": "false", | Statement / continuation | Contributes "approx_rgbd_sync": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 101 | "frame_id": IfElseSubstitution( | Function or method call | Applies IfElseSubstitution to six_dof. | Runs when generate_launch_description reaches the expression. | IfElseSubstitution |
| 102 | six_dof, if_value="camera_link", else_value="base_footprint", | Statement / continuation | Contributes six_dof, if_value="camera_link", else_value="base_footprint", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 103 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | "database_path": LaunchConfiguration("database_path"), | Function or method call | Applies LaunchConfiguration to 'database_path'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 105 | "rviz": LaunchConfiguration("rviz"), | Function or method call | Applies LaunchConfiguration to 'rviz'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 106 | "rviz_cfg": str(share / "config" / "gazebo_rgbd.rviz"), | Function or method call | Applies str to share / 'config' / 'gazebo_rgbd.rviz'. | Runs when generate_launch_description reaches the expression. | str |
| 107 | }.items(), | Statement / continuation | Contributes }.items(), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 108 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch' / 'rgbd_navigation.launch.py')), condition=IfCondition(LaunchConfiguration('navigation')). Runs in generate_launch_description. | IncludeLaunchDescription |
| 110 | PythonLaunchDescriptionSource(str(share / "launch" / "rgbd_navigation.launch.py")), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch' / 'rgbd_navigation.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 111 | condition=IfCondition(LaunchConfiguration("navigation")), | Function or method call | Applies IfCondition to LaunchConfiguration('navigation'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 112 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='gazebo_path_follower', parameters=[{'use_sim_time': True, 'wait_for_mapping_route': ParameterValue(LaunchConfiguration('move_camera'), …. Runs in generate_launch_description. | Node |
| 114 | package="booster_t2_slam", | Statement / continuation | Contributes package="booster_t2_slam", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 115 | executable="gazebo_path_follower", | Statement / continuation | Contributes executable="gazebo_path_follower", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 116 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 117 | "use_sim_time": True, | Statement / continuation | Contributes "use_sim_time": True, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 118 | "wait_for_mapping_route": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('move_camera'), value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 119 | LaunchConfiguration("move_camera"), value_type=bool, | Function or method call | Applies LaunchConfiguration to 'move_camera'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 120 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 122 | condition=IfCondition(AndSubstitution( | Function or method call | Applies IfCondition to AndSubstitution(LaunchConfiguration('navigation'), LaunchConfiguration('follow_path')). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 123 | LaunchConfiguration("navigation"), LaunchConfiguration("follow_path"), | Function or method call | Applies LaunchConfiguration to 'navigation'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 124 | )), | Statement / continuation | Contributes )), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 125 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 126 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='gazebo_camera_route', parameters=[{'use_sim_time': True, 'six_dof': ParameterValue(six_dof, value_type=bool)}], condition=IfCondition(L…. Runs in generate_launch_description. | Node |
| 128 | package="booster_t2_slam", | Statement / continuation | Contributes package="booster_t2_slam", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 129 | executable="gazebo_camera_route", | Statement / continuation | Contributes executable="gazebo_camera_route", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 130 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 131 | "use_sim_time": True, | Statement / continuation | Contributes "use_sim_time": True, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 132 | "six_dof": ParameterValue(six_dof, value_type=bool), | API call | Invokes ParameterValue with the resolved arguments. | six_dof, value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 133 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 134 | condition=IfCondition(LaunchConfiguration("move_camera")), | Function or method call | Applies IfCondition to LaunchConfiguration('move_camera'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 135 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 136 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-63e03bf2b6dbae"></a>

#### 10.176 Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py

- Package and format booster_t2_slam · python · hardware-facing or SDK; inspect gates. 46 lines.
- Role ROS launch graph for physical exploration.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz](part_015.md#f-9ca4f0e266e84f), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py](#f-10e859555ab1c9).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L15.

**Original source with line numbers**

```python
    1  """Run RGB-D SLAM and frontier exploration with hardware motion opt-in."""
    2  
    3  from pathlib import Path
    4  
    5  from ament_index_python.packages import get_package_share_directory
    6  from launch import LaunchDescription
    7  from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
    8  from launch.conditions import IfCondition
    9  from launch.launch_description_sources import PythonLaunchDescriptionSource
   10  from launch.substitutions import LaunchConfiguration
   11  from launch_ros.actions import Node
   12  from launch_ros.parameter_descriptions import ParameterValue
   13  
   14  
   15  def generate_launch_description():
   16      share = Path(get_package_share_directory("booster_t2_slam"))
   17      depth = LaunchConfiguration("depth_topic")
   18      base = LaunchConfiguration("base_frame")
   19      return LaunchDescription([
   20          DeclareLaunchArgument("hardware_motion", default_value="false", choices=["true", "false"]),
   21          DeclareLaunchArgument("start_slam", default_value="true"),
   22          DeclareLaunchArgument("exploration_rviz", default_value="true"),
   23          DeclareLaunchArgument("base_frame", default_value="base_footprint"),
   24          DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
   25          DeclareLaunchArgument("clearance_m", default_value="0.45"),
   26          IncludeLaunchDescription(
   27              PythonLaunchDescriptionSource(str(share / "launch/physical_robot.launch.py")),
   28              launch_arguments={"use_sim_time": "false", "frame_id": base, "depth_topic": depth,
   29                                "localization": "false", "rviz": "false"}.items(),
   30              condition=IfCondition(LaunchConfiguration("start_slam")),
   31          ),
   32          Node(
   33              package="booster_t2_slam", executable="physical_frontier", output="screen",
   34              parameters=[{
   35                  "hardware_motion": ParameterValue(LaunchConfiguration("hardware_motion"), value_type=bool),
   36                  "base_frame": ParameterValue(base, value_type=str),
   37                  "depth_topic": ParameterValue(depth, value_type=str),
   38                  "clearance_m": ParameterValue(LaunchConfiguration("clearance_m"), value_type=float),
   39              }],
   40          ),
   41          Node(
   42              package="rviz2", executable="rviz2", name="physical_exploration_rviz",
   43              condition=IfCondition(LaunchConfiguration("exploration_rviz")),
   44              arguments=["-d", str(share / "config/physical_navigation.rviz")],
   45          ),
   46      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Run RGB-D SLAM and frontier exploration with hardware motion opt-in.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription | Python import | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 16 | share = Path(get_package_share_directory("booster_t2_slam")) | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 17 | depth = LaunchConfiguration("depth_topic") | Assignment / annotation | Updates depth from LaunchConfiguration('depth_topic'). | Evaluated in generate_launch_description; state changes may affect later calls. | depth |
| 18 | base = LaunchConfiguration("base_frame") | Assignment / annotation | Updates base from LaunchConfiguration('base_frame'). | Evaluated in generate_launch_description; state changes may affect later calls. | base |
| 19 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('hardware_motion', default_value='false', choices=['true', 'false']), DeclareLaunchArgument('start_slam…. | Control and any result return to the caller. | Caller |
| 20 | DeclareLaunchArgument("hardware_motion", default_value="false", choices=["true", "false"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'hardware_motion', default_value='false', choices=['true', 'false']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 21 | DeclareLaunchArgument("start_slam", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'start_slam', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 22 | DeclareLaunchArgument("exploration_rviz", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'exploration_rviz', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 23 | DeclareLaunchArgument("base_frame", default_value="base_footprint"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'base_frame', default_value='base_footprint'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 24 | DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_topic', default_value='/boostercamera/head/depth'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 25 | DeclareLaunchArgument("clearance_m", default_value="0.45"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'clearance_m', default_value='0.45'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 26 | IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch/physical_robot.launch.py')), launch_arguments={'use_sim_time': 'false', 'frame_id': base, 'depth_topic': depth, 'localizatio…. Runs in generate_launch_description. | IncludeLaunchDescription |
| 27 | PythonLaunchDescriptionSource(str(share / "launch/physical_robot.launch.py")), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch/physical_robot.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 28 | launch_arguments={"use_sim_time": "false", "frame_id": base, "depth_topic": depth, | Function or method call | Applies {'use_sim_time': 'false', 'frame_id': base, 'depth_topic': depth, 'localization': 'false', 'rviz': 'false'}.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | {'use_sim_time': 'false', 'frame_id': base, 'depth_topic': depth, 'localization': 'false', 'rviz': 'false'}.items |
| 29 | "localization": "false", "rviz": "false"}.items(), | Statement / continuation | Contributes "localization": "false", "rviz": "false"}.items(), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 30 | condition=IfCondition(LaunchConfiguration("start_slam")), | Function or method call | Applies IfCondition to LaunchConfiguration('start_slam'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 31 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='physical_frontier', output='screen', parameters=[{'hardware_motion': ParameterValue(LaunchConfiguration('hardware_motion'), value_type=…. Runs in generate_launch_description. | Node |
| 33 | package="booster_t2_slam", executable="physical_frontier", output="screen", | Statement / continuation | Contributes package="booster_t2_slam", executable="physical_frontier", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 34 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 | "hardware_motion": ParameterValue(LaunchConfiguration("hardware_motion"), value_type=bool), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('hardware_motion'), value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 36 | "base_frame": ParameterValue(base, value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | base, value_type=str. Runs in generate_launch_description. | ParameterValue |
| 37 | "depth_topic": ParameterValue(depth, value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | depth, value_type=str. Runs in generate_launch_description. | ParameterValue |
| 38 | "clearance_m": ParameterValue(LaunchConfiguration("clearance_m"), value_type=float), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('clearance_m'), value_type=float. Runs in generate_launch_description. | ParameterValue |
| 39 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 40 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rviz2', executable='rviz2', name='physical_exploration_rviz', condition=IfCondition(LaunchConfiguration('exploration_rviz')), arguments=['-d', str(share / 'config/ph…. Runs in generate_launch_description. | Node |
| 42 | package="rviz2", executable="rviz2", name="physical_exploration_rviz", | Statement / continuation | Contributes package="rviz2", executable="rviz2", name="physical_exploration_rviz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 43 | condition=IfCondition(LaunchConfiguration("exploration_rviz")), | Function or method call | Applies IfCondition to LaunchConfiguration('exploration_rviz'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 44 | arguments=["-d", str(share / "config/physical_navigation.rviz")], | Function or method call | Applies str to share / 'config/physical_navigation.rviz'. | Runs when generate_launch_description reaches the expression. | str |
| 45 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1771fecb1e0bf9"></a>

#### 10.177 Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_navigation_preview.launch.py

- Package and format booster_t2_slam · python · hardware-facing or SDK; inspect gates. 60 lines.
- Role ROS launch graph for physical navigation preview.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/config/physical_navigation.rviz](part_015.md#f-9ca4f0e266e84f), [Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml](part_015.md#f-a16fb98559635a).
- Referenced by No incoming static filename match.
- Definitions head_publisher L15, generate_launch_description L33, include L36.

**Original source with line numbers**

```python
    1  """Build a live hardware map and preview RViz routes without driving the robot."""
    2  
    3  from pathlib import Path
    4  
    5  from ament_index_python.packages import get_package_share_directory
    6  from launch import LaunchDescription
    7  from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
    8  from launch.conditions import IfCondition
    9  from launch.launch_description_sources import PythonLaunchDescriptionSource
   10  from launch.substitutions import LaunchConfiguration
   11  from launch_ros.actions import Node
   12  from launch_ros.parameter_descriptions import ParameterValue
   13  
   14  
   15  def head_publisher(context):
   16      urdf = LaunchConfiguration("head_urdf").perform(context)
   17      if not urdf:
   18          return []
   19      # The operator supplies the calibrated description and stamped measured joints.
   20      description = Path(urdf).expanduser().read_text(encoding="utf-8")
   21      return [Node(
   22          package="robot_state_publisher", executable="robot_state_publisher",
   23          name="physical_head_state_publisher",
   24          parameters=[{
   25              "robot_description": ParameterValue(description, value_type=str),
   26              "use_sim_time": False,
   27              "publish_frequency": 50.0,
   28          }],
   29          remappings=[("joint_states", LaunchConfiguration("head_joint_states"))],
   30      )]
   31  
   32  
   33  def generate_launch_description():
   34      share = Path(get_package_share_directory("booster_t2_slam"))
   35  
   36      def include(name, **arguments):
   37          return IncludeLaunchDescription(
   38              PythonLaunchDescriptionSource(str(share / "launch" / name)),
   39              launch_arguments=arguments.items(),
   40          )
   41  
   42      return LaunchDescription([
   43          DeclareLaunchArgument("preview_rviz", default_value="true"),
   44          DeclareLaunchArgument("head_urdf", default_value="",
   45                                description="Optional calibrated URDF for head TF"),
   46          DeclareLaunchArgument("head_joint_states", default_value="/joint_states",
   47                                description="Stamped measured joint angles for the supplied URDF"),
   48          DeclareLaunchArgument("navigation_config",
   49                                default_value=str(share / "config/rgbd_navigation.yaml")),
   50          OpaqueFunction(function=head_publisher),
   51          include("physical_robot.launch.py", use_sim_time="false", rviz="false"),
   52          include("rgbd_navigation.launch.py", use_sim_time="false",
   53                  navigation_config=LaunchConfiguration("navigation_config")),
   54          Node(
   55              package="rviz2", executable="rviz2", name="physical_navigation_preview",
   56              condition=IfCondition(LaunchConfiguration("preview_rviz")),
   57              arguments=["-d", str(share / "config/physical_navigation.rviz")],
   58              parameters=[{"use_sim_time": False}],
   59          ),
   60      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Build a live hardware map and preview RViz routes without driving the robot.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction | Python import | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | def head_publisher(context): | Function definition | Binds head_publisher with arguments context . | Defines the callable during module or class initialization; body runs on invocation. | head_publisher |
| 16 | urdf = LaunchConfiguration("head_urdf").perform(context) | Assignment / annotation | Updates urdf from LaunchConfiguration('head_urdf').perform(context). | Evaluated in head_publisher; state changes may affect later calls. | urdf |
| 17 | if not urdf: | Conditional | Checks not urdf. | Only the matching branch executes in head_publisher. | Branch body |
| 18 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 19 | # The operator supplies the calibrated description and stamped measured joints. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | description = Path(urdf).expanduser().read_text(encoding="utf-8") | API call | Invokes Path(urdf).expanduser().read_text with the resolved arguments. | encoding='utf-8'. Runs in head_publisher. | Path(urdf).expanduser().read_text |
| 21 | return [Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='robot_state_publisher', executable='robot_state_publisher', name='physical_head_state_publisher', parameters=[{'robot_description': ParameterValue(description, value…. Runs in head_publisher. | Node |
| 22 | package="robot_state_publisher", executable="robot_state_publisher", | Statement / continuation | Contributes package="robot_state_publisher", executable="robot_state_publisher", to the surrounding expression, declaration or configuration. | Interpreted in head_publisher; effects depend on adjacent lines. | Enclosing construct |
| 23 | name="physical_head_state_publisher", | Statement / continuation | Contributes name="physical_head_state_publisher", to the surrounding expression, declaration or configuration. | Interpreted in head_publisher; effects depend on adjacent lines. | Enclosing construct |
| 24 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in head_publisher; effects depend on adjacent lines. | Enclosing construct |
| 25 | "robot_description": ParameterValue(description, value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | description, value_type=str. Runs in head_publisher. | ParameterValue |
| 26 | "use_sim_time": False, | Statement / continuation | Contributes "use_sim_time": False, to the surrounding expression, declaration or configuration. | Interpreted in head_publisher; effects depend on adjacent lines. | Enclosing construct |
| 27 | "publish_frequency": 50.0, | Statement / continuation | Contributes "publish_frequency": 50.0, to the surrounding expression, declaration or configuration. | Interpreted in head_publisher; effects depend on adjacent lines. | Enclosing construct |
| 28 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in head_publisher; effects depend on adjacent lines. | Enclosing construct |
| 29 | remappings=[("joint_states", LaunchConfiguration("head_joint_states"))], | Function or method call | Applies LaunchConfiguration to 'head_joint_states'. | Runs when head_publisher reaches the expression. | LaunchConfiguration |
| 30 | )] | Statement / continuation | Contributes )] to the surrounding expression, declaration or configuration. | Interpreted in head_publisher; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 34 | share = Path(get_package_share_directory("booster_t2_slam")) | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def include(name, **arguments): | Function definition | Binds include with arguments name, **arguments . | Defines the callable during module or class initialization; body runs on invocation. | include |
| 37 | return IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch' / name)), launch_arguments=arguments.items(). Runs in generate_launch_description.include. | IncludeLaunchDescription |
| 38 | PythonLaunchDescriptionSource(str(share / "launch" / name)), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch' / name). | Runs when generate_launch_description.include reaches the expression. | PythonLaunchDescriptionSource |
| 39 | launch_arguments=arguments.items(), | Function or method call | Applies arguments.items to the configured arguments. | Runs when generate_launch_description.include reaches the expression. | arguments.items |
| 40 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('preview_rviz', default_value='true'), DeclareLaunchArgument('head_urdf', default_value='', description…. | Control and any result return to the caller. | Caller |
| 43 | DeclareLaunchArgument("preview_rviz", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'preview_rviz', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 44 | DeclareLaunchArgument("head_urdf", default_value="", | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'head_urdf', default_value='', description='Optional calibrated URDF for head TF'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 45 | description="Optional calibrated URDF for head TF"), | Statement / continuation | Contributes description="Optional calibrated URDF for head TF"), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 46 | DeclareLaunchArgument("head_joint_states", default_value="/joint_states", | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'head_joint_states', default_value='/joint_states', description='Stamped measured joint angles for the supplied URDF'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 47 | description="Stamped measured joint angles for the supplied URDF"), | Statement / continuation | Contributes description="Stamped measured joint angles for the supplied URDF"), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 | DeclareLaunchArgument("navigation_config", | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'navigation_config', default_value=str(share / 'config/rgbd_navigation.yaml'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 49 | default_value=str(share / "config/rgbd_navigation.yaml")), | Function or method call | Applies str to share / 'config/rgbd_navigation.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 50 | OpaqueFunction(function=head_publisher), | Function or method call | Applies OpaqueFunction to the configured arguments. | Runs when generate_launch_description reaches the expression. | OpaqueFunction |
| 51 | include("physical_robot.launch.py", use_sim_time="false", rviz="false"), | Function or method call | Applies include to 'physical_robot.launch.py'. | Runs when generate_launch_description reaches the expression. | include |
| 52 | include("rgbd_navigation.launch.py", use_sim_time="false", | Function or method call | Applies include to 'rgbd_navigation.launch.py'. | Runs when generate_launch_description reaches the expression. | include |
| 53 | navigation_config=LaunchConfiguration("navigation_config")), | Function or method call | Applies LaunchConfiguration to 'navigation_config'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 54 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rviz2', executable='rviz2', name='physical_navigation_preview', condition=IfCondition(LaunchConfiguration('preview_rviz')), arguments=['-d', str(share / 'config/phys…. Runs in generate_launch_description. | Node |
| 55 | package="rviz2", executable="rviz2", name="physical_navigation_preview", | Statement / continuation | Contributes package="rviz2", executable="rviz2", name="physical_navigation_preview", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 56 | condition=IfCondition(LaunchConfiguration("preview_rviz")), | Function or method call | Applies IfCondition to LaunchConfiguration('preview_rviz'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 57 | arguments=["-d", str(share / "config/physical_navigation.rviz")], | Function or method call | Applies str to share / 'config/physical_navigation.rviz'. | Runs when generate_launch_description reaches the expression. | str |
| 58 | parameters=[{"use_sim_time": False}], | Statement / continuation | Contributes parameters=[{"use_sim_time": False}], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 59 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-10e859555ab1c9"></a>

#### 10.178 Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py

- Package and format booster_t2_slam · python · hardware-facing or SDK; inspect gates. 14 lines.
- Role ROS launch graph for physical robot.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](#f-30a8576839ff4e).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_exploration.launch.py](#f-63e03bf2b6dbae).
- Definitions generate_launch_description L10.

**Original source with line numbers**

```python
    1  """Consume the configured Booster T2 ROS inputs. No robot command nodes are launched."""
    2  
    3  from pathlib import Path
    4  from ament_index_python.packages import get_package_share_directory
    5  from launch import LaunchDescription
    6  from launch.actions import IncludeLaunchDescription
    7  from launch.launch_description_sources import PythonLaunchDescriptionSource
    8  
    9  
   10  def generate_launch_description():
   11      share = Path(get_package_share_directory("booster_t2_slam"))
   12      return LaunchDescription([
   13          IncludeLaunchDescription(PythonLaunchDescriptionSource(str(share / "launch/slam.launch.py"))),
   14      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Consume the configured Booster T2 ROS inputs. No robot command nodes are launched.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch.actions import IncludeLaunchDescription | Python import | from launch.actions import IncludeLaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 11 | share = Path(get_package_share_directory("booster_t2_slam")) | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 12 | return LaunchDescription([ | Return | Exits with LaunchDescription([IncludeLaunchDescription(PythonLaunchDescriptionSource(str(share / 'launch/slam.launch.py')))]). | Control and any result return to the caller. | Caller |
| 13 | IncludeLaunchDescription(PythonLaunchDescriptionSource(str(share / "launch/slam.launch.py"))), | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch/slam.launch.py')). Runs in generate_launch_description. | IncludeLaunchDescription |
| 14 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8942c0cf4469fc"></a>

#### 10.179 Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py

- Package and format booster_t2_slam · python · mode depends on caller. 172 lines.
- Role ROS launch graph for rgbd mapping.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](#f-7681604cc3607f), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](#f-e98706b933c47e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](#f-30a8576839ff4e), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py](#f-d3f4ca0512075d).
- Definitions generate_launch_description L12.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import os
    4  
    5  from ament_index_python.packages import get_package_share_directory
    6  from launch import LaunchDescription
    7  from launch.actions import DeclareLaunchArgument
    8  from launch.actions import IncludeLaunchDescription
    9  from launch.launch_description_sources import PythonLaunchDescriptionSource
   10  from launch.substitutions import IfElseSubstitution, LaunchConfiguration
   11  
   12  def generate_launch_description():
   13      use_sim_time = LaunchConfiguration("use_sim_time")
   14      rviz = LaunchConfiguration("rviz")
   15      rtabmap_viz = LaunchConfiguration("rtabmap_viz")
   16  
   17      official_launch = os.path.join(
   18          get_package_share_directory("rtabmap_launch"),
   19          "launch",
   20          "rtabmap.launch.py",
   21      )
   22  
   23      database_path = LaunchConfiguration("database_path")
   24  
   25      rtabmap = IncludeLaunchDescription(
   26          PythonLaunchDescriptionSource(official_launch),
   27          launch_arguments={
   28              # Runtime
   29              "use_sim_time": use_sim_time,
   30              "localization": LaunchConfiguration("localization"),
   31              "initial_pose": LaunchConfiguration("initial_pose"),
   32              "namespace": "rtabmap",
   33              # RTAB-Map always creates a GPS subscription. Keep it hidden and unused.
   34              "gps_topic": "_unused_gps",
   35  
   36              # Robot and TF frames
   37              "frame_id": LaunchConfiguration("frame_id"),
   38              "map_frame_id": "map",
   39  
   40              # Select TF-based odometry when a robot already publishes it.
   41              "odom_frame_id": LaunchConfiguration("odom_frame_id"),
   42              "odom_topic": LaunchConfiguration("odom_topic"),
   43              "vo_frame_id": LaunchConfiguration("vo_frame_id"),
   44              "odom_guess_frame_id": LaunchConfiguration("odom_guess_frame_id"),
   45  
   46              # RTAB-Map publishes map -> the configured odometry frame.
   47              "publish_tf_map": "true",
   48  
   49              "visual_odometry": LaunchConfiguration("visual_odometry"),
   50              "icp_odometry": "false",
   51              "publish_tf_odom": LaunchConfiguration("visual_odometry"),
   52  
   53              # Pre-synchronize RGB, depth and CameraInfo.
   54              "approx_sync": LaunchConfiguration("approx_sync"),
   55              "rgbd_sync": LaunchConfiguration("rgbd_sync"),
   56              "approx_rgbd_sync": LaunchConfiguration("approx_rgbd_sync"),
   57              "subscribe_rgbd": LaunchConfiguration("rgbd_sync"),
   58              "rgbd_topic": "rgbd_image",
   59              "topic_queue_size": "10",
   60              "sync_queue_size": "10",
   61  
   62              # Booster T2 RGB-D camera topics
   63              "rgb_topic": LaunchConfiguration("rgb_topic"),
   64              "depth_topic": LaunchConfiguration("depth_topic"),
   65              "camera_info_topic": LaunchConfiguration("camera_info_topic"),
   66  
   67              # Do not subscribe to LiDAR in this visual-only test.
   68              "subscribe_scan": "false",
   69              "subscribe_scan_cloud": "false",
   70  
   71              # Use raw camera topics.
   72              "compressed": "false",
   73              "qos": LaunchConfiguration("qos"),
   74              "imu_topic": LaunchConfiguration("imu_topic"),
   75              "ground_truth_frame_id": LaunchConfiguration("ground_truth_frame_id"),
   76  
   77              # Preserve the Booster T2 mapping database.
   78              "database_path": database_path,
   79              "args": [
   80                  LaunchConfiguration("slam_args"),
   81                  IfElseSubstitution(
   82                      LaunchConfiguration("planar_registration"),
   83                      if_value=" --Reg/Force3DoF true",
   84                      else_value="",
   85                  ),
   86                  IfElseSubstitution(
   87                      LaunchConfiguration("compact_depth"),
   88                      if_value=" --Mem/SaveDepth16Format true --Mem/DepthCompressionFormat .rvl",
   89                      else_value="",
   90                  ),
   91              ],
   92  
   93              # Optional visualization
   94              "rviz": rviz,
   95              "rviz_cfg": LaunchConfiguration("rviz_cfg"),
   96              "rtabmap_viz": rtabmap_viz,
   97          }.items(),
   98      )
   99  
  100      return LaunchDescription([
  101          DeclareLaunchArgument("planar_registration", default_value="false", choices=["true", "false"]),
  102          DeclareLaunchArgument("compact_depth", default_value="false", choices=["true", "false"]),
  103          DeclareLaunchArgument("localization", default_value="false"),
  104          DeclareLaunchArgument("initial_pose", default_value=""),
  105          DeclareLaunchArgument("odom_topic", default_value="/rtabmap/odom"),
  106          DeclareLaunchArgument("vo_frame_id", default_value="odom"),
  107          DeclareLaunchArgument("approx_sync", default_value="false"),
  108          DeclareLaunchArgument("rgbd_sync", default_value="true"),
  109          DeclareLaunchArgument("qos", default_value="2"),
  110          DeclareLaunchArgument("imu_topic", default_value="/imu/data"),
  111          DeclareLaunchArgument("ground_truth_frame_id", default_value=""),
  112          DeclareLaunchArgument(
  113              "frame_id", default_value="camera_link", description="Frame tracked by visual odometry",
  114          ),
  115          DeclareLaunchArgument(
  116              "odom_frame_id", default_value="", description="External odometry TF frame",
  117          ),
  118          DeclareLaunchArgument(
  119              "visual_odometry", default_value="true", description="Run RGB-D visual odometry",
  120          ),
  121          DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),
  122          DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
  123          DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),
  124          DeclareLaunchArgument("odom_guess_frame_id", default_value=""),
  125          DeclareLaunchArgument(
  126              "slam_args",
  127              default_value=(
  128                  "--Grid/Sensor 1 --Grid/3D true "
  129                  "--Grid/CellSize 0.05 --Grid/RangeMax 6.0"
  130              ),
  131          ),
  132  
  133          DeclareLaunchArgument(
  134              "use_sim_time",
  135              default_value="false",
  136              description="Use simulated ROS time",
  137          ),
  138  
  139          DeclareLaunchArgument(
  140              "approx_rgbd_sync",
  141              default_value="true",
  142              description="Allow RGB, depth, and camera info timestamps to differ",
  143          ),
  144  
  145          DeclareLaunchArgument(
  146              "rviz",
  147              default_value="false",
  148              description="Start RViz2 with RTAB-Map configuration",
  149          ),
  150  
  151          DeclareLaunchArgument(
  152              "rviz_cfg",
  153              default_value=os.path.join(os.path.dirname(official_launch), "config", "rgbd.rviz"),
  154              description="RViz display configuration",
  155          ),
  156  
  157          DeclareLaunchArgument(
  158              "rtabmap_viz",
  159              default_value="false",
  160              description="Start the RTAB-Map graphical interface",
  161          ),
  162  
  163          DeclareLaunchArgument(
  164              "database_path",
  165              default_value=os.path.expanduser(
  166                  "~/.ros/booster_t2_rgbd_mapping.db"
  167              ),
  168              description="SLAM database path",
  169          ),
  170  
  171          rtabmap,
  172      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch.actions import IncludeLaunchDescription | Python import | from launch.actions import IncludeLaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch.substitutions import IfElseSubstitution, LaunchConfiguration | Python import | from launch.substitutions import IfElseSubstitution, LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 13 | use_sim_time = LaunchConfiguration("use_sim_time") | Assignment / annotation | Updates use_sim_time from LaunchConfiguration('use_sim_time'). | Evaluated in generate_launch_description; state changes may affect later calls. | use_sim_time |
| 14 | rviz = LaunchConfiguration("rviz") | Assignment / annotation | Updates rviz from LaunchConfiguration('rviz'). | Evaluated in generate_launch_description; state changes may affect later calls. | rviz |
| 15 | rtabmap_viz = LaunchConfiguration("rtabmap_viz") | Assignment / annotation | Updates rtabmap_viz from LaunchConfiguration('rtabmap_viz'). | Evaluated in generate_launch_description; state changes may affect later calls. | rtabmap_viz |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | official_launch = os.path.join( | Assignment / annotation | Updates official_launch from os.path.join(get_package_share_directory('rtabmap_launch'), 'launch', 'rtabmap.launch.py'). | Evaluated in generate_launch_description; state changes may affect later calls. | official_launch |
| 18 | get_package_share_directory("rtabmap_launch"), | Function or method call | Applies get_package_share_directory to 'rtabmap_launch'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 19 | "launch", | Statement / continuation | Contributes "launch", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | "rtabmap.launch.py", | Statement / continuation | Contributes "rtabmap.launch.py", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | database_path = LaunchConfiguration("database_path") | Assignment / annotation | Updates database_path from LaunchConfiguration('database_path'). | Evaluated in generate_launch_description; state changes may affect later calls. | database_path |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | rtabmap = IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(official_launch), launch_arguments={'use_sim_time': use_sim_time, 'localization': LaunchConfiguration('localization'), 'initial_pose': LaunchCon…. Runs in generate_launch_description. | IncludeLaunchDescription |
| 26 | PythonLaunchDescriptionSource(official_launch), | Function or method call | Applies PythonLaunchDescriptionSource to official_launch. | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 27 | launch_arguments={ | Function or method call | Applies {'use_sim_time': use_sim_time, 'localization': LaunchConfiguration('localization'), 'initial_pose': LaunchConfiguration('initial_pose'), 'namespace': 'rtabmap', 'gps_topic': '_unused_gps', 'frame_id': LaunchConfiguration('frame_id'), 'map_frame_id': 'map', 'odom_frame_id': LaunchConfiguration('odom_frame_id'), 'odom_topic': LaunchConfiguration('odom_topic'), 'vo_frame_id': LaunchConfiguration('vo_frame_id'), 'odom_guess_frame_id': LaunchConfiguration('odom_guess_frame_id'), 'publish_tf_map': 'true', 'visual_odometry': LaunchConfiguration('visual_odometry'), 'icp_odometry': 'false', 'publish_tf_odom': LaunchConfiguration('visual_odometry'), 'approx_sync': LaunchConfiguration('approx_sync'), 'rgbd_sync': LaunchConfiguration('rgbd_sync'), 'approx_rgbd_sync': LaunchConfiguration('approx_rgbd_sync'), 'subscribe_rgbd': LaunchConfiguration('rgbd_sync'), 'rgbd_topic': 'rgbd_image', 'topic_queue_size': '10', 'sync_queue_size': '10', 'rgb_topic': LaunchConfiguration('rgb_topic'), 'depth_topic': LaunchConfiguration('depth_topic'), 'camera_info_topic': LaunchConfiguration('camera_info_topic'), 'subscribe_scan': 'false', 'subscribe_scan_cloud': 'false', 'compressed': 'false', 'qos': LaunchConfiguration('qos'), 'imu_topic': LaunchConfiguration('imu_topic'), 'ground_truth_frame_id': LaunchConfiguration('ground_truth_frame_id'), 'database_path': database_path, 'args': [LaunchConfiguration('slam_args'), IfElseSubstitution(LaunchConfiguration('planar_registration'), if_value=' --Reg/Force3DoF true', else_value=''), IfElseSubstitution(LaunchConfiguration('compact_depth'), if_value=' --Mem/SaveDepth16Format true --Mem/DepthCompressionFormat .rvl', else_value='')], 'rviz': rviz, 'rviz_cfg': LaunchConfiguration('rviz_cfg'), 'rtabmap_viz': rtabmap_viz}.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | {'use_sim_time': use_sim_time, 'localization': LaunchConfiguration('localization'), 'initial_pose': LaunchConfiguration('initial_pose'), 'namespace': 'rtabmap', 'gps_topic': '_unused_gps', 'frame_id': LaunchConfiguration('frame_id'), 'map_frame_id': 'map', 'odom_frame_id': LaunchConfiguration('odom_frame_id'), 'odom_topic': LaunchConfiguration('odom_topic'), 'vo_frame_id': LaunchConfiguration('vo_frame_id'), 'odom_guess_frame_id': LaunchConfiguration('odom_guess_frame_id'), 'publish_tf_map': 'true', 'visual_odometry': LaunchConfiguration('visual_odometry'), 'icp_odometry': 'false', 'publish_tf_odom': LaunchConfiguration('visual_odometry'), 'approx_sync': LaunchConfiguration('approx_sync'), 'rgbd_sync': LaunchConfiguration('rgbd_sync'), 'approx_rgbd_sync': LaunchConfiguration('approx_rgbd_sync'), 'subscribe_rgbd': LaunchConfiguration('rgbd_sync'), 'rgbd_topic': 'rgbd_image', 'topic_queue_size': '10', 'sync_queue_size': '10', 'rgb_topic': LaunchConfiguration('rgb_topic'), 'depth_topic': LaunchConfiguration('depth_topic'), 'camera_info_topic': LaunchConfiguration('camera_info_topic'), 'subscribe_scan': 'false', 'subscribe_scan_cloud': 'false', 'compressed': 'false', 'qos': LaunchConfiguration('qos'), 'imu_topic': LaunchConfiguration('imu_topic'), 'ground_truth_frame_id': LaunchConfiguration('ground_truth_frame_id'), 'database_path': database_path, 'args': [LaunchConfiguration('slam_args'), IfElseSubstitution(LaunchConfiguration('planar_registration'), if_value=' --Reg/Force3DoF true', else_value=''), IfElseSubstitution(LaunchConfiguration('compact_depth'), if_value=' --Mem/SaveDepth16Format true --Mem/DepthCompressionFormat .rvl', else_value='')], 'rviz': rviz, 'rviz_cfg': LaunchConfiguration('rviz_cfg'), 'rtabmap_viz': rtabmap_viz}.items |
| 28 | # Runtime | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | "use_sim_time": use_sim_time, | Statement / continuation | Contributes "use_sim_time": use_sim_time, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 30 | "localization": LaunchConfiguration("localization"), | Function or method call | Applies LaunchConfiguration to 'localization'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 31 | "initial_pose": LaunchConfiguration("initial_pose"), | Function or method call | Applies LaunchConfiguration to 'initial_pose'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 32 | "namespace": "rtabmap", | Statement / continuation | Contributes "namespace": "rtabmap", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 33 | # RTAB-Map always creates a GPS subscription. Keep it hidden and unused. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | "gps_topic": "_unused_gps", | Statement / continuation | Contributes "gps_topic": "_unused_gps", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | # Robot and TF frames | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | "frame_id": LaunchConfiguration("frame_id"), | Function or method call | Applies LaunchConfiguration to 'frame_id'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 38 | "map_frame_id": "map", | Statement / continuation | Contributes "map_frame_id": "map", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | # Select TF-based odometry when a robot already publishes it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | "odom_frame_id": LaunchConfiguration("odom_frame_id"), | Function or method call | Applies LaunchConfiguration to 'odom_frame_id'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 42 | "odom_topic": LaunchConfiguration("odom_topic"), | Function or method call | Applies LaunchConfiguration to 'odom_topic'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 43 | "vo_frame_id": LaunchConfiguration("vo_frame_id"), | Function or method call | Applies LaunchConfiguration to 'vo_frame_id'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 44 | "odom_guess_frame_id": LaunchConfiguration("odom_guess_frame_id"), | Function or method call | Applies LaunchConfiguration to 'odom_guess_frame_id'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | # RTAB-Map publishes map -&gt; the configured odometry frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | "publish_tf_map": "true", | Statement / continuation | Contributes "publish_tf_map": "true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | "visual_odometry": LaunchConfiguration("visual_odometry"), | Function or method call | Applies LaunchConfiguration to 'visual_odometry'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 50 | "icp_odometry": "false", | Statement / continuation | Contributes "icp_odometry": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 51 | "publish_tf_odom": LaunchConfiguration("visual_odometry"), | Function or method call | Applies LaunchConfiguration to 'visual_odometry'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | # Pre-synchronize RGB, depth and CameraInfo. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | "approx_sync": LaunchConfiguration("approx_sync"), | Function or method call | Applies LaunchConfiguration to 'approx_sync'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 55 | "rgbd_sync": LaunchConfiguration("rgbd_sync"), | Function or method call | Applies LaunchConfiguration to 'rgbd_sync'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 56 | "approx_rgbd_sync": LaunchConfiguration("approx_rgbd_sync"), | Function or method call | Applies LaunchConfiguration to 'approx_rgbd_sync'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 57 | "subscribe_rgbd": LaunchConfiguration("rgbd_sync"), | Function or method call | Applies LaunchConfiguration to 'rgbd_sync'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 58 | "rgbd_topic": "rgbd_image", | Statement / continuation | Contributes "rgbd_topic": "rgbd_image", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 59 | "topic_queue_size": "10", | Statement / continuation | Contributes "topic_queue_size": "10", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | "sync_queue_size": "10", | Statement / continuation | Contributes "sync_queue_size": "10", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | # Booster T2 RGB-D camera topics | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | "rgb_topic": LaunchConfiguration("rgb_topic"), | Function or method call | Applies LaunchConfiguration to 'rgb_topic'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 64 | "depth_topic": LaunchConfiguration("depth_topic"), | Function or method call | Applies LaunchConfiguration to 'depth_topic'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 65 | "camera_info_topic": LaunchConfiguration("camera_info_topic"), | Function or method call | Applies LaunchConfiguration to 'camera_info_topic'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | # Do not subscribe to LiDAR in this visual-only test. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | "subscribe_scan": "false", | Statement / continuation | Contributes "subscribe_scan": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 69 | "subscribe_scan_cloud": "false", | Statement / continuation | Contributes "subscribe_scan_cloud": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # Use raw camera topics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | "compressed": "false", | Statement / continuation | Contributes "compressed": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 73 | "qos": LaunchConfiguration("qos"), | Function or method call | Applies LaunchConfiguration to 'qos'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 74 | "imu_topic": LaunchConfiguration("imu_topic"), | Function or method call | Applies LaunchConfiguration to 'imu_topic'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 75 | "ground_truth_frame_id": LaunchConfiguration("ground_truth_frame_id"), | Function or method call | Applies LaunchConfiguration to 'ground_truth_frame_id'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | # Preserve the Booster T2 mapping database. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | "database_path": database_path, | Statement / continuation | Contributes "database_path": database_path, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 79 | "args": [ | Statement / continuation | Contributes "args": [ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 80 | LaunchConfiguration("slam_args"), | Function or method call | Applies LaunchConfiguration to 'slam_args'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 81 | IfElseSubstitution( | Function or method call | Applies IfElseSubstitution to LaunchConfiguration('planar_registration'). | Runs when generate_launch_description reaches the expression. | IfElseSubstitution |
| 82 | LaunchConfiguration("planar_registration"), | Function or method call | Applies LaunchConfiguration to 'planar_registration'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 83 | if_value=" --Reg/Force3DoF true", | Statement / continuation | Contributes if_value=" --Reg/Force3DoF true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 84 | else_value="", | Statement / continuation | Contributes else_value="", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 85 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | IfElseSubstitution( | Function or method call | Applies IfElseSubstitution to LaunchConfiguration('compact_depth'). | Runs when generate_launch_description reaches the expression. | IfElseSubstitution |
| 87 | LaunchConfiguration("compact_depth"), | Function or method call | Applies LaunchConfiguration to 'compact_depth'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 88 | if_value=" --Mem/SaveDepth16Format true --Mem/DepthCompressionFormat .rvl", | Statement / continuation | Contributes if_value=" --Mem/SaveDepth16Format true --Mem/DepthCompressionFormat .rvl", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 89 | else_value="", | Statement / continuation | Contributes else_value="", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 90 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | # Optional visualization | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | "rviz": rviz, | Statement / continuation | Contributes "rviz": rviz, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 95 | "rviz_cfg": LaunchConfiguration("rviz_cfg"), | Function or method call | Applies LaunchConfiguration to 'rviz_cfg'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 96 | "rtabmap_viz": rtabmap_viz, | Statement / continuation | Contributes "rtabmap_viz": rtabmap_viz, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 97 | }.items(), | Statement / continuation | Contributes }.items(), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 98 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('planar_registration', default_value='false', choices=['true', 'false']), DeclareLaunchArgument('compac…. | Control and any result return to the caller. | Caller |
| 101 | DeclareLaunchArgument("planar_registration", default_value="false", choices=["true", "false"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'planar_registration', default_value='false', choices=['true', 'false']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 102 | DeclareLaunchArgument("compact_depth", default_value="false", choices=["true", "false"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'compact_depth', default_value='false', choices=['true', 'false']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 103 | DeclareLaunchArgument("localization", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'localization', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 104 | DeclareLaunchArgument("initial_pose", default_value=""), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'initial_pose', default_value=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 105 | DeclareLaunchArgument("odom_topic", default_value="/rtabmap/odom"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_topic', default_value='/rtabmap/odom'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 106 | DeclareLaunchArgument("vo_frame_id", default_value="odom"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'vo_frame_id', default_value='odom'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 107 | DeclareLaunchArgument("approx_sync", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'approx_sync', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 108 | DeclareLaunchArgument("rgbd_sync", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgbd_sync', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 109 | DeclareLaunchArgument("qos", default_value="2"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos', default_value='2'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 110 | DeclareLaunchArgument("imu_topic", default_value="/imu/data"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'imu_topic', default_value='/imu/data'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 111 | DeclareLaunchArgument("ground_truth_frame_id", default_value=""), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'ground_truth_frame_id', default_value=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 112 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'frame_id', default_value='camera_link', description='Frame tracked by visual odometry'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 113 | "frame_id", default_value="camera_link", description="Frame tracked by visual odometry", | Statement / continuation | Contributes "frame_id", default_value="camera_link", description="Frame tracked by visual odometry", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 114 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_frame_id', default_value='', description='External odometry TF frame'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 116 | "odom_frame_id", default_value="", description="External odometry TF frame", | Statement / continuation | Contributes "odom_frame_id", default_value="", description="External odometry TF frame", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 117 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'visual_odometry', default_value='true', description='Run RGB-D visual odometry'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 119 | "visual_odometry", default_value="true", description="Run RGB-D visual odometry", | Statement / continuation | Contributes "visual_odometry", default_value="true", description="Run RGB-D visual odometry", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 120 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgb_topic', default_value='/boostercamera/head/rgb'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 122 | DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_topic', default_value='/boostercamera/head/depth'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 123 | DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_info_topic', default_value='/boostercamera/head/rgb/camera_info'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 124 | DeclareLaunchArgument("odom_guess_frame_id", default_value=""), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_guess_frame_id', default_value=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 125 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'slam_args', default_value='--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 126 | "slam_args", | Statement / continuation | Contributes "slam_args", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 127 | default_value=( | Statement / continuation | Contributes default_value=( to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 128 | "--Grid/Sensor 1 --Grid/3D true " | Statement / continuation | Contributes "--Grid/Sensor 1 --Grid/3D true " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 129 | "--Grid/CellSize 0.05 --Grid/RangeMax 6.0" | Statement / continuation | Contributes "--Grid/CellSize 0.05 --Grid/RangeMax 6.0" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 130 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_sim_time', default_value='false', description='Use simulated ROS time'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 134 | "use_sim_time", | Statement / continuation | Contributes "use_sim_time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 135 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 136 | description="Use simulated ROS time", | Statement / continuation | Contributes description="Use simulated ROS time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 137 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'approx_rgbd_sync', default_value='true', description='Allow RGB, depth, and camera info timestamps to differ'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 140 | "approx_rgbd_sync", | Statement / continuation | Contributes "approx_rgbd_sync", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 141 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 142 | description="Allow RGB, depth, and camera info timestamps to differ", | Statement / continuation | Contributes description="Allow RGB, depth, and camera info timestamps to differ", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 143 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz', default_value='false', description='Start RViz2 with RTAB-Map configuration'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 146 | "rviz", | Statement / continuation | Contributes "rviz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 147 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 148 | description="Start RViz2 with RTAB-Map configuration", | Statement / continuation | Contributes description="Start RViz2 with RTAB-Map configuration", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 149 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz_cfg', default_value=os.path.join(os.path.dirname(official_launch), 'config', 'rgbd.rviz'), description='RViz display configuration'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 152 | "rviz_cfg", | Statement / continuation | Contributes "rviz_cfg", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 153 | default_value=os.path.join(os.path.dirname(official_launch), "config", "rgbd.rviz"), | Function or method call | Applies os.path.join to os.path.dirname(official_launch), 'config', 'rgbd.rviz'. | Runs when generate_launch_description reaches the expression. | os.path.join |
| 154 | description="RViz display configuration", | Statement / continuation | Contributes description="RViz display configuration", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 155 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rtabmap_viz', default_value='false', description='Start the RTAB-Map graphical interface'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 158 | "rtabmap_viz", | Statement / continuation | Contributes "rtabmap_viz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 159 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 160 | description="Start the RTAB-Map graphical interface", | Statement / continuation | Contributes description="Start the RTAB-Map graphical interface", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 161 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value=os.path.expanduser('~/.ros/booster_t2_rgbd_mapping.db'), description='SLAM database path'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 164 | "database_path", | Statement / continuation | Contributes "database_path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 165 | default_value=os.path.expanduser( | Function or method call | Applies os.path.expanduser to '~/.ros/booster_t2_rgbd_mapping.db'. | Runs when generate_launch_description reaches the expression. | os.path.expanduser |
| 166 | "~/.ros/booster_t2_rgbd_mapping.db" | Statement / continuation | Contributes "~/.ros/booster_t2_rgbd_mapping.db" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 167 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | description="SLAM database path", | Statement / continuation | Contributes description="SLAM database path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 169 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | rtabmap, | Statement / continuation | Contributes rtabmap, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 172 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7a98e7cead08cc"></a>

#### 10.180 Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_navigation.launch.py

- Package and format booster_t2_slam · python · mode depends on caller. 43 lines.
- Role ROS launch graph for rgbd navigation.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/config/rgbd_navigation.yaml](part_015.md#f-a16fb98559635a).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_corridor.launch.py](#f-7681604cc3607f), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/gazebo_rgbd_mapping.launch.py](#f-e98706b933c47e).
- Definitions generate_launch_description L13.

**Original source with line numbers**

```python
    1  """Plan paths on the occupancy grid provided by RGB-D SLAM."""
    2  
    3  from pathlib import Path
    4  
    5  from ament_index_python.packages import get_package_share_directory
    6  from launch import LaunchDescription
    7  from launch.actions import DeclareLaunchArgument
    8  from launch.substitutions import LaunchConfiguration
    9  from launch_ros.actions import Node
   10  from launch_ros.parameter_descriptions import ParameterValue
   11  
   12  
   13  def generate_launch_description():
   14      share = Path(get_package_share_directory("booster_t2_slam"))
   15      config = LaunchConfiguration("navigation_config")
   16      clock = {"use_sim_time": ParameterValue(LaunchConfiguration("use_sim_time"), value_type=bool)}
   17  
   18      return LaunchDescription([
   19          DeclareLaunchArgument("use_sim_time", default_value="true"),
   20          DeclareLaunchArgument(
   21              "navigation_config", default_value=str(share / "config" / "rgbd_navigation.yaml"),
   22          ),
   23          Node(
   24              package="nav2_planner",
   25              executable="planner_server",
   26              name="planner_server",
   27              parameters=[config, clock],
   28              output="screen",
   29          ),
   30          Node(
   31              package="nav2_lifecycle_manager",
   32              executable="lifecycle_manager",
   33              name="navigation_planner_lifecycle",
   34              parameters=[clock, {"autostart": True, "node_names": ["planner_server"]}],
   35              output="screen",
   36          ),
   37          Node(
   38              package="booster_t2_slam",
   39              executable="rgbd_navigation_goal",
   40              parameters=[clock],
   41              output="screen",
   42          ),
   43      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Plan paths on the occupancy grid provided by RGB-D SLAM.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 14 | share = Path(get_package_share_directory("booster_t2_slam")) | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 15 | config = LaunchConfiguration("navigation_config") | Assignment / annotation | Updates config from LaunchConfiguration('navigation_config'). | Evaluated in generate_launch_description; state changes may affect later calls. | config |
| 16 | clock = {"use_sim_time": ParameterValue(LaunchConfiguration("use_sim_time"), value_type=bool)} | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('use_sim_time'), value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('use_sim_time', default_value='true'), DeclareLaunchArgument('navigation_config', default_value=str(sha…. | Control and any result return to the caller. | Caller |
| 19 | DeclareLaunchArgument("use_sim_time", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_sim_time', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 20 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'navigation_config', default_value=str(share / 'config' / 'rgbd_navigation.yaml'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 21 | "navigation_config", default_value=str(share / "config" / "rgbd_navigation.yaml"), | Function or method call | Applies str to share / 'config' / 'rgbd_navigation.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 22 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='nav2_planner', executable='planner_server', name='planner_server', parameters=[config, clock], output='screen'. Runs in generate_launch_description. | Node |
| 24 | package="nav2_planner", | Statement / continuation | Contributes package="nav2_planner", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | executable="planner_server", | Statement / continuation | Contributes executable="planner_server", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 | name="planner_server", | Statement / continuation | Contributes name="planner_server", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 27 | parameters=[config, clock], | Statement / continuation | Contributes parameters=[config, clock], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 28 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 29 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='nav2_lifecycle_manager', executable='lifecycle_manager', name='navigation_planner_lifecycle', parameters=[clock, {'autostart': True, 'node_names': ['planner_server']…. Runs in generate_launch_description. | Node |
| 31 | package="nav2_lifecycle_manager", | Statement / continuation | Contributes package="nav2_lifecycle_manager", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 | executable="lifecycle_manager", | Statement / continuation | Contributes executable="lifecycle_manager", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 33 | name="navigation_planner_lifecycle", | Statement / continuation | Contributes name="navigation_planner_lifecycle", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 34 | parameters=[clock, {"autostart": True, "node_names": ["planner_server"]}], | Statement / continuation | Contributes parameters=[clock, {"autostart": True, "node_names": ["planner_server"]}], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 36 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='rgbd_navigation_goal', parameters=[clock], output='screen'. Runs in generate_launch_description. | Node |
| 38 | package="booster_t2_slam", | Statement / continuation | Contributes package="booster_t2_slam", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 39 | executable="rgbd_navigation_goal", | Statement / continuation | Contributes executable="rgbd_navigation_goal", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 40 | parameters=[clock], | Statement / continuation | Contributes parameters=[clock], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-97ac66d7bac17e"></a>

#### 10.181 Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_odometry.launch.py

- Package and format booster_t2_slam · python · mode depends on caller. 65 lines.
- Role ROS launch graph for rgbd odometry.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L8.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  from launch import LaunchDescription
    4  from launch.actions import DeclareLaunchArgument
    5  from launch.substitutions import LaunchConfiguration
    6  from launch_ros.actions import Node
    7  
    8  def generate_launch_description():
    9      use_sim_time = LaunchConfiguration("use_sim_time")
   10  
   11      return LaunchDescription([
   12          DeclareLaunchArgument(
   13              "use_sim_time",
   14              default_value="false",
   15              description="Use simulated ROS time",
   16          ),
   17  
   18          Node(
   19              package="rtabmap_odom",
   20              executable="rgbd_odometry",
   21              name="rgbd_odometry",
   22              output="screen",
   23  
   24              parameters=[{
   25                  "use_sim_time": use_sim_time,
   26  
   27                  # Robot pose frame.
   28                  "frame_id": "camera_link",
   29  
   30                  # Separate visual-odometry coordinate frame.
   31                  "odom_frame_id": "odom",
   32  
   33                  # Publish visual odometry TF.
   34                  "publish_tf": True,
   35  
   36                  # Dataset publisher must provide identical stamps.
   37                  "approx_sync": False,
   38                  "qos": 2,
   39                  "qos_camera_info": 2,
   40  
   41                  # Input subscriber queues.
   42                  "topic_queue_size": 10,
   43                  "sync_queue_size": 10,
   44              }],
   45  
   46              remappings=[
   47                  (
   48                      "rgb/image",
   49                      "/boostercamera/head/rgb",
   50                  ),
   51                  (
   52                      "depth/image",
   53                      "/boostercamera/head/depth",
   54                  ),
   55                  (
   56                      "rgb/camera_info",
   57                      "/boostercamera/head/rgb/camera_info",
   58                  ),
   59                  (
   60                      "odom",
   61                      "/odom",
   62                  ),
   63              ],
   64          ),
   65      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 9 | use_sim_time = LaunchConfiguration("use_sim_time") | Assignment / annotation | Updates use_sim_time from LaunchConfiguration('use_sim_time'). | Evaluated in generate_launch_description; state changes may affect later calls. | use_sim_time |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('use_sim_time', default_value='false', description='Use simulated ROS time'), Node(package='rtabmap_odo…. | Control and any result return to the caller. | Caller |
| 12 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_sim_time', default_value='false', description='Use simulated ROS time'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 13 | "use_sim_time", | Statement / continuation | Contributes "use_sim_time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | description="Use simulated ROS time", | Statement / continuation | Contributes description="Use simulated ROS time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 16 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_odom', executable='rgbd_odometry', name='rgbd_odometry', output='screen', parameters=[{'use_sim_time': use_sim_time, 'frame_id': 'camera_link', 'odom_frame_i…. Runs in generate_launch_description. | Node |
| 19 | package="rtabmap_odom", | Statement / continuation | Contributes package="rtabmap_odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | executable="rgbd_odometry", | Statement / continuation | Contributes executable="rgbd_odometry", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | name="rgbd_odometry", | Statement / continuation | Contributes name="rgbd_odometry", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | "use_sim_time": use_sim_time, | Statement / continuation | Contributes "use_sim_time": use_sim_time, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | # Robot pose frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | "frame_id": "camera_link", | Statement / continuation | Contributes "frame_id": "camera_link", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | # Separate visual-odometry coordinate frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | "odom_frame_id": "odom", | Statement / continuation | Contributes "odom_frame_id": "odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | # Publish visual odometry TF. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | "publish_tf": True, | Statement / continuation | Contributes "publish_tf": True, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | # Dataset publisher must provide identical stamps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | "approx_sync": False, | Statement / continuation | Contributes "approx_sync": False, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 | "qos": 2, | Statement / continuation | Contributes "qos": 2, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 39 | "qos_camera_info": 2, | Statement / continuation | Contributes "qos_camera_info": 2, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | # Input subscriber queues. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | "topic_queue_size": 10, | Statement / continuation | Contributes "topic_queue_size": 10, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 43 | "sync_queue_size": 10, | Statement / continuation | Contributes "sync_queue_size": 10, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 44 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 47 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "rgb/image", | Statement / continuation | Contributes "rgb/image", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 49 | "/boostercamera/head/rgb", | Statement / continuation | Contributes "/boostercamera/head/rgb", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 50 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | "depth/image", | Statement / continuation | Contributes "depth/image", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 53 | "/boostercamera/head/depth", | Statement / continuation | Contributes "/boostercamera/head/depth", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 54 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "rgb/camera_info", | Statement / continuation | Contributes "rgb/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 57 | "/boostercamera/head/rgb/camera_info", | Statement / continuation | Contributes "/boostercamera/head/rgb/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 58 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | "odom", | Statement / continuation | Contributes "odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 61 | "/odom", | Statement / continuation | Contributes "/odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 62 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5953dae5c4a8a2"></a>

#### 10.182 Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py

- Package and format booster_t2_slam · python · simulation. 203 lines.
- Role ROS launch graph for simulation.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/sim_sensor_rig.py](part_015.md#f-b0820324b33b17), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_corridor.config](part_015.md#f-506ad7939b0c27), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_head.urdf](part_015.md#f-c05d68718460f8), [Booster_T2/ros2_ws/src/booster_t2_slam/config/gazebo_rgbd_bridge.yaml](part_015.md#f-671a77059e065b), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py](#f-30a8576839ff4e).
- Referenced by No incoming static filename match.
- Definitions reserve_simulation L41, launch_simulation L92, simulation_actions L104, generate_launch_description L185.

**Original source with line numbers**

```python
    1  """Run the jointed native Gazebo sensor carrier and shared RTAB-Map."""
    2  
    3  from contextlib import ExitStack
    4  import fcntl
    5  import hashlib
    6  import os
    7  from pathlib import Path
    8  from shutil import which
    9  import subprocess
   10  from tempfile import TemporaryDirectory, gettempdir
   11  import time
   12  
   13  from ament_index_python.packages import get_package_share_directory
   14  from launch import LaunchDescription
   15  from launch.actions import (
   16      AppendEnvironmentVariable, DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription,
   17      OpaqueFunction, RegisterEventHandler, Shutdown,
   18  )
   19  from launch.conditions import IfCondition
   20  from launch.event_handlers import OnShutdown
   21  from launch.launch_description_sources import PythonLaunchDescriptionSource
   22  from launch.substitutions import LaunchConfiguration
   23  from launch_ros.actions import Node
   24  import rclpy
   25  from rclpy.context import Context
   26  import yaml
   27  
   28  from booster_t2_slam.sim_sensor_rig import create_world
   29  
   30  
   31  TOPICS = {
   32      "rgb_topic": "/boostercamera/head/rgb",
   33      "depth_topic": "/boostercamera/head/depth",
   34      "camera_info_topic": "/boostercamera/head/rgb/camera_info",
   35      "odom_topic": "/odom",
   36      "joint_states_topic": "/joint_states",
   37      "body_imu_topic": "/imu/data",
   38  }
   39  
   40  
   41  def reserve_simulation(context, resources, rgb_topic):
   42      domain = int(context.environment.get("ROS_DOMAIN_ID") or "0")
   43      partition = context.environment.get("GZ_PARTITION") or "<Gazebo default partition>"
   44      locks = Path(gettempdir()) / f"booster-t2-slam-{os.getuid()}"
   45      locks.mkdir(mode=0o700, exist_ok=True)
   46      for label, value in (("ROS domain", str(domain)), ("Gazebo partition", partition)):
   47          key = hashlib.sha256(f"{label}:{value}".encode()).hexdigest()
   48          lock = resources.enter_context((locks / key).open("a"))
   49          try:
   50              fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
   51          except BlockingIOError:
   52              raise RuntimeError(
   53                  f"The SLAM simulator already owns {label} {value!r}. Stop that launch "
   54                  "with Ctrl+C, or select a different ROS_DOMAIN_ID and GZ_PARTITION."
   55              ) from None
   56  
   57      # A Gazebo server can outlive its ROS launch and keep publishing on Gazebo Transport.
   58      gz = which("gz", path=context.environment.get("PATH"))
   59      if not gz:
   60          raise RuntimeError("Source your Gazebo Ionic and ROS-Gazebo runtime before launching.")
   61      listing = subprocess.run(
   62          [gz, "topic", "-l"], env=dict(context.environment),
   63          capture_output=True, text=True, check=True, timeout=8,
   64      )
   65      if any(topic.startswith("/world/") and topic.endswith("/clock")
   66             for topic in listing.stdout.splitlines()):
   67          raise RuntimeError(
   68              f"Gazebo partition {partition!r} already has a running world. "
   69              "Stop the previous Gazebo server or choose a fresh GZ_PARTITION."
   70          )
   71  
   72      # Also catch an older launch that predates the local session lock.
   73      ros_context = Context()
   74      with rclpy.init(args=[], context=ros_context, domain_id=domain):
   75          probe = rclpy.create_node(f"slam_session_check_{os.getpid()}", context=ros_context,
   76                                    enable_rosout=False, start_parameter_services=False)
   77          try:
   78              deadline = time.monotonic() + 1.5
   79              while time.monotonic() < deadline:
   80                  for topic in ("/clock", rgb_topic):
   81                      if probe.count_publishers(topic):
   82                          raise RuntimeError(
   83                              f"ROS domain {domain} already has a publisher on {topic}. "
   84                              "Stop the previous simulation with Ctrl+C or choose a free "
   85                              "ROS_DOMAIN_ID and a unique GZ_PARTITION."
   86                          )
   87                  time.sleep(0.15)
   88          finally:
   89              probe.destroy_node()
   90  
   91  
   92  def launch_simulation(context, share):
   93      topics = {name: LaunchConfiguration(name).perform(context) for name in TOPICS}
   94      with ExitStack() as resources:
   95          reserve_simulation(context, resources, topics["rgb_topic"])
   96          actions = simulation_actions(context, share, topics, resources)
   97          cleanup = resources.pop_all()
   98      return [
   99          RegisterEventHandler(OnShutdown(on_shutdown=[OpaqueFunction(function=lambda _: cleanup.close())])),
  100          *actions,
  101      ]
  102  
  103  
  104  def simulation_actions(context, share, topics, resources):
  105      get_package_share_directory("ros_gz_bridge")
  106      rate = float(LaunchConfiguration("camera_rate").perform(context))
  107      if not 0 < rate <= 30:
  108          raise RuntimeError("camera_rate must be greater than zero and at most 30 Hz.")
  109      work = Path(resources.enter_context(TemporaryDirectory(prefix="t2-slam-gazebo-")))
  110      world = work / "simulation.sdf"
  111      create_world(share, world, rate)
  112      bridges = yaml.safe_load((share / "config/gazebo_rgbd_bridge.yaml").read_text())
  113      clock_bridge = next(item for item in bridges if item["ros_topic_name"] == "/clock")
  114      bridges.remove(clock_bridge)
  115      clock_topic = clock_bridge["gz_topic_name"]
  116      for item in bridges:
  117          for key in ("rgb_topic", "depth_topic", "camera_info_topic"):
  118              if item["ros_topic_name"] == TOPICS[key]:
  119                  item["ros_topic_name"] = topics[key]
  120      odometry = LaunchConfiguration("odometry").perform(context)
  121      for ros, gz, ros_type, gz_type in [
  122          (topics["odom_topic"], "/booster_corridor/wheel_odom", "nav_msgs/msg/Odometry", "Odometry"),
  123          (topics["body_imu_topic"], "/booster_corridor/imu", "sensor_msgs/msg/Imu", "IMU"),
  124          (topics["joint_states_topic"], "/slam_validation/joints", "sensor_msgs/msg/JointState", "Model"),
  125          ("/tf", "/booster_corridor/wheel_tf", "tf2_msgs/msg/TFMessage", "Pose_V"),
  126      ]:
  127          if ros == "/tf" and odometry in ("gazebo", "rgbd"):
  128              continue  # A single source owns the base transform.
  129          bridges.append(dict(ros_topic_name=ros, gz_topic_name=gz, ros_type_name=ros_type,
  130                              gz_type_name=f"gz.msgs.{gz_type}", direction="GZ_TO_ROS"))
  131      bridge_path = work / "bridge.yaml"
  132      if LaunchConfiguration("keyboard").perform(context) == "true":
  133          bridges.append(dict(
  134              ros_topic_name="/slam_validation/cart/cmd_vel",
  135              gz_topic_name="/booster_corridor/cmd_vel",
  136              ros_type_name="geometry_msgs/msg/Twist",
  137              gz_type_name="gz.msgs.Twist",
  138              direction="ROS_TO_GZ",
  139          ))
  140      if LaunchConfiguration("head_scan").perform(context) == "true":
  141          for joint in ("aa_head_yaw_joint", "head_pitch_joint"):
  142              topic = f"/slam_validation/head/{joint}"
  143              bridges.append(dict(ros_topic_name=topic, gz_topic_name=topic,
  144                                  ros_type_name="std_msgs/msg/Float64", gz_type_name="gz.msgs.Double",
  145                                  direction="ROS_TO_GZ"))
  146      bridge_path.write_text(yaml.safe_dump(bridges))
  147      slam_args = {key: topics[key] for key in ("rgb_topic", "depth_topic", "camera_info_topic", "odom_topic")}
  148      slam_args.update(
  149          use_sim_time="true", frame_id="base_footprint", odom_frame_id="wheel_odom",
  150          planar_registration="true",
  151      )
  152      if odometry == "gazebo":
  153          slam_args.update(
  154              odometry="tf", odom_frame_id="gazebo_cart_odom", planar_registration="false",
  155              approx_sync="false", gazebo_pose_prior="true",
  156          )
  157      return [
  158          AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", str(share / "models"), prepend=True),
  159          AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", LaunchConfiguration("portrait_assets"), prepend=True),
  160          ExecuteProcess(cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)],
  161                         name="slam_gazebo", on_exit=[Shutdown(reason="Gazebo server stopped")], output="screen"),
  162          ExecuteProcess(cmd=["gz", "sim", "-g", "--gui-config", str(share / "config/gazebo_corridor.config")],
  163                         condition=IfCondition(LaunchConfiguration("gazebo_gui")), output="screen"),
  164          # Keep simulation time independent of image transport and the nodes that consume it.
  165          Node(package="ros_gz_bridge", executable="parameter_bridge", name="slam_clock_bridge",
  166               arguments=[f"{clock_topic}@rosgraph_msgs/msg/Clock[gz.msgs.Clock"],
  167               remappings=[(clock_topic, "/clock")], output="screen"),
  168          Node(package="ros_gz_bridge", executable="parameter_bridge", name="slam_sensor_bridge",
  169               parameters=[{"config_file": str(bridge_path), "use_sim_time": True}], output="screen"),
  170          Node(package="booster_t2_slam", executable="sim_cart_pose",
  171               condition=IfCondition(str(odometry == "gazebo").lower()), output="screen"),
  172          Node(package="booster_t2_slam", executable="cart_keyboard",
  173               condition=IfCondition(LaunchConfiguration("keyboard")), output="screen"),
  174          Node(package="robot_state_publisher", executable="robot_state_publisher",
  175               name="slam_head_state_publisher",
  176               parameters=[{"robot_description": (share / "config/gazebo_head.urdf").read_text(),
  177                            "use_sim_time": True, "publish_frequency": 40.0}],
  178               remappings=[("joint_states", topics["joint_states_topic"])]),
  179          IncludeLaunchDescription(PythonLaunchDescriptionSource(str(share / "launch/slam.launch.py")),
  180                                   launch_arguments=slam_args.items(),
  181                                   condition=IfCondition(LaunchConfiguration("enable_slam"))),
  182      ]
  183  
  184  
  185  def generate_launch_description():
  186      share = Path(get_package_share_directory("booster_t2_slam"))
  187      return LaunchDescription([
  188          *(DeclareLaunchArgument(name, default_value=topic) for name, topic in TOPICS.items()),
  189          DeclareLaunchArgument("gazebo_gui", default_value="false"),
  190          DeclareLaunchArgument("enable_slam", default_value="true"),
  191          DeclareLaunchArgument("head_scan", default_value="false", choices=["true", "false"]),
  192          DeclareLaunchArgument("keyboard", default_value="false", choices=["true", "false"],
  193                                description="Open hold-to-drive controls for the simulated cart"),
  194          DeclareLaunchArgument("odometry", default_value="gazebo", choices=["gazebo", "tf", "topic", "rgbd"]),
  195          DeclareLaunchArgument("camera_rate", default_value="12"),
  196          DeclareLaunchArgument(
  197              "compact_depth", default_value="true", choices=["true", "false"],
  198              description="Store depth in millimeters using RVL compression",
  199          ),
  200          DeclareLaunchArgument("portrait_assets", default_value=str(
  201              Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets")),
  202          OpaqueFunction(function=launch_simulation, args=[share]),
  203      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Run the jointed native Gazebo sensor carrier and shared RTAB-Map.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from contextlib import ExitStack | Python import | from contextlib import ExitStack | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import fcntl | Python import | import fcntl | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import hashlib | Python import | import hashlib | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from shutil import which | Python import | from shutil import which | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from tempfile import TemporaryDirectory, gettempdir | Python import | from tempfile import TemporaryDirectory, gettempdir | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from launch.actions import ( | Python import | from launch.actions import AppendEnvironmentVariable, DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription, OpaqueFunction, RegisterEventHandler, Shutdown | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | AppendEnvironmentVariable, DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription, | Statement / continuation | Contributes AppendEnvironmentVariable, DeclareLaunchArgument, ExecuteProcess, IncludeLaunchDescription, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | OpaqueFunction, RegisterEventHandler, Shutdown, | Statement / continuation | Contributes OpaqueFunction, RegisterEventHandler, Shutdown, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 | from launch.event_handlers import OnShutdown | Python import | from launch.event_handlers import OnShutdown | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 | from rclpy.context import Context | Python import | from rclpy.context import Context | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 | import yaml | Python import | import yaml | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | from booster_t2_slam.sim_sensor_rig import create_world | Python import | from booster_t2_slam.sim_sensor_rig import create_world | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | TOPICS = { | Assignment / annotation | Updates TOPICS from {'rgb_topic': '/boostercamera/head/rgb', 'depth_topic': '/boostercamera/head/depth', 'camera_info_topic': '/boostercamera/head/rgb/camera_info', 'odom_topic': …. | Evaluated in module / file scope; state changes may affect later calls. | TOPICS |
| 32 | "rgb_topic": "/boostercamera/head/rgb", | Statement / continuation | Contributes "rgb_topic": "/boostercamera/head/rgb", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | "depth_topic": "/boostercamera/head/depth", | Statement / continuation | Contributes "depth_topic": "/boostercamera/head/depth", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | "camera_info_topic": "/boostercamera/head/rgb/camera_info", | Statement / continuation | Contributes "camera_info_topic": "/boostercamera/head/rgb/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | "odom_topic": "/odom", | Statement / continuation | Contributes "odom_topic": "/odom", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | "joint_states_topic": "/joint_states", | Statement / continuation | Contributes "joint_states_topic": "/joint_states", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | "body_imu_topic": "/imu/data", | Statement / continuation | Contributes "body_imu_topic": "/imu/data", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def reserve_simulation(context, resources, rgb_topic): | Function definition | Binds reserve_simulation with arguments context, resources, rgb_topic . | Defines the callable during module or class initialization; body runs on invocation. | reserve_simulation |
| 42 | domain = int(context.environment.get("ROS_DOMAIN_ID") or "0") | Assignment / annotation | Updates domain from int(context.environment.get('ROS_DOMAIN_ID') or '0'). | Evaluated in reserve_simulation; state changes may affect later calls. | domain |
| 43 | partition = context.environment.get("GZ_PARTITION") or "&lt;Gazebo default partition&gt;" | Assignment / annotation | Updates partition from context.environment.get('GZ_PARTITION') or '&lt;Gazebo default partition&gt;'. | Evaluated in reserve_simulation; state changes may affect later calls. | partition |
| 44 | locks = Path(gettempdir()) / f"booster-t2-slam-{os.getuid()}" | Assignment / annotation | Updates locks from Path(gettempdir()) / f'booster-t2-slam-{os.getuid()}'. | Evaluated in reserve_simulation; state changes may affect later calls. | locks |
| 45 | locks.mkdir(mode=0o700, exist_ok=True) | Function or method call | Applies locks.mkdir to the configured arguments. | Runs when reserve_simulation reaches the expression. | locks.mkdir |
| 46 | for label, value in (("ROS domain", str(domain)), ("Gazebo partition", partition)): | Iteration | Binds (label, value) for members of (('ROS domain', str(domain)), ('Gazebo partition', partition)). | Repeats the enclosed operations in reserve_simulation. | Loop body |
| 47 | key = hashlib.sha256(f"{label}:{value}".encode()).hexdigest() | Assignment / annotation | Updates key from hashlib.sha256(f'{label}:{value}'.encode()).hexdigest(). | Evaluated in reserve_simulation; state changes may affect later calls. | key |
| 48 | lock = resources.enter_context((locks / key).open("a")) | Assignment / annotation | Updates lock from resources.enter_context((locks / key).open('a')). | Evaluated in reserve_simulation; state changes may affect later calls. | lock |
| 49 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 50 | fcntl.flock(lock, fcntl.LOCK_EX \| fcntl.LOCK_NB) | Function or method call | Applies fcntl.flock to lock, fcntl.LOCK_EX \| fcntl.LOCK_NB. | Runs when reserve_simulation reaches the expression. | fcntl.flock |
| 51 | except BlockingIOError: | Statement / continuation | Contributes except BlockingIOError: to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 52 | raise RuntimeError( | Exception | Raises RuntimeError(f'The SLAM simulator already owns {label} {value!r}. Stop that launch with Ctrl+C, or select a different ROS_DOMAIN_ID and GZ_PARTI…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 53 | f"The SLAM simulator already owns {label} {value!r}. Stop that launch " | Statement / continuation | Contributes f"The SLAM simulator already owns {label} {value!r}. Stop that launch " to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 54 | "with Ctrl+C, or select a different ROS_DOMAIN_ID and GZ_PARTITION." | Statement / continuation | Contributes "with Ctrl+C, or select a different ROS_DOMAIN_ID and GZ_PARTITION." to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 55 | ) from None | Statement / continuation | Contributes ) from None to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | # A Gazebo server can outlive its ROS launch and keep publishing on Gazebo Transport. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | gz = which("gz", path=context.environment.get("PATH")) | Assignment / annotation | Updates gz from which('gz', path=context.environment.get('PATH')). | Evaluated in reserve_simulation; state changes may affect later calls. | gz |
| 59 | if not gz: | Conditional | Checks not gz. | Only the matching branch executes in reserve_simulation. | Branch body |
| 60 | raise RuntimeError("Source your Gazebo Ionic and ROS-Gazebo runtime before launching.") | Exception | Raises RuntimeError('Source your Gazebo Ionic and ROS-Gazebo runtime before launching.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 61 | listing = subprocess.run( | API call | Invokes subprocess.run with the resolved arguments. | [gz, 'topic', '-l'], env=dict(context.environment), capture_output=True, text=True, check=True, timeout=8. Runs in reserve_simulation. | subprocess.run |
| 62 | [gz, "topic", "-l"], env=dict(context.environment), | Function or method call | Applies dict to context.environment. | Runs when reserve_simulation reaches the expression. | dict |
| 63 | capture_output=True, text=True, check=True, timeout=8, | Statement / continuation | Contributes capture_output=True, text=True, check=True, timeout=8, to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 64 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | if any(topic.startswith("/world/") and topic.endswith("/clock") | Conditional | Checks any((topic.startswith('/world/') and topic.endswith('/clock') for topic in listing.stdout.splitlines())). | Only the matching branch executes in reserve_simulation. | Branch body |
| 66 | for topic in listing.stdout.splitlines()): | Function or method call | Applies listing.stdout.splitlines to the configured arguments. | Runs when reserve_simulation reaches the expression. | listing.stdout.splitlines |
| 67 | raise RuntimeError( | Exception | Raises RuntimeError(f'Gazebo partition {partition!r} already has a running world. Stop the previous Gazebo server or choose a fresh GZ_PARTITION.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 68 | f"Gazebo partition {partition!r} already has a running world. " | Statement / continuation | Contributes f"Gazebo partition {partition!r} already has a running world. " to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 69 | "Stop the previous Gazebo server or choose a fresh GZ_PARTITION." | Statement / continuation | Contributes "Stop the previous Gazebo server or choose a fresh GZ_PARTITION." to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 70 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | # Also catch an older launch that predates the local session lock. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | ros_context = Context() | Assignment / annotation | Updates ros_context from Context(). | Evaluated in reserve_simulation; state changes may affect later calls. | ros_context |
| 74 | with rclpy.init(args=[], context=ros_context, domain_id=domain): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 75 | probe = rclpy.create_node(f"slam_session_check_{os.getpid()}", context=ros_context, | API call | Invokes rclpy.create_node with the resolved arguments. | f'slam_session_check_{os.getpid()}', context=ros_context, enable_rosout=False, start_parameter_services=False. Runs in reserve_simulation. | rclpy.create_node |
| 76 | enable_rosout=False, start_parameter_services=False) | Statement / continuation | Contributes enable_rosout=False, start_parameter_services=False) to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 77 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 78 | deadline = time.monotonic() + 1.5 | Assignment / annotation | Updates deadline from time.monotonic() + 1.5. | Evaluated in reserve_simulation; state changes may affect later calls. | deadline |
| 79 | while time.monotonic() &lt; deadline: | Conditional loop | Repeats while time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 80 | for topic in ("/clock", rgb_topic): | Iteration | Binds topic for members of ('/clock', rgb_topic). | Repeats the enclosed operations in reserve_simulation. | Loop body |
| 81 | if probe.count_publishers(topic): | Conditional | Checks probe.count_publishers(topic). | Only the matching branch executes in reserve_simulation. | Branch body |
| 82 | raise RuntimeError( | Exception | Raises RuntimeError(f'ROS domain {domain} already has a publisher on {topic}. Stop the previous simulation with Ctrl+C or choose a free ROS_DOMAIN_ID a…. | Unwinds until a compatible handler catches it. | Exception handlers |
| 83 | f"ROS domain {domain} already has a publisher on {topic}. " | Statement / continuation | Contributes f"ROS domain {domain} already has a publisher on {topic}. " to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 84 | "Stop the previous simulation with Ctrl+C or choose a free " | Statement / continuation | Contributes "Stop the previous simulation with Ctrl+C or choose a free " to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 85 | "ROS_DOMAIN_ID and a unique GZ_PARTITION." | Statement / continuation | Contributes "ROS_DOMAIN_ID and a unique GZ_PARTITION." to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 86 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | time.sleep(0.15) | Function or method call | Applies time.sleep to 0.15. | Runs when reserve_simulation reaches the expression. | time.sleep |
| 88 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in reserve_simulation; effects depend on adjacent lines. | Enclosing construct |
| 89 | probe.destroy_node() | Function or method call | Applies probe.destroy_node to the configured arguments. | Runs when reserve_simulation reaches the expression. | probe.destroy_node |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def launch_simulation(context, share): | Function definition | Binds launch_simulation with arguments context, share . | Defines the callable during module or class initialization; body runs on invocation. | launch_simulation |
| 93 | topics = {name: LaunchConfiguration(name).perform(context) for name in TOPICS} | Assignment / annotation | Updates topics from {name: LaunchConfiguration(name).perform(context) for name in TOPICS}. | Evaluated in launch_simulation; state changes may affect later calls. | topics |
| 94 | with ExitStack() as resources: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 95 | reserve_simulation(context, resources, topics["rgb_topic"]) | Function or method call | Applies reserve_simulation to context, resources, topics['rgb_topic']. | Runs when launch_simulation reaches the expression. | reserve_simulation |
| 96 | actions = simulation_actions(context, share, topics, resources) | Assignment / annotation | Updates actions from simulation_actions(context, share, topics, resources). | Evaluated in launch_simulation; state changes may affect later calls. | actions |
| 97 | cleanup = resources.pop_all() | Assignment / annotation | Updates cleanup from resources.pop_all(). | Evaluated in launch_simulation; state changes may affect later calls. | cleanup |
| 98 | return [ | Return | Exits with [RegisterEventHandler(OnShutdown(on_shutdown=[OpaqueFunction(function=lambda _: cleanup.close())])), *actions]. | Control and any result return to the caller. | Caller |
| 99 | RegisterEventHandler(OnShutdown(on_shutdown=[OpaqueFunction(function=lambda _: cleanup.close())])), | API call | Invokes RegisterEventHandler with the resolved arguments. | OnShutdown(on_shutdown=[OpaqueFunction(function=lambda _: cleanup.close())]). Runs in launch_simulation. | RegisterEventHandler |
| 100 | *actions, | Statement / continuation | Contributes *actions, to the surrounding expression, declaration or configuration. | Interpreted in launch_simulation; effects depend on adjacent lines. | Enclosing construct |
| 101 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def simulation_actions(context, share, topics, resources): | Function definition | Binds simulation_actions with arguments context, share, topics, resources . | Defines the callable during module or class initialization; body runs on invocation. | simulation_actions |
| 105 | get_package_share_directory("ros_gz_bridge") | Function or method call | Applies get_package_share_directory to 'ros_gz_bridge'. | Runs when simulation_actions reaches the expression. | get_package_share_directory |
| 106 | rate = float(LaunchConfiguration("camera_rate").perform(context)) | Assignment / annotation | Updates rate from float(LaunchConfiguration('camera_rate').perform(context)). | Evaluated in simulation_actions; state changes may affect later calls. | rate |
| 107 | if not 0 &lt; rate &lt;= 30: | Conditional | Checks not 0 &lt; rate &lt;= 30. | Only the matching branch executes in simulation_actions. | Branch body |
| 108 | raise RuntimeError("camera_rate must be greater than zero and at most 30 Hz.") | Exception | Raises RuntimeError('camera_rate must be greater than zero and at most 30 Hz.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 109 | work = Path(resources.enter_context(TemporaryDirectory(prefix="t2-slam-gazebo-"))) | Assignment / annotation | Updates work from Path(resources.enter_context(TemporaryDirectory(prefix='t2-slam-gazebo-'))). | Evaluated in simulation_actions; state changes may affect later calls. | work |
| 110 | world = work / "simulation.sdf" | Assignment / annotation | Updates world from work / 'simulation.sdf'. | Evaluated in simulation_actions; state changes may affect later calls. | world |
| 111 | create_world(share, world, rate) | Function or method call | Applies create_world to share, world, rate. | Runs when simulation_actions reaches the expression. | create_world |
| 112 | bridges = yaml.safe_load((share / "config/gazebo_rgbd_bridge.yaml").read_text()) | API call | Invokes yaml.safe_load with the resolved arguments. | (share / 'config/gazebo_rgbd_bridge.yaml').read_text(). Runs in simulation_actions. | yaml.safe_load |
| 113 | clock_bridge = next(item for item in bridges if item["ros_topic_name"] == "/clock") | Assignment / annotation | Updates clock_bridge from next((item for item in bridges if item['ros_topic_name'] == '/clock')). | Evaluated in simulation_actions; state changes may affect later calls. | clock_bridge |
| 114 | bridges.remove(clock_bridge) | Function or method call | Applies bridges.remove to clock_bridge. | Runs when simulation_actions reaches the expression. | bridges.remove |
| 115 | clock_topic = clock_bridge["gz_topic_name"] | Assignment / annotation | Updates clock_topic from clock_bridge['gz_topic_name']. | Evaluated in simulation_actions; state changes may affect later calls. | clock_topic |
| 116 | for item in bridges: | Iteration | Binds item for members of bridges. | Repeats the enclosed operations in simulation_actions. | Loop body |
| 117 | for key in ("rgb_topic", "depth_topic", "camera_info_topic"): | Iteration | Binds key for members of ('rgb_topic', 'depth_topic', 'camera_info_topic'). | Repeats the enclosed operations in simulation_actions. | Loop body |
| 118 | if item["ros_topic_name"] == TOPICS[key]: | Conditional | Checks item['ros_topic_name'] == TOPICS[key]. | Only the matching branch executes in simulation_actions. | Branch body |
| 119 | item["ros_topic_name"] = topics[key] | Assignment / annotation | Updates item['ros_topic_name'] from topics[key]. | Evaluated in simulation_actions; state changes may affect later calls. | item['ros_topic_name'] |
| 120 | odometry = LaunchConfiguration("odometry").perform(context) | Assignment / annotation | Updates odometry from LaunchConfiguration('odometry').perform(context). | Evaluated in simulation_actions; state changes may affect later calls. | odometry |
| 121 | for ros, gz, ros_type, gz_type in [ | Iteration | Binds (ros, gz, ros_type, gz_type) for members of [(topics['odom_topic'], '/booster_corridor/wheel_odom', 'nav_msgs/msg/Odometry', 'Odometry'), (topics['body_imu_topic'], '/booster_corridor…. | Repeats the enclosed operations in simulation_actions. | Loop body |
| 122 | (topics["odom_topic"], "/booster_corridor/wheel_odom", "nav_msgs/msg/Odometry", "Odometry"), | Statement / continuation | Contributes (topics["odom_topic"], "/booster_corridor/wheel_odom", "nav_msgs/msg/Odometry", "Odometry"), to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 123 | (topics["body_imu_topic"], "/booster_corridor/imu", "sensor_msgs/msg/Imu", "IMU"), | Statement / continuation | Contributes (topics["body_imu_topic"], "/booster_corridor/imu", "sensor_msgs/msg/Imu", "IMU"), to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 124 | (topics["joint_states_topic"], "/slam_validation/joints", "sensor_msgs/msg/JointState", "Model"), | Statement / continuation | Contributes (topics["joint_states_topic"], "/slam_validation/joints", "sensor_msgs/msg/JointState", "Model"), to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 125 | ("/tf", "/booster_corridor/wheel_tf", "tf2_msgs/msg/TFMessage", "Pose_V"), | Statement / continuation | Contributes ("/tf", "/booster_corridor/wheel_tf", "tf2_msgs/msg/TFMessage", "Pose_V"), to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 126 | ]: | Statement / continuation | Contributes ]: to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 127 | if ros == "/tf" and odometry in ("gazebo", "rgbd"): | Conditional | Checks ros == '/tf' and odometry in ('gazebo', 'rgbd'). | Only the matching branch executes in simulation_actions. | Branch body |
| 128 | continue  # A single source owns the base transform. | Statement / continuation | Contributes continue # A single source owns the base transform. to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 129 | bridges.append(dict(ros_topic_name=ros, gz_topic_name=gz, ros_type_name=ros_type, | Function or method call | Applies bridges.append to dict(ros_topic_name=ros, gz_topic_name=gz, ros_type_name=ros_type, gz_type_name=f'gz.msgs.{gz_type}', direction='GZ_TO_ROS'). | Runs when simulation_actions reaches the expression. | bridges.append |
| 130 | gz_type_name=f"gz.msgs.{gz_type}", direction="GZ_TO_ROS")) | Statement / continuation | Contributes gz_type_name=f"gz.msgs.{gz_type}", direction="GZ_TO_ROS")) to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 131 | bridge_path = work / "bridge.yaml" | Assignment / annotation | Updates bridge_path from work / 'bridge.yaml'. | Evaluated in simulation_actions; state changes may affect later calls. | bridge_path |
| 132 | if LaunchConfiguration("keyboard").perform(context) == "true": | Conditional | Checks LaunchConfiguration('keyboard').perform(context) == 'true'. | Only the matching branch executes in simulation_actions. | Branch body |
| 133 | bridges.append(dict( | Function or method call | Applies bridges.append to dict(ros_topic_name='/slam_validation/cart/cmd_vel', gz_topic_name='/booster_corridor/cmd_vel', ros_type_name='geometry_msgs/msg/Twist', gz_type…. | Runs when simulation_actions reaches the expression. | bridges.append |
| 134 | ros_topic_name="/slam_validation/cart/cmd_vel", | Statement / continuation | Contributes ros_topic_name="/slam_validation/cart/cmd_vel", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 135 | gz_topic_name="/booster_corridor/cmd_vel", | Statement / continuation | Contributes gz_topic_name="/booster_corridor/cmd_vel", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 136 | ros_type_name="geometry_msgs/msg/Twist", | Statement / continuation | Contributes ros_type_name="geometry_msgs/msg/Twist", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 137 | gz_type_name="gz.msgs.Twist", | Statement / continuation | Contributes gz_type_name="gz.msgs.Twist", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 138 | direction="ROS_TO_GZ", | Statement / continuation | Contributes direction="ROS_TO_GZ", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 139 | )) | Statement / continuation | Contributes )) to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 140 | if LaunchConfiguration("head_scan").perform(context) == "true": | Conditional | Checks LaunchConfiguration('head_scan').perform(context) == 'true'. | Only the matching branch executes in simulation_actions. | Branch body |
| 141 | for joint in ("aa_head_yaw_joint", "head_pitch_joint"): | Iteration | Binds joint for members of ('aa_head_yaw_joint', 'head_pitch_joint'). | Repeats the enclosed operations in simulation_actions. | Loop body |
| 142 | topic = f"/slam_validation/head/{joint}" | Assignment / annotation | Updates topic from f'/slam_validation/head/{joint}'. | Evaluated in simulation_actions; state changes may affect later calls. | topic |
| 143 | bridges.append(dict(ros_topic_name=topic, gz_topic_name=topic, | Function or method call | Applies bridges.append to dict(ros_topic_name=topic, gz_topic_name=topic, ros_type_name='std_msgs/msg/Float64', gz_type_name='gz.msgs.Double', direction='ROS_TO_GZ'). | Runs when simulation_actions reaches the expression. | bridges.append |
| 144 | ros_type_name="std_msgs/msg/Float64", gz_type_name="gz.msgs.Double", | Statement / continuation | Contributes ros_type_name="std_msgs/msg/Float64", gz_type_name="gz.msgs.Double", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 145 | direction="ROS_TO_GZ")) | Statement / continuation | Contributes direction="ROS_TO_GZ")) to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 146 | bridge_path.write_text(yaml.safe_dump(bridges)) | Function or method call | Applies bridge_path.write_text to yaml.safe_dump(bridges). | Runs when simulation_actions reaches the expression. | bridge_path.write_text |
| 147 | slam_args = {key: topics[key] for key in ("rgb_topic", "depth_topic", "camera_info_topic", "odom_topic")} | Assignment / annotation | Updates slam_args from {key: topics[key] for key in ('rgb_topic', 'depth_topic', 'camera_info_topic', 'odom_topic')}. | Evaluated in simulation_actions; state changes may affect later calls. | slam_args |
| 148 | slam_args.update( | Function or method call | Applies slam_args.update to the configured arguments. | Runs when simulation_actions reaches the expression. | slam_args.update |
| 149 | use_sim_time="true", frame_id="base_footprint", odom_frame_id="wheel_odom", | Statement / continuation | Contributes use_sim_time="true", frame_id="base_footprint", odom_frame_id="wheel_odom", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 150 | planar_registration="true", | Statement / continuation | Contributes planar_registration="true", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 151 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | if odometry == "gazebo": | Conditional | Checks odometry == 'gazebo'. | Only the matching branch executes in simulation_actions. | Branch body |
| 153 | slam_args.update( | Function or method call | Applies slam_args.update to the configured arguments. | Runs when simulation_actions reaches the expression. | slam_args.update |
| 154 | odometry="tf", odom_frame_id="gazebo_cart_odom", planar_registration="false", | Statement / continuation | Contributes odometry="tf", odom_frame_id="gazebo_cart_odom", planar_registration="false", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 155 | approx_sync="false", gazebo_pose_prior="true", | Statement / continuation | Contributes approx_sync="false", gazebo_pose_prior="true", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 156 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | return [ | Return | Exits with [AppendEnvironmentVariable('GZ_SIM_RESOURCE_PATH', str(share / 'models'), prepend=True), AppendEnvironmentVariable('GZ_SIM_RESOURCE_PATH', Launc…. | Control and any result return to the caller. | Caller |
| 158 | AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", str(share / "models"), prepend=True), | Function or method call | Applies AppendEnvironmentVariable to 'GZ_SIM_RESOURCE_PATH', str(share / 'models'). | Runs when simulation_actions reaches the expression. | AppendEnvironmentVariable |
| 159 | AppendEnvironmentVariable("GZ_SIM_RESOURCE_PATH", LaunchConfiguration("portrait_assets"), prepend=True), | Function or method call | Applies AppendEnvironmentVariable to 'GZ_SIM_RESOURCE_PATH', LaunchConfiguration('portrait_assets'). | Runs when simulation_actions reaches the expression. | AppendEnvironmentVariable |
| 160 | ExecuteProcess(cmd=["gz", "sim", "-s", "-r", "--headless-rendering", str(world)], | API call | Invokes ExecuteProcess with the resolved arguments. | cmd=['gz', 'sim', '-s', '-r', '--headless-rendering', str(world)], name='slam_gazebo', on_exit=[Shutdown(reason='Gazebo server stopped')], output='screen'. Runs in simulation_actions. | ExecuteProcess |
| 161 | name="slam_gazebo", on_exit=[Shutdown(reason="Gazebo server stopped")], output="screen"), | Function or method call | Applies Shutdown to the configured arguments. | Runs when simulation_actions reaches the expression. | Shutdown |
| 162 | ExecuteProcess(cmd=["gz", "sim", "-g", "--gui-config", str(share / "config/gazebo_corridor.config")], | API call | Invokes ExecuteProcess with the resolved arguments. | cmd=['gz', 'sim', '-g', '--gui-config', str(share / 'config/gazebo_corridor.config')], condition=IfCondition(LaunchConfiguration('gazebo_gui')), output='screen'. Runs in simulation_actions. | ExecuteProcess |
| 163 | condition=IfCondition(LaunchConfiguration("gazebo_gui")), output="screen"), | Function or method call | Applies IfCondition to LaunchConfiguration('gazebo_gui'). | Runs when simulation_actions reaches the expression. | IfCondition |
| 164 | # Keep simulation time independent of image transport and the nodes that consume it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 | Node(package="ros_gz_bridge", executable="parameter_bridge", name="slam_clock_bridge", | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='ros_gz_bridge', executable='parameter_bridge', name='slam_clock_bridge', arguments=[f'{clock_topic}@rosgraph_msgs/msg/Clock[gz.msgs.Clock'], remappings=[(clock_topic…. Runs in simulation_actions. | Node |
| 166 | arguments=[f"{clock_topic}@rosgraph_msgs/msg/Clock[gz.msgs.Clock"], | Statement / continuation | Contributes arguments=[f"{clock_topic}@rosgraph_msgs/msg/Clock[gz.msgs.Clock"], to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 167 | remappings=[(clock_topic, "/clock")], output="screen"), | Statement / continuation | Contributes remappings=[(clock_topic, "/clock")], output="screen"), to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 168 | Node(package="ros_gz_bridge", executable="parameter_bridge", name="slam_sensor_bridge", | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='ros_gz_bridge', executable='parameter_bridge', name='slam_sensor_bridge', parameters=[{'config_file': str(bridge_path), 'use_sim_time': True}], output='screen'. Runs in simulation_actions. | Node |
| 169 | parameters=[{"config_file": str(bridge_path), "use_sim_time": True}], output="screen"), | Function or method call | Applies str to bridge_path. | Runs when simulation_actions reaches the expression. | str |
| 170 | Node(package="booster_t2_slam", executable="sim_cart_pose", | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='sim_cart_pose', condition=IfCondition(str(odometry == 'gazebo').lower()), output='screen'. Runs in simulation_actions. | Node |
| 171 | condition=IfCondition(str(odometry == "gazebo").lower()), output="screen"), | Function or method call | Applies IfCondition to str(odometry == 'gazebo').lower(). | Runs when simulation_actions reaches the expression. | IfCondition |
| 172 | Node(package="booster_t2_slam", executable="cart_keyboard", | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='cart_keyboard', condition=IfCondition(LaunchConfiguration('keyboard')), output='screen'. Runs in simulation_actions. | Node |
| 173 | condition=IfCondition(LaunchConfiguration("keyboard")), output="screen"), | Function or method call | Applies IfCondition to LaunchConfiguration('keyboard'). | Runs when simulation_actions reaches the expression. | IfCondition |
| 174 | Node(package="robot_state_publisher", executable="robot_state_publisher", | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='robot_state_publisher', executable='robot_state_publisher', name='slam_head_state_publisher', parameters=[{'robot_description': (share / 'config/gazebo_head.urdf').r…. Runs in simulation_actions. | Node |
| 175 | name="slam_head_state_publisher", | Statement / continuation | Contributes name="slam_head_state_publisher", to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 176 | parameters=[{"robot_description": (share / "config/gazebo_head.urdf").read_text(), | API call | Invokes (share / 'config/gazebo_head.urdf').read_text with the resolved arguments. | (share / 'config/gazebo_head.urdf').read_text. Runs in simulation_actions. | (share / 'config/gazebo_head.urdf').read_text |
| 177 | "use_sim_time": True, "publish_frequency": 40.0}], | Statement / continuation | Contributes "use_sim_time": True, "publish_frequency": 40.0}], to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 178 | remappings=[("joint_states", topics["joint_states_topic"])]), | Statement / continuation | Contributes remappings=[("joint_states", topics["joint_states_topic"])]), to the surrounding expression, declaration or configuration. | Interpreted in simulation_actions; effects depend on adjacent lines. | Enclosing construct |
| 179 | IncludeLaunchDescription(PythonLaunchDescriptionSource(str(share / "launch/slam.launch.py")), | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch/slam.launch.py')), launch_arguments=slam_args.items(), condition=IfCondition(LaunchConfiguration('enable_slam')). Runs in simulation_actions. | IncludeLaunchDescription |
| 180 | launch_arguments=slam_args.items(), | Function or method call | Applies slam_args.items to the configured arguments. | Runs when simulation_actions reaches the expression. | slam_args.items |
| 181 | condition=IfCondition(LaunchConfiguration("enable_slam"))), | Function or method call | Applies IfCondition to LaunchConfiguration('enable_slam'). | Runs when simulation_actions reaches the expression. | IfCondition |
| 182 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 186 | share = Path(get_package_share_directory("booster_t2_slam")) | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 187 | return LaunchDescription([ | Return | Exits with LaunchDescription([*(DeclareLaunchArgument(name, default_value=topic) for name, topic in TOPICS.items()), DeclareLaunchArgument('gazebo_gui', de…. | Control and any result return to the caller. | Caller |
| 188 | *(DeclareLaunchArgument(name, default_value=topic) for name, topic in TOPICS.items()), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | name, default_value=topic. Runs in generate_launch_description. | DeclareLaunchArgument |
| 189 | DeclareLaunchArgument("gazebo_gui", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gazebo_gui', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 190 | DeclareLaunchArgument("enable_slam", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_slam', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 191 | DeclareLaunchArgument("head_scan", default_value="false", choices=["true", "false"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'head_scan', default_value='false', choices=['true', 'false']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 192 | DeclareLaunchArgument("keyboard", default_value="false", choices=["true", "false"], | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'keyboard', default_value='false', choices=['true', 'false'], description='Open hold-to-drive controls for the simulated cart'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 193 | description="Open hold-to-drive controls for the simulated cart"), | Statement / continuation | Contributes description="Open hold-to-drive controls for the simulated cart"), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 194 | DeclareLaunchArgument("odometry", default_value="gazebo", choices=["gazebo", "tf", "topic", "rgbd"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odometry', default_value='gazebo', choices=['gazebo', 'tf', 'topic', 'rgbd']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 195 | DeclareLaunchArgument("camera_rate", default_value="12"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_rate', default_value='12'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 196 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'compact_depth', default_value='true', choices=['true', 'false'], description='Store depth in millimeters using RVL compression'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 197 | "compact_depth", default_value="true", choices=["true", "false"], | Statement / continuation | Contributes "compact_depth", default_value="true", choices=["true", "false"], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 198 | description="Store depth in millimeters using RVL compression", | Statement / continuation | Contributes description="Store depth in millimeters using RVL compression", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 199 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | DeclareLaunchArgument("portrait_assets", default_value=str( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'portrait_assets', default_value=str(Path.home() / '.local/share/booster_t2/face_video_demo/corridor_assets'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 201 | Path.home() / ".local/share/booster_t2/face_video_demo/corridor_assets")), | Function or method call | Applies Path.home to the configured arguments. | Runs when generate_launch_description reaches the expression. | Path.home |
| 202 | OpaqueFunction(function=launch_simulation, args=[share]), | Function or method call | Applies OpaqueFunction to the configured arguments. | Runs when generate_launch_description reaches the expression. | OpaqueFunction |
| 203 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-30a8576839ff4e"></a>

#### 10.183 Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam.launch.py

- Package and format booster_t2_slam · python · mode depends on caller. 95 lines.
- Role ROS launch graph for slam.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/config/slam.rviz](part_015.md#f-76e33b594f00ce), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](#f-8942c0cf4469fc).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_slam/launch/physical_robot.launch.py](#f-10e859555ab1c9), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/simulation.launch.py](#f-5953dae5c4a8a2).
- Definitions default_database_path L16, include_mapping L21, generate_launch_description L64.

**Original source with line numbers**

```python
    1  """Shared passive RTAB-Map entry point for Gazebo and the Booster T2."""
    2  
    3  from pathlib import Path
    4  from datetime import datetime
    5  import os
    6  
    7  from ament_index_python.packages import get_package_share_directory
    8  from launch import LaunchDescription
    9  from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
   10  from launch.conditions import IfCondition
   11  from launch.launch_description_sources import PythonLaunchDescriptionSource
   12  from launch.substitutions import LaunchConfiguration
   13  from launch_ros.actions import Node
   14  
   15  
   16  def default_database_path():
   17      directory = Path(os.environ.get("ROS_HOME") or (Path.home() / ".ros")).expanduser()
   18      return directory / f"booster_t2_slam_{datetime.now():%Y%m%d_%H%M%S_%f}.db"
   19  
   20  
   21  def include_mapping(context, share):
   22      values = {name: LaunchConfiguration(name).perform(context) for name in (
   23          "rgb_topic", "depth_topic", "camera_info_topic", "odom_topic", "imu_topic",
   24          "frame_id", "odom_frame_id", "vo_frame_id", "odometry", "localization", "database_path",
   25          "use_sim_time", "approx_sync", "qos", "rviz", "initial_pose", "compact_depth",
   26          "planar_registration",
   27      )}
   28      mode = values.pop("odometry")
   29      values["visual_odometry"] = "true" if mode == "rgbd" else "false"
   30      if mode != "tf":
   31          values["odom_frame_id"] = ""
   32      if mode == "rgbd":
   33          # Never use the external /odom name as the internal VO output.
   34          values["odom_topic"] = "/rtabmap/visual_odom"
   35      configured_path = values["database_path"].strip()
   36      database = Path(configured_path).expanduser() if configured_path else default_database_path()
   37      if database.is_dir():
   38          raise RuntimeError(f"database_path must point to a database file, not a directory: {database}")
   39      if values["localization"] == "true":
   40          if not database.is_file() or database.stat().st_size == 0:
   41              raise RuntimeError(f"Localization requires an existing RTAB-Map database: {database}")
   42      else:
   43          database.parent.mkdir(parents=True, exist_ok=True)
   44      values["database_path"] = str(database)
   45      if LaunchConfiguration("gazebo_pose_prior").perform(context) == "true":
   46          values["slam_args"] = (
   47              "--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 "
   48              "--Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false --RGBD/NeighborLinkRefining false"
   49          )
   50      show_rviz = values.pop("rviz")
   51      return [IncludeLaunchDescription(
   52          PythonLaunchDescriptionSource(str(share / "launch/rgbd_mapping.launch.py")),
   53          launch_arguments={
   54              **values, "rgbd_sync": "false", "rviz": "false",
   55          }.items(),
   56      ), Node(
   57          package="rviz2", executable="rviz2", name="slam_rviz",
   58          condition=IfCondition(show_rviz),
   59          arguments=["-d", str(share / "config/slam.rviz")],
   60          parameters=[{"use_sim_time": values["use_sim_time"].lower() == "true"}],
   61      )]
   62  
   63  
   64  def generate_launch_description():
   65      share = Path(get_package_share_directory("booster_t2_slam"))
   66      default_db = default_database_path()
   67      return LaunchDescription([
   68          DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"),
   69          DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"),
   70          DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"),
   71          DeclareLaunchArgument("odom_topic", default_value="/odom"),
   72          DeclareLaunchArgument("imu_topic", default_value="/rtabmap/unused_imu"),
   73          DeclareLaunchArgument("frame_id", default_value="base_footprint"),
   74          DeclareLaunchArgument("odom_frame_id", default_value="odom"),
   75          DeclareLaunchArgument("vo_frame_id", default_value="rgbd_odom"),
   76          DeclareLaunchArgument("odometry", default_value="tf", choices=["tf", "topic", "rgbd"],
   77                                description="External TF, external Odometry topic, or official RGB-D fallback"),
   78          DeclareLaunchArgument("localization", default_value="false", choices=["true", "false"]),
   79          DeclareLaunchArgument("initial_pose", default_value="", description="Optional RTAB-Map localization seed"),
   80          DeclareLaunchArgument("database_path", default_value=str(default_db)),
   81          DeclareLaunchArgument(
   82              "compact_depth", default_value="true", choices=["true", "false"],
   83              description="Store depth in millimeters using RVL compression",
   84          ),
   85          DeclareLaunchArgument("use_sim_time", default_value="false"),
   86          DeclareLaunchArgument("gazebo_pose_prior", default_value="false", choices=["true", "false"]),
   87          DeclareLaunchArgument(
   88              "planar_registration", default_value="false", choices=["true", "false"],
   89              description="Constrain registration to x, y and yaw for a flat-floor base",
   90          ),
   91          DeclareLaunchArgument("approx_sync", default_value="true"),
   92          DeclareLaunchArgument("qos", default_value="2", choices=["0", "1", "2"]),
   93          DeclareLaunchArgument("rviz", default_value="false"),
   94          OpaqueFunction(function=include_mapping, args=[share]),
   95      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Shared passive RTAB-Map entry point for Gazebo and the Booster T2.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from datetime import datetime | Python import | from datetime import datetime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction | Python import | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | def default_database_path(): | Function definition | Binds default_database_path with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | default_database_path |
| 17 | directory = Path(os.environ.get("ROS_HOME") or (Path.home() / ".ros")).expanduser() | Assignment / annotation | Updates directory from Path(os.environ.get('ROS_HOME') or Path.home() / '.ros').expanduser(). | Evaluated in default_database_path; state changes may affect later calls. | directory |
| 18 | return directory / f"booster_t2_slam_{datetime.now():%Y%m%d_%H%M%S_%f}.db" | Return | Exits with directory / f'booster_t2_slam_{datetime.now():%Y%m%d_%H%M%S_%f}.db'. | Control and any result return to the caller. | Caller |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def include_mapping(context, share): | Function definition | Binds include_mapping with arguments context, share . | Defines the callable during module or class initialization; body runs on invocation. | include_mapping |
| 22 | values = {name: LaunchConfiguration(name).perform(context) for name in ( | Assignment / annotation | Updates values from {name: LaunchConfiguration(name).perform(context) for name in ('rgb_topic', 'depth_topic', 'camera_info_topic', 'odom_topic', 'imu_topic', 'frame_id', 'odom_fr…. | Evaluated in include_mapping; state changes may affect later calls. | values |
| 23 | "rgb_topic", "depth_topic", "camera_info_topic", "odom_topic", "imu_topic", | Statement / continuation | Contributes "rgb_topic", "depth_topic", "camera_info_topic", "odom_topic", "imu_topic", to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 24 | "frame_id", "odom_frame_id", "vo_frame_id", "odometry", "localization", "database_path", | Statement / continuation | Contributes "frame_id", "odom_frame_id", "vo_frame_id", "odometry", "localization", "database_path", to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 25 | "use_sim_time", "approx_sync", "qos", "rviz", "initial_pose", "compact_depth", | Statement / continuation | Contributes "use_sim_time", "approx_sync", "qos", "rviz", "initial_pose", "compact_depth", to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 26 | "planar_registration", | Statement / continuation | Contributes "planar_registration", to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 27 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 28 | mode = values.pop("odometry") | Assignment / annotation | Updates mode from values.pop('odometry'). | Evaluated in include_mapping; state changes may affect later calls. | mode |
| 29 | values["visual_odometry"] = "true" if mode == "rgbd" else "false" | Assignment / annotation | Updates values['visual_odometry'] from 'true' if mode == 'rgbd' else 'false'. | Evaluated in include_mapping; state changes may affect later calls. | values['visual_odometry'] |
| 30 | if mode != "tf": | Conditional | Checks mode != 'tf'. | Only the matching branch executes in include_mapping. | Branch body |
| 31 | values["odom_frame_id"] = "" | Assignment / annotation | Updates values['odom_frame_id'] from ''. | Evaluated in include_mapping; state changes may affect later calls. | values['odom_frame_id'] |
| 32 | if mode == "rgbd": | Conditional | Checks mode == 'rgbd'. | Only the matching branch executes in include_mapping. | Branch body |
| 33 | # Never use the external /odom name as the internal VO output. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | values["odom_topic"] = "/rtabmap/visual_odom" | Assignment / annotation | Updates values['odom_topic'] from '/rtabmap/visual_odom'. | Evaluated in include_mapping; state changes may affect later calls. | values['odom_topic'] |
| 35 | configured_path = values["database_path"].strip() | Assignment / annotation | Updates configured_path from values['database_path'].strip(). | Evaluated in include_mapping; state changes may affect later calls. | configured_path |
| 36 | database = Path(configured_path).expanduser() if configured_path else default_database_path() | Assignment / annotation | Updates database from Path(configured_path).expanduser() if configured_path else default_database_path(). | Evaluated in include_mapping; state changes may affect later calls. | database |
| 37 | if database.is_dir(): | Conditional | Checks database.is_dir(). | Only the matching branch executes in include_mapping. | Branch body |
| 38 | raise RuntimeError(f"database_path must point to a database file, not a directory: {database}") | Exception | Raises RuntimeError(f'database_path must point to a database file, not a directory: {database}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 39 | if values["localization"] == "true": | Conditional | Checks values['localization'] == 'true'. | Only the matching branch executes in include_mapping. | Branch body |
| 40 | if not database.is_file() or database.stat().st_size == 0: | Conditional | Checks not database.is_file() or database.stat().st_size == 0. | Only the matching branch executes in include_mapping. | Branch body |
| 41 | raise RuntimeError(f"Localization requires an existing RTAB-Map database: {database}") | Exception | Raises RuntimeError(f'Localization requires an existing RTAB-Map database: {database}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 42 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 43 | database.parent.mkdir(parents=True, exist_ok=True) | Function or method call | Applies database.parent.mkdir to the configured arguments. | Runs when include_mapping reaches the expression. | database.parent.mkdir |
| 44 | values["database_path"] = str(database) | Assignment / annotation | Updates values['database_path'] from str(database). | Evaluated in include_mapping; state changes may affect later calls. | values['database_path'] |
| 45 | if LaunchConfiguration("gazebo_pose_prior").perform(context) == "true": | Conditional | Checks LaunchConfiguration('gazebo_pose_prior').perform(context) == 'true'. | Only the matching branch executes in include_mapping. | Branch body |
| 46 | values["slam_args"] = ( | Assignment / annotation | Updates values['slam_args'] from '--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 --Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false --RGBD/NeighborLinkRefining false'. | Evaluated in include_mapping; state changes may affect later calls. | values['slam_args'] |
| 47 | "--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 " | Statement / continuation | Contributes "--Grid/Sensor 1 --Grid/3D true --Grid/CellSize 0.05 --Grid/RangeMax 6.0 " to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 48 | "--Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false --RGBD/NeighborLinkRefining false" | Statement / continuation | Contributes "--Rtabmap/LoopThr 1.0 --RGBD/ProximityBySpace false --RGBD/NeighborLinkRefining false" to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 49 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | show_rviz = values.pop("rviz") | Assignment / annotation | Updates show_rviz from values.pop('rviz'). | Evaluated in include_mapping; state changes may affect later calls. | show_rviz |
| 51 | return [IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(share / 'launch/rgbd_mapping.launch.py')), launch_arguments={**values, 'rgbd_sync': 'false', 'rviz': 'false'}.items(). Runs in include_mapping. | IncludeLaunchDescription |
| 52 | PythonLaunchDescriptionSource(str(share / "launch/rgbd_mapping.launch.py")), | Function or method call | Applies PythonLaunchDescriptionSource to str(share / 'launch/rgbd_mapping.launch.py'). | Runs when include_mapping reaches the expression. | PythonLaunchDescriptionSource |
| 53 | launch_arguments={ | Function or method call | Applies {**values, 'rgbd_sync': 'false', 'rviz': 'false'}.items to the configured arguments. | Runs when include_mapping reaches the expression. | {**values, 'rgbd_sync': 'false', 'rviz': 'false'}.items |
| 54 | **values, "rgbd_sync": "false", "rviz": "false", | Statement / continuation | Contributes **values, "rgbd_sync": "false", "rviz": "false", to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 55 | }.items(), | Statement / continuation | Contributes }.items(), to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 56 | ), Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rviz2', executable='rviz2', name='slam_rviz', condition=IfCondition(show_rviz), arguments=['-d', str(share / 'config/slam.rviz')], parameters=[{'use_sim_time': value…. Runs in include_mapping. | Node |
| 57 | package="rviz2", executable="rviz2", name="slam_rviz", | Statement / continuation | Contributes package="rviz2", executable="rviz2", name="slam_rviz", to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 58 | condition=IfCondition(show_rviz), | Function or method call | Applies IfCondition to show_rviz. | Runs when include_mapping reaches the expression. | IfCondition |
| 59 | arguments=["-d", str(share / "config/slam.rviz")], | Function or method call | Applies str to share / 'config/slam.rviz'. | Runs when include_mapping reaches the expression. | str |
| 60 | parameters=[{"use_sim_time": values["use_sim_time"].lower() == "true"}], | Function or method call | Applies values['use_sim_time'].lower to the configured arguments. | Runs when include_mapping reaches the expression. | values['use_sim_time'].lower |
| 61 | )] | Statement / continuation | Contributes )] to the surrounding expression, declaration or configuration. | Interpreted in include_mapping; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 65 | share = Path(get_package_share_directory("booster_t2_slam")) | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 66 | default_db = default_database_path() | Assignment / annotation | Updates default_db from default_database_path(). | Evaluated in generate_launch_description; state changes may affect later calls. | default_db |
| 67 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('rgb_topic', default_value='/boostercamera/head/rgb'), DeclareLaunchArgument('depth_topic', default_val…. | Control and any result return to the caller. | Caller |
| 68 | DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgb_topic', default_value='/boostercamera/head/rgb'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 69 | DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_topic', default_value='/boostercamera/head/depth'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 70 | DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_info_topic', default_value='/boostercamera/head/rgb/camera_info'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 71 | DeclareLaunchArgument("odom_topic", default_value="/odom"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_topic', default_value='/odom'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 72 | DeclareLaunchArgument("imu_topic", default_value="/rtabmap/unused_imu"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'imu_topic', default_value='/rtabmap/unused_imu'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 73 | DeclareLaunchArgument("frame_id", default_value="base_footprint"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'frame_id', default_value='base_footprint'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 74 | DeclareLaunchArgument("odom_frame_id", default_value="odom"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_frame_id', default_value='odom'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 75 | DeclareLaunchArgument("vo_frame_id", default_value="rgbd_odom"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'vo_frame_id', default_value='rgbd_odom'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 76 | DeclareLaunchArgument("odometry", default_value="tf", choices=["tf", "topic", "rgbd"], | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odometry', default_value='tf', choices=['tf', 'topic', 'rgbd'], description='External TF, external Odometry topic, or official RGB-D fallback'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 77 | description="External TF, external Odometry topic, or official RGB-D fallback"), | Statement / continuation | Contributes description="External TF, external Odometry topic, or official RGB-D fallback"), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 78 | DeclareLaunchArgument("localization", default_value="false", choices=["true", "false"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'localization', default_value='false', choices=['true', 'false']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 79 | DeclareLaunchArgument("initial_pose", default_value="", description="Optional RTAB-Map localization seed"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'initial_pose', default_value='', description='Optional RTAB-Map localization seed'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 80 | DeclareLaunchArgument("database_path", default_value=str(default_db)), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value=str(default_db). Runs in generate_launch_description. | DeclareLaunchArgument |
| 81 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'compact_depth', default_value='true', choices=['true', 'false'], description='Store depth in millimeters using RVL compression'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 82 | "compact_depth", default_value="true", choices=["true", "false"], | Statement / continuation | Contributes "compact_depth", default_value="true", choices=["true", "false"], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 83 | description="Store depth in millimeters using RVL compression", | Statement / continuation | Contributes description="Store depth in millimeters using RVL compression", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 84 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | DeclareLaunchArgument("use_sim_time", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_sim_time', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 86 | DeclareLaunchArgument("gazebo_pose_prior", default_value="false", choices=["true", "false"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gazebo_pose_prior', default_value='false', choices=['true', 'false']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 87 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'planar_registration', default_value='false', choices=['true', 'false'], description='Constrain registration to x, y and yaw for a flat-floor base'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 88 | "planar_registration", default_value="false", choices=["true", "false"], | Statement / continuation | Contributes "planar_registration", default_value="false", choices=["true", "false"], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 89 | description="Constrain registration to x, y and yaw for a flat-floor base", | Statement / continuation | Contributes description="Constrain registration to x, y and yaw for a flat-floor base", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 90 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | DeclareLaunchArgument("approx_sync", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'approx_sync', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 92 | DeclareLaunchArgument("qos", default_value="2", choices=["0", "1", "2"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos', default_value='2', choices=['0', '1', '2']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 93 | DeclareLaunchArgument("rviz", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 94 | OpaqueFunction(function=include_mapping, args=[share]), | Function or method call | Applies OpaqueFunction to the configured arguments. | Runs when generate_launch_description reaches the expression. | OpaqueFunction |
| 95 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d3f4ca0512075d"></a>

#### 10.184 Booster_T2/ros2_ws/src/booster_t2_slam/launch/slam_simulation.launch.py

- Package and format booster_t2_slam · python · simulation. 197 lines.
- Role ROS launch graph for slam simulation.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/camera_tf.launch.py](part_015.md#f-59f27621275924), [Booster_T2/ros2_ws/src/booster_t2_slam/launch/rgbd_mapping.launch.py](#f-8942c0cf4469fc).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L28.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  from datetime import datetime
    4  from pathlib import Path
    5  
    6  from ament_index_python.packages import (
    7      get_package_share_directory,
    8  )
    9  
   10  from launch import LaunchDescription
   11  
   12  from launch.actions import (
   13      DeclareLaunchArgument,
   14      IncludeLaunchDescription,
   15  )
   16  
   17  from launch.launch_description_sources import (
   18      PythonLaunchDescriptionSource,
   19  )
   20  
   21  from launch.substitutions import LaunchConfiguration
   22  
   23  from launch_ros.actions import Node
   24  
   25  from launch_ros.parameter_descriptions import ParameterValue
   26  
   27  
   28  def generate_launch_description():
   29  
   30      # Locate the installed Booster T2 SLAM package.
   31      package_share = Path(
   32          get_package_share_directory("booster_t2_slam")
   33      )
   34  
   35      # Default offline RGB-D dataset location.
   36      default_dataset = (
   37          Path.home()
   38          / "booster_t2_sim"
   39          / "02_offline"
   40          / "datasets"
   41          / "rgbd_dataset_freiburg1_desk"
   42      )
   43  
   44      # Permanent database directory.
   45      database_dir = (
   46          Path.home()
   47          / "booster_t2_validation"
   48          / "slam"
   49          / "databases"
   50      )
   51  
   52      database_dir.mkdir(
   53          parents=True,
   54          exist_ok=True,
   55      )
   56  
   57      # Generate a new database name for every launch.
   58      timestamp = datetime.now().strftime(
   59          "%Y%m%d_%H%M%S_%f"
   60      )
   61  
   62      default_database = (
   63          database_dir
   64          / f"booster_t2_slam_{timestamp}.db"
   65      )
   66  
   67      # Configurable launch parameters.
   68      dataset_root = LaunchConfiguration("dataset_root")
   69      playback_rate = LaunchConfiguration("playback_rate")
   70      start_delay = LaunchConfiguration("start_delay")
   71      loop = LaunchConfiguration("loop")
   72      rtabmap_viz = LaunchConfiguration("rtabmap_viz")
   73      rviz = LaunchConfiguration("rviz")
   74      database_path = LaunchConfiguration("database_path")
   75  
   76      # Reuse the existing static camera TF launch.
   77      camera_tf = IncludeLaunchDescription(
   78          PythonLaunchDescriptionSource(
   79              str(
   80                  package_share
   81                  / "launch"
   82                  / "camera_tf.launch.py"
   83              )
   84          )
   85      )
   86  
   87      # Reuse the existing RTAB-Map mapping launch.
   88      mapping = IncludeLaunchDescription(
   89          PythonLaunchDescriptionSource(
   90              str(
   91                  package_share
   92                  / "launch"
   93                  / "rgbd_mapping.launch.py"
   94              )
   95          ),
   96          launch_arguments={
   97              "use_sim_time": "false",
   98              "rtabmap_viz": rtabmap_viz,
   99              "rviz": rviz,
  100              "database_path": database_path,
  101          }.items(),
  102      )
  103  
  104      # Start the existing RGB-D dataset playback node.
  105      playback = Node(
  106          package="booster_t2_slam",
  107          executable="rgbd_playback_node",
  108          name="rgbd_playback_node",
  109          output="screen",
  110          parameters=[{
  111              "use_sim_time": False,
  112  
  113              "dataset_root": ParameterValue(
  114                  dataset_root,
  115                  value_type=str,
  116              ),
  117  
  118              "playback_rate": ParameterValue(
  119                  playback_rate,
  120                  value_type=float,
  121              ),
  122  
  123              "start_delay": ParameterValue(
  124                  start_delay,
  125                  value_type=float,
  126              ),
  127  
  128              "loop": ParameterValue(
  129                  loop,
  130                  value_type=bool,
  131              ),
  132  
  133              "frame_id": "camera_optical_frame",
  134  
  135              "rgb_topic":
  136                  "/boostercamera/head/rgb",
  137  
  138              "depth_topic":
  139                  "/boostercamera/head/depth",
  140  
  141              "camera_info_topic":
  142                  "/boostercamera/head/rgb/camera_info",
  143          }],
  144      )
  145  
  146      # Declare arguments and start all components.
  147      return LaunchDescription([
  148  
  149          DeclareLaunchArgument(
  150              "dataset_root",
  151              default_value=str(default_dataset),
  152              description="Offline RGB-D dataset directory",
  153          ),
  154  
  155          DeclareLaunchArgument(
  156              "playback_rate",
  157              default_value="0.2",
  158              description="Dataset playback speed multiplier",
  159          ),
  160  
  161          DeclareLaunchArgument(
  162              "start_delay",
  163              default_value="15.0",
  164              description="Delay before publishing RGB-D data",
  165          ),
  166  
  167          DeclareLaunchArgument(
  168              "loop",
  169              default_value="false",
  170              description="Repeat dataset playback",
  171          ),
  172  
  173          DeclareLaunchArgument(
  174              "rtabmap_viz",
  175              default_value="false",
  176              description="Enable RTAB-Map graphical interface",
  177          ),
  178  
  179          DeclareLaunchArgument(
  180              "rviz",
  181              default_value="false",
  182              description="Enable RViz2 visualization",
  183          ),
  184  
  185          DeclareLaunchArgument(
  186              "database_path",
  187              default_value=str(default_database),
  188              description="Persistent SLAM database path",
  189          ),
  190  
  191          camera_tf,
  192  
  193          mapping,
  194  
  195          playback,
  196  
  197      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from datetime import datetime | Python import | from datetime import datetime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | from ament_index_python.packages import ( | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | get_package_share_directory, | Statement / continuation | Contributes get_package_share_directory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from launch.actions import ( | Python import | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | DeclareLaunchArgument, | Statement / continuation | Contributes DeclareLaunchArgument, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | IncludeLaunchDescription, | Statement / continuation | Contributes IncludeLaunchDescription, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from launch.launch_description_sources import ( | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | PythonLaunchDescriptionSource, | Statement / continuation | Contributes PythonLaunchDescriptionSource, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | # Locate the installed Booster T2 SLAM package. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | package_share = Path( | Assignment / annotation | Updates package_share from Path(get_package_share_directory('booster_t2_slam')). | Evaluated in generate_launch_description; state changes may affect later calls. | package_share |
| 32 | get_package_share_directory("booster_t2_slam") | Function or method call | Applies get_package_share_directory to 'booster_t2_slam'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 33 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | # Default offline RGB-D dataset location. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | default_dataset = ( | Assignment / annotation | Updates default_dataset from Path.home() / 'booster_t2_sim' / '02_offline' / 'datasets' / 'rgbd_dataset_freiburg1_desk'. | Evaluated in generate_launch_description; state changes may affect later calls. | default_dataset |
| 37 | Path.home() | Function or method call | Applies Path.home to the configured arguments. | Runs when generate_launch_description reaches the expression. | Path.home |
| 38 | / "booster_t2_sim" | Statement / continuation | Contributes / "booster_t2_sim" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 39 | / "02_offline" | Statement / continuation | Contributes / "02_offline" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 40 | / "datasets" | Statement / continuation | Contributes / "datasets" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | / "rgbd_dataset_freiburg1_desk" | Statement / continuation | Contributes / "rgbd_dataset_freiburg1_desk" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | # Permanent database directory. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | database_dir = ( | Assignment / annotation | Updates database_dir from Path.home() / 'booster_t2_validation' / 'slam' / 'databases'. | Evaluated in generate_launch_description; state changes may affect later calls. | database_dir |
| 46 | Path.home() | Function or method call | Applies Path.home to the configured arguments. | Runs when generate_launch_description reaches the expression. | Path.home |
| 47 | / "booster_t2_validation" | Statement / continuation | Contributes / "booster_t2_validation" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 | / "slam" | Statement / continuation | Contributes / "slam" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 49 | / "databases" | Statement / continuation | Contributes / "databases" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 50 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | database_dir.mkdir( | Function or method call | Applies database_dir.mkdir to the configured arguments. | Runs when generate_launch_description reaches the expression. | database_dir.mkdir |
| 53 | parents=True, | Statement / continuation | Contributes parents=True, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 54 | exist_ok=True, | Statement / continuation | Contributes exist_ok=True, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 55 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | # Generate a new database name for every launch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | timestamp = datetime.now().strftime( | Assignment / annotation | Updates timestamp from datetime.now().strftime('%Y%m%d_%H%M%S_%f'). | Evaluated in generate_launch_description; state changes may affect later calls. | timestamp |
| 59 | "%Y%m%d_%H%M%S_%f" | Statement / continuation | Contributes "%Y%m%d_%H%M%S_%f" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | default_database = ( | Assignment / annotation | Updates default_database from database_dir / f'booster_t2_slam_{timestamp}.db'. | Evaluated in generate_launch_description; state changes may affect later calls. | default_database |
| 63 | database_dir | Statement / continuation | Contributes database_dir to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 64 | / f"booster_t2_slam_{timestamp}.db" | Statement / continuation | Contributes / f"booster_t2_slam_{timestamp}.db" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 65 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | # Configurable launch parameters. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | dataset_root = LaunchConfiguration("dataset_root") | Assignment / annotation | Updates dataset_root from LaunchConfiguration('dataset_root'). | Evaluated in generate_launch_description; state changes may affect later calls. | dataset_root |
| 69 | playback_rate = LaunchConfiguration("playback_rate") | Assignment / annotation | Updates playback_rate from LaunchConfiguration('playback_rate'). | Evaluated in generate_launch_description; state changes may affect later calls. | playback_rate |
| 70 | start_delay = LaunchConfiguration("start_delay") | Assignment / annotation | Updates start_delay from LaunchConfiguration('start_delay'). | Evaluated in generate_launch_description; state changes may affect later calls. | start_delay |
| 71 | loop = LaunchConfiguration("loop") | Assignment / annotation | Updates loop from LaunchConfiguration('loop'). | Evaluated in generate_launch_description; state changes may affect later calls. | loop |
| 72 | rtabmap_viz = LaunchConfiguration("rtabmap_viz") | Assignment / annotation | Updates rtabmap_viz from LaunchConfiguration('rtabmap_viz'). | Evaluated in generate_launch_description; state changes may affect later calls. | rtabmap_viz |
| 73 | rviz = LaunchConfiguration("rviz") | Assignment / annotation | Updates rviz from LaunchConfiguration('rviz'). | Evaluated in generate_launch_description; state changes may affect later calls. | rviz |
| 74 | database_path = LaunchConfiguration("database_path") | Assignment / annotation | Updates database_path from LaunchConfiguration('database_path'). | Evaluated in generate_launch_description; state changes may affect later calls. | database_path |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | # Reuse the existing static camera TF launch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | camera_tf = IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(package_share / 'launch' / 'camera_tf.launch.py')). Runs in generate_launch_description. | IncludeLaunchDescription |
| 78 | PythonLaunchDescriptionSource( | Function or method call | Applies PythonLaunchDescriptionSource to str(package_share / 'launch' / 'camera_tf.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 79 | str( | Function or method call | Applies str to package_share / 'launch' / 'camera_tf.launch.py'. | Runs when generate_launch_description reaches the expression. | str |
| 80 | package_share | Statement / continuation | Contributes package_share to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 81 | / "launch" | Statement / continuation | Contributes / "launch" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 82 | / "camera_tf.launch.py" | Statement / continuation | Contributes / "camera_tf.launch.py" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 83 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | # Reuse the existing RTAB-Map mapping launch. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | mapping = IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(package_share / 'launch' / 'rgbd_mapping.launch.py')), launch_arguments={'use_sim_time': 'false', 'rtabmap_viz': rtabmap_viz, 'rviz': rviz, …. Runs in generate_launch_description. | IncludeLaunchDescription |
| 89 | PythonLaunchDescriptionSource( | Function or method call | Applies PythonLaunchDescriptionSource to str(package_share / 'launch' / 'rgbd_mapping.launch.py'). | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 90 | str( | Function or method call | Applies str to package_share / 'launch' / 'rgbd_mapping.launch.py'. | Runs when generate_launch_description reaches the expression. | str |
| 91 | package_share | Statement / continuation | Contributes package_share to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 92 | / "launch" | Statement / continuation | Contributes / "launch" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 93 | / "rgbd_mapping.launch.py" | Statement / continuation | Contributes / "rgbd_mapping.launch.py" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 94 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | launch_arguments={ | Function or method call | Applies {'use_sim_time': 'false', 'rtabmap_viz': rtabmap_viz, 'rviz': rviz, 'database_path': database_path}.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | {'use_sim_time': 'false', 'rtabmap_viz': rtabmap_viz, 'rviz': rviz, 'database_path': database_path}.items |
| 97 | "use_sim_time": "false", | Statement / continuation | Contributes "use_sim_time": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 98 | "rtabmap_viz": rtabmap_viz, | Statement / continuation | Contributes "rtabmap_viz": rtabmap_viz, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 99 | "rviz": rviz, | Statement / continuation | Contributes "rviz": rviz, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 100 | "database_path": database_path, | Statement / continuation | Contributes "database_path": database_path, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 101 | }.items(), | Statement / continuation | Contributes }.items(), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | # Start the existing RGB-D dataset playback node. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | playback = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='rgbd_playback_node', name='rgbd_playback_node', output='screen', parameters=[{'use_sim_time': False, 'dataset_root': ParameterValue(dat…. Runs in generate_launch_description. | Node |
| 106 | package="booster_t2_slam", | Statement / continuation | Contributes package="booster_t2_slam", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 107 | executable="rgbd_playback_node", | Statement / continuation | Contributes executable="rgbd_playback_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 108 | name="rgbd_playback_node", | Statement / continuation | Contributes name="rgbd_playback_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 109 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 110 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 111 | "use_sim_time": False, | Statement / continuation | Contributes "use_sim_time": False, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | "dataset_root": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | dataset_root, value_type=str. Runs in generate_launch_description. | ParameterValue |
| 114 | dataset_root, | Statement / continuation | Contributes dataset_root, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 115 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 116 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | "playback_rate": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | playback_rate, value_type=float. Runs in generate_launch_description. | ParameterValue |
| 119 | playback_rate, | Statement / continuation | Contributes playback_rate, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 120 | value_type=float, | Statement / continuation | Contributes value_type=float, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 121 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | "start_delay": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | start_delay, value_type=float. Runs in generate_launch_description. | ParameterValue |
| 124 | start_delay, | Statement / continuation | Contributes start_delay, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 125 | value_type=float, | Statement / continuation | Contributes value_type=float, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 126 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | "loop": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | loop, value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 129 | loop, | Statement / continuation | Contributes loop, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 130 | value_type=bool, | Statement / continuation | Contributes value_type=bool, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 131 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | "frame_id": "camera_optical_frame", | Statement / continuation | Contributes "frame_id": "camera_optical_frame", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | "rgb_topic": | Statement / continuation | Contributes "rgb_topic": to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 136 | "/boostercamera/head/rgb", | Statement / continuation | Contributes "/boostercamera/head/rgb", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | "depth_topic": | Statement / continuation | Contributes "depth_topic": to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 139 | "/boostercamera/head/depth", | Statement / continuation | Contributes "/boostercamera/head/depth", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | "camera_info_topic": | Statement / continuation | Contributes "camera_info_topic": to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 142 | "/boostercamera/head/rgb/camera_info", | Statement / continuation | Contributes "/boostercamera/head/rgb/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 143 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 144 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | # Declare arguments and start all components. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('dataset_root', default_value=str(default_dataset), description='Offline RGB-D dataset directory'), Dec…. | Control and any result return to the caller. | Caller |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'dataset_root', default_value=str(default_dataset), description='Offline RGB-D dataset directory'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 150 | "dataset_root", | Statement / continuation | Contributes "dataset_root", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 151 | default_value=str(default_dataset), | Function or method call | Applies str to default_dataset. | Runs when generate_launch_description reaches the expression. | str |
| 152 | description="Offline RGB-D dataset directory", | Statement / continuation | Contributes description="Offline RGB-D dataset directory", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 153 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'playback_rate', default_value='0.2', description='Dataset playback speed multiplier'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 156 | "playback_rate", | Statement / continuation | Contributes "playback_rate", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 157 | default_value="0.2", | Statement / continuation | Contributes default_value="0.2", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 158 | description="Dataset playback speed multiplier", | Statement / continuation | Contributes description="Dataset playback speed multiplier", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 159 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'start_delay', default_value='15.0', description='Delay before publishing RGB-D data'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 162 | "start_delay", | Statement / continuation | Contributes "start_delay", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 163 | default_value="15.0", | Statement / continuation | Contributes default_value="15.0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 164 | description="Delay before publishing RGB-D data", | Statement / continuation | Contributes description="Delay before publishing RGB-D data", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 165 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'loop', default_value='false', description='Repeat dataset playback'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 168 | "loop", | Statement / continuation | Contributes "loop", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 169 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 170 | description="Repeat dataset playback", | Statement / continuation | Contributes description="Repeat dataset playback", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 171 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rtabmap_viz', default_value='false', description='Enable RTAB-Map graphical interface'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 174 | "rtabmap_viz", | Statement / continuation | Contributes "rtabmap_viz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 175 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 176 | description="Enable RTAB-Map graphical interface", | Statement / continuation | Contributes description="Enable RTAB-Map graphical interface", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 177 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz', default_value='false', description='Enable RViz2 visualization'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 180 | "rviz", | Statement / continuation | Contributes "rviz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 181 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 182 | description="Enable RViz2 visualization", | Statement / continuation | Contributes description="Enable RViz2 visualization", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 183 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value=str(default_database), description='Persistent SLAM database path'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 186 | "database_path", | Statement / continuation | Contributes "database_path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 187 | default_value=str(default_database), | Function or method call | Applies str to default_database. | Runs when generate_launch_description reaches the expression. | str |
| 188 | description="Persistent SLAM database path", | Statement / continuation | Contributes description="Persistent SLAM database path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 189 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | camera_tf, | Statement / continuation | Contributes camera_tf, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | mapping, | Statement / continuation | Contributes mapping, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | playback, | Statement / continuation | Contributes playback, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-751391c7f5c191"></a>

#### 10.185 Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_bench/model.config

- Package and format booster_t2_slam · xml · mode depends on caller. 6 lines.
- Role model — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <model>
    3    <name>Corridor bench</name>
    4    <version>1.0</version>
    5    <sdf version="1.12">model.sdf</sdf>
    6  </model>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 3 | &lt;name&gt;Corridor bench&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 4 | &lt;version&gt;1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 5 | &lt;sdf version="1.12"&gt;model.sdf&lt;/sdf&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |
| 6 | &lt;/model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |

<a id="f-f9a77b4669fce1"></a>

#### 10.186 Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_bench/model.sdf

- Package and format booster_t2_slam · xml · mode depends on caller. 168 lines.
- Role model — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <sdf version="1.12">
    3    <model name="corridor_bench">
    4      <static>true</static>
    5      <link name="bench">
    6        <visual name="top">
    7          <pose>0 0 0.45 0 0 0</pose>
    8          <geometry>
    9            <box>
   10              <size>1.1 0.48 0.09</size>
   11            </box>
   12          </geometry>
   13          <material>
   14            <ambient>0.27 0.51 0.63 1</ambient>
   15            <diffuse>0.27 0.51 0.63 1</diffuse>
   16          </material>
   17        </visual>
   18        <collision name="top_collision">
   19          <pose>0 0 0.45 0 0 0</pose>
   20          <geometry>
   21            <box>
   22              <size>1.1 0.48 0.09</size>
   23            </box>
   24          </geometry>
   25        </collision>
   26        <visual name="leg_00">
   27          <pose>-0.44 -0.17 0.225 0 0 0</pose>
   28          <geometry>
   29            <box>
   30              <size>0.08 0.08 0.45</size>
   31            </box>
   32          </geometry>
   33          <material>
   34            <ambient>0.25 0.30 0.35 1</ambient>
   35            <diffuse>0.25 0.30 0.35 1</diffuse>
   36          </material>
   37        </visual>
   38        <collision name="leg_00_collision">
   39          <pose>-0.44 -0.17 0.225 0 0 0</pose>
   40          <geometry>
   41            <box>
   42              <size>0.08 0.08 0.45</size>
   43            </box>
   44          </geometry>
   45        </collision>
   46        <visual name="leg_01">
   47          <pose>-0.44 0.17 0.225 0 0 0</pose>
   48          <geometry>
   49            <box>
   50              <size>0.08 0.08 0.45</size>
   51            </box>
   52          </geometry>
   53          <material>
   54            <ambient>0.25 0.30 0.35 1</ambient>
   55            <diffuse>0.25 0.30 0.35 1</diffuse>
   56          </material>
   57        </visual>
   58        <collision name="leg_01_collision">
   59          <pose>-0.44 0.17 0.225 0 0 0</pose>
   60          <geometry>
   61            <box>
   62              <size>0.08 0.08 0.45</size>
   63            </box>
   64          </geometry>
   65        </collision>
   66        <visual name="leg_10">
   67          <pose>0.44 -0.17 0.225 0 0 0</pose>
   68          <geometry>
   69            <box>
   70              <size>0.08 0.08 0.45</size>
   71            </box>
   72          </geometry>
   73          <material>
   74            <ambient>0.25 0.30 0.35 1</ambient>
   75            <diffuse>0.25 0.30 0.35 1</diffuse>
   76          </material>
   77        </visual>
   78        <collision name="leg_10_collision">
   79          <pose>0.44 -0.17 0.225 0 0 0</pose>
   80          <geometry>
   81            <box>
   82              <size>0.08 0.08 0.45</size>
   83            </box>
   84          </geometry>
   85        </collision>
   86        <visual name="leg_11">
   87          <pose>0.44 0.17 0.225 0 0 0</pose>
   88          <geometry>
   89            <box>
   90              <size>0.08 0.08 0.45</size>
   91            </box>
   92          </geometry>
   93          <material>
   94            <ambient>0.25 0.30 0.35 1</ambient>
   95            <diffuse>0.25 0.30 0.35 1</diffuse>
   96          </material>
   97        </visual>
   98        <collision name="leg_11_collision">
   99          <pose>0.44 0.17 0.225 0 0 0</pose>
  100          <geometry>
  101            <box>
  102              <size>0.08 0.08 0.45</size>
  103            </box>
  104          </geometry>
  105        </collision>
  106        <visual name="back">
  107          <pose>0 0.205 0.70 0 0 0</pose>
  108          <geometry>
  109            <box>
  110              <size>1.1 0.065 0.22</size>
  111            </box>
  112          </geometry>
  113          <material>
  114            <ambient>0.27 0.51 0.63 1</ambient>
  115            <diffuse>0.27 0.51 0.63 1</diffuse>
  116          </material>
  117        </visual>
  118        <collision name="back_collision">
  119          <pose>0 0.205 0.70 0 0 0</pose>
  120          <geometry>
  121            <box>
  122              <size>1.1 0.065 0.22</size>
  123            </box>
  124          </geometry>
  125        </collision>
  126        <visual name="back_post_0">
  127          <pose>-0.44 0.205 0.60 0 0 0</pose>
  128          <geometry>
  129            <box>
  130              <size>0.06 0.06 0.29</size>
  131            </box>
  132          </geometry>
  133          <material>
  134            <ambient>0.25 0.30 0.35 1</ambient>
  135            <diffuse>0.25 0.30 0.35 1</diffuse>
  136          </material>
  137        </visual>
  138        <collision name="back_post_0_collision">
  139          <pose>-0.44 0.205 0.60 0 0 0</pose>
  140          <geometry>
  141            <box>
  142              <size>0.06 0.06 0.29</size>
  143            </box>
  144          </geometry>
  145        </collision>
  146        <visual name="back_post_1">
  147          <pose>0.44 0.205 0.60 0 0 0</pose>
  148          <geometry>
  149            <box>
  150              <size>0.06 0.06 0.29</size>
  151            </box>
  152          </geometry>
  153          <material>
  154            <ambient>0.25 0.30 0.35 1</ambient>
  155            <diffuse>0.25 0.30 0.35 1</diffuse>
  156          </material>
  157        </visual>
  158        <collision name="back_post_1_collision">
  159          <pose>0.44 0.205 0.60 0 0 0</pose>
  160          <geometry>
  161            <box>
  162              <size>0.06 0.06 0.29</size>
  163            </box>
  164          </geometry>
  165        </collision>
  166      </link>
  167    </model>
  168  </sdf>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;sdf version="1.12"&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |
| 3 | &lt;model name="corridor_bench"&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 4 | &lt;static&gt;true&lt;/static&gt; | Markup element | Defines or closes the static element. | Parsed by the owning manifest, model or markup loader. | static |
| 5 | &lt;link name="bench"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 6 | &lt;visual name="top"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 7 | &lt;pose&gt;0 0 0.45 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 8 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 9 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 10 | &lt;size&gt;1.1 0.48 0.09&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 11 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 12 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 13 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 14 | &lt;ambient&gt;0.27 0.51 0.63 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 15 | &lt;diffuse&gt;0.27 0.51 0.63 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 16 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 17 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 18 | &lt;collision name="top_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 19 | &lt;pose&gt;0 0 0.45 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 20 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 21 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 22 | &lt;size&gt;1.1 0.48 0.09&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 23 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 24 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 25 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 26 | &lt;visual name="leg_00"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 27 | &lt;pose&gt;-0.44 -0.17 0.225 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 28 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 29 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 30 | &lt;size&gt;0.08 0.08 0.45&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 31 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 32 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 33 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 34 | &lt;ambient&gt;0.25 0.30 0.35 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 35 | &lt;diffuse&gt;0.25 0.30 0.35 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 36 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 37 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 38 | &lt;collision name="leg_00_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 39 | &lt;pose&gt;-0.44 -0.17 0.225 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 40 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 41 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 42 | &lt;size&gt;0.08 0.08 0.45&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 43 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 44 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 45 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 46 | &lt;visual name="leg_01"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 47 | &lt;pose&gt;-0.44 0.17 0.225 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 48 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 49 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 50 | &lt;size&gt;0.08 0.08 0.45&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 51 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 52 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 53 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 54 | &lt;ambient&gt;0.25 0.30 0.35 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 55 | &lt;diffuse&gt;0.25 0.30 0.35 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 56 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 57 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 58 | &lt;collision name="leg_01_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 59 | &lt;pose&gt;-0.44 0.17 0.225 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 60 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 61 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 62 | &lt;size&gt;0.08 0.08 0.45&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 63 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 64 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 65 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 66 | &lt;visual name="leg_10"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 67 | &lt;pose&gt;0.44 -0.17 0.225 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 68 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 69 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 70 | &lt;size&gt;0.08 0.08 0.45&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 71 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 72 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 73 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 74 | &lt;ambient&gt;0.25 0.30 0.35 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 75 | &lt;diffuse&gt;0.25 0.30 0.35 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 76 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 77 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 78 | &lt;collision name="leg_10_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 79 | &lt;pose&gt;0.44 -0.17 0.225 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 80 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 81 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 82 | &lt;size&gt;0.08 0.08 0.45&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 83 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 84 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 85 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 86 | &lt;visual name="leg_11"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 87 | &lt;pose&gt;0.44 0.17 0.225 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 88 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 89 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 90 | &lt;size&gt;0.08 0.08 0.45&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 91 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 92 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 93 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 94 | &lt;ambient&gt;0.25 0.30 0.35 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 95 | &lt;diffuse&gt;0.25 0.30 0.35 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 96 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 97 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 98 | &lt;collision name="leg_11_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 99 | &lt;pose&gt;0.44 0.17 0.225 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 100 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 101 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 102 | &lt;size&gt;0.08 0.08 0.45&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 103 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 104 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 105 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 106 | &lt;visual name="back"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 107 | &lt;pose&gt;0 0.205 0.70 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 108 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 109 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 110 | &lt;size&gt;1.1 0.065 0.22&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 111 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 112 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 113 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 114 | &lt;ambient&gt;0.27 0.51 0.63 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 115 | &lt;diffuse&gt;0.27 0.51 0.63 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 116 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 117 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 118 | &lt;collision name="back_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 119 | &lt;pose&gt;0 0.205 0.70 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 120 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 121 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 122 | &lt;size&gt;1.1 0.065 0.22&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 123 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 124 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 125 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 126 | &lt;visual name="back_post_0"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 127 | &lt;pose&gt;-0.44 0.205 0.60 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 128 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 129 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 130 | &lt;size&gt;0.06 0.06 0.29&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 131 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 132 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 133 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 134 | &lt;ambient&gt;0.25 0.30 0.35 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 135 | &lt;diffuse&gt;0.25 0.30 0.35 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 136 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 137 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 138 | &lt;collision name="back_post_0_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 139 | &lt;pose&gt;-0.44 0.205 0.60 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 140 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 141 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 142 | &lt;size&gt;0.06 0.06 0.29&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 143 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 144 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 145 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 146 | &lt;visual name="back_post_1"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 147 | &lt;pose&gt;0.44 0.205 0.60 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 148 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 149 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 150 | &lt;size&gt;0.06 0.06 0.29&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 151 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 152 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 153 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 154 | &lt;ambient&gt;0.25 0.30 0.35 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 155 | &lt;diffuse&gt;0.25 0.30 0.35 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 156 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 157 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 158 | &lt;collision name="back_post_1_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 159 | &lt;pose&gt;0.44 0.205 0.60 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 160 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 161 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 162 | &lt;size&gt;0.06 0.06 0.29&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 163 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 164 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 165 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 166 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 167 | &lt;/model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 168 | &lt;/sdf&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |

<a id="f-a2b0e6bab51f1a"></a>

#### 10.187 Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_cart/model.config

- Package and format booster_t2_slam · xml · mode depends on caller. 6 lines.
- Role model — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <model>
    3    <name>Booster T2 RGB-D mobile cart</name>
    4    <version>1.0</version>
    5    <sdf version="1.12">model.sdf</sdf>
    6  </model>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 3 | &lt;name&gt;Booster T2 RGB-D mobile cart&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 4 | &lt;version&gt;1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 5 | &lt;sdf version="1.12"&gt;model.sdf&lt;/sdf&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |
| 6 | &lt;/model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |

<a id="f-f5fb6926c91f89"></a>

#### 10.188 Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_cart/model.sdf

- Package and format booster_t2_slam · xml · mode depends on caller. 322 lines.
- Role model — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <sdf version="1.12">
    3    <model name="booster_rgbd_rig">
    4      <static>false</static>
    5      <link name="base_link">
    6        <inertial>
    7          <pose>0 0 0.23 0 0 0</pose>
    8          <mass>9.0</mass>
    9          <inertia>
   10            <ixx>0.55</ixx>
   11            <iyy>0.65</iyy>
   12            <izz>0.3</izz>
   13            <ixy>0</ixy>
   14            <iyz>0</iyz>
   15            <ixz>0</ixz>
   16          </inertia>
   17        </inertial>
   18        <visual name="chassis">
   19          <pose>0 0 0.18 0 0 0</pose>
   20          <geometry>
   21            <box>
   22              <size>0.42 0.31 0.18</size>
   23            </box>
   24          </geometry>
   25          <material>
   26            <ambient>0.94 0.39 0.11 1</ambient>
   27            <diffuse>0.94 0.39 0.11 1</diffuse>
   28          </material>
   29        </visual>
   30        <collision name="chassis_collision">
   31          <pose>0 0 0.18 0 0 0</pose>
   32          <geometry>
   33            <box>
   34              <size>0.42 0.31 0.18</size>
   35            </box>
   36          </geometry>
   37        </collision>
   38        <visual name="mast">
   39          <pose>-0.055 0 0.74 0 0 0</pose>
   40          <geometry>
   41            <box>
   42              <size>0.06 0.06 1.14</size>
   43            </box>
   44          </geometry>
   45          <material>
   46            <ambient>0.15 0.20 0.23 1</ambient>
   47            <diffuse>0.15 0.20 0.23 1</diffuse>
   48          </material>
   49        </visual>
   50        <collision name="mast_collision">
   51          <pose>-0.055 0 0.74 0 0 0</pose>
   52          <geometry>
   53            <box>
   54              <size>0.06 0.06 1.14</size>
   55            </box>
   56          </geometry>
   57        </collision>
   58        <visual name="camera_housing">
   59          <pose>-0.09 0 1.362322 0 0.436332313 0</pose>
   60          <geometry>
   61            <box>
   62              <size>0.12 0.26 0.12</size>
   63            </box>
   64          </geometry>
   65          <material>
   66            <ambient>0.95 0.48 0.12 1</ambient>
   67            <diffuse>0.95 0.48 0.12 1</diffuse>
   68          </material>
   69        </visual>
   70        <collision name="camera_housing_collision">
   71          <pose>-0.09 0 1.362322 0 0.436332313 0</pose>
   72          <geometry>
   73            <box>
   74              <size>0.12 0.26 0.12</size>
   75            </box>
   76          </geometry>
   77        </collision>
   78        <visual name="front_plate">
   79          <pose>0.212 0 0.19 0 0 0</pose>
   80          <geometry>
   81            <box>
   82              <size>0.012 0.22 0.08</size>
   83            </box>
   84          </geometry>
   85          <material>
   86            <ambient>0.93 0.86 0.60 1</ambient>
   87            <diffuse>0.93 0.86 0.60 1</diffuse>
   88          </material>
   89        </visual>
   90        <visual name="front_castor">
   91          <pose>0.17 0 0.037 0 0 0</pose>
   92          <geometry>
   93            <sphere>
   94              <radius>0.037</radius>
   95            </sphere>
   96          </geometry>
   97          <material>
   98            <ambient>0.21 0.22 0.24 1</ambient>
   99            <diffuse>0.21 0.22 0.24 1</diffuse>
  100          </material>
  101        </visual>
  102        <collision name="front_castor_collision">
  103          <pose>0.17 0 0.037 0 0 0</pose>
  104          <geometry>
  105            <sphere>
  106              <radius>0.037</radius>
  107            </sphere>
  108          </geometry>
  109          <surface>
  110            <friction>
  111              <ode>
  112                <mu>0.005</mu>
  113                <mu2>0.005</mu2>
  114              </ode>
  115            </friction>
  116          </surface>
  117        </collision>
  118        <visual name="rear_castor">
  119          <pose>-0.17 0 0.037 0 0 0</pose>
  120          <geometry>
  121            <sphere>
  122              <radius>0.037</radius>
  123            </sphere>
  124          </geometry>
  125          <material>
  126            <ambient>0.21 0.22 0.24 1</ambient>
  127            <diffuse>0.21 0.22 0.24 1</diffuse>
  128          </material>
  129        </visual>
  130        <collision name="rear_castor_collision">
  131          <pose>-0.17 0 0.037 0 0 0</pose>
  132          <geometry>
  133            <sphere>
  134              <radius>0.037</radius>
  135            </sphere>
  136          </geometry>
  137          <surface>
  138            <friction>
  139              <ode>
  140                <mu>0.005</mu>
  141                <mu2>0.005</mu2>
  142              </ode>
  143            </friction>
  144          </surface>
  145        </collision>
  146        <sensor name="base_imu" type="imu">
  147          <always_on>true</always_on>
  148          <update_rate>50</update_rate>
  149          <topic>/booster_corridor/imu</topic>
  150          <frame_id>base_footprint</frame_id>
  151        </sensor>
  152        <sensor name="head_rgbd" type="rgbd_camera">
  153          <pose>0 0 1.362322 0 0.436332313 0</pose>
  154          <always_on>true</always_on>
  155          <update_rate>12</update_rate>
  156          <topic>/booster_rgbd</topic>
  157          <frame_id>camera_optical_frame</frame_id>
  158          <camera>
  159            <horizontal_fov>1.52</horizontal_fov>
  160            <image>
  161              <width>640</width>
  162              <height>480</height>
  163              <format>R8G8B8</format>
  164            </image>
  165            <clip>
  166              <near>0.12</near>
  167              <far>8.0</far>
  168            </clip>
  169          </camera>
  170        </sensor>
  171      </link>
  172      <link name="left_wheel_link">
  173        <pose>0 0.1775 0.105 0 0 0</pose>
  174        <inertial>
  175          <mass>0.32</mass>
  176          <inertia>
  177            <ixx>0.001</ixx>
  178            <iyy>0.0018</iyy>
  179            <izz>0.001</izz>
  180            <ixy>0</ixy>
  181            <iyz>0</iyz>
  182            <ixz>0</ixz>
  183          </inertia>
  184        </inertial>
  185        <visual name="tire">
  186          <pose>0 0 0 1.57079632679 0 0</pose>
  187          <geometry>
  188            <cylinder>
  189              <radius>0.105</radius>
  190              <length>0.045</length>
  191            </cylinder>
  192          </geometry>
  193          <material>
  194            <ambient>0.08 0.09 0.10 1</ambient>
  195            <diffuse>0.08 0.09 0.10 1</diffuse>
  196          </material>
  197        </visual>
  198        <collision name="tire_collision">
  199          <pose>0 0 0 1.57079632679 0 0</pose>
  200          <geometry>
  201            <cylinder>
  202              <radius>0.105</radius>
  203              <length>0.045</length>
  204            </cylinder>
  205          </geometry>
  206          <surface>
  207            <friction>
  208              <ode>
  209                <mu>1.4</mu>
  210                <mu2>1.4</mu2>
  211              </ode>
  212            </friction>
  213          </surface>
  214        </collision>
  215        <visual name="hub">
  216          <pose>0 0 0 1.57079632679 0 0</pose>
  217          <geometry>
  218            <cylinder>
  219              <radius>0.045</radius>
  220              <length>0.048</length>
  221            </cylinder>
  222          </geometry>
  223          <material>
  224            <ambient>0.76 0.76 0.78 1</ambient>
  225            <diffuse>0.76 0.76 0.78 1</diffuse>
  226          </material>
  227        </visual>
  228      </link>
  229      <joint name="left_wheel_joint" type="revolute">
  230        <parent>base_link</parent>
  231        <child>left_wheel_link</child>
  232        <axis>
  233          <xyz>0 1 0</xyz>
  234        </axis>
  235      </joint>
  236      <link name="right_wheel_link">
  237        <pose>0 -0.1775 0.105 0 0 0</pose>
  238        <inertial>
  239          <mass>0.32</mass>
  240          <inertia>
  241            <ixx>0.001</ixx>
  242            <iyy>0.0018</iyy>
  243            <izz>0.001</izz>
  244            <ixy>0</ixy>
  245            <iyz>0</iyz>
  246            <ixz>0</ixz>
  247          </inertia>
  248        </inertial>
  249        <visual name="tire">
  250          <pose>0 0 0 1.57079632679 0 0</pose>
  251          <geometry>
  252            <cylinder>
  253              <radius>0.105</radius>
  254              <length>0.045</length>
  255            </cylinder>
  256          </geometry>
  257          <material>
  258            <ambient>0.08 0.09 0.10 1</ambient>
  259            <diffuse>0.08 0.09 0.10 1</diffuse>
  260          </material>
  261        </visual>
  262        <collision name="tire_collision">
  263          <pose>0 0 0 1.57079632679 0 0</pose>
  264          <geometry>
  265            <cylinder>
  266              <radius>0.105</radius>
  267              <length>0.045</length>
  268            </cylinder>
  269          </geometry>
  270          <surface>
  271            <friction>
  272              <ode>
  273                <mu>1.4</mu>
  274                <mu2>1.4</mu2>
  275              </ode>
  276            </friction>
  277          </surface>
  278        </collision>
  279        <visual name="hub">
  280          <pose>0 0 0 1.57079632679 0 0</pose>
  281          <geometry>
  282            <cylinder>
  283              <radius>0.045</radius>
  284              <length>0.048</length>
  285            </cylinder>
  286          </geometry>
  287          <material>
  288            <ambient>0.76 0.76 0.78 1</ambient>
  289            <diffuse>0.76 0.76 0.78 1</diffuse>
  290          </material>
  291        </visual>
  292      </link>
  293      <joint name="right_wheel_joint" type="revolute">
  294        <parent>base_link</parent>
  295        <child>right_wheel_link</child>
  296        <axis>
  297          <xyz>0 1 0</xyz>
  298        </axis>
  299      </joint>
  300      <plugin filename="gz-sim-diff-drive-system" name="gz::sim::systems::DiffDrive">
  301        <left_joint>left_wheel_joint</left_joint>
  302        <right_joint>right_wheel_joint</right_joint>
  303        <wheel_separation>0.355</wheel_separation>
  304        <wheel_radius>0.105</wheel_radius>
  305        <topic>/booster_corridor/cmd_vel</topic>
  306        <odom_topic>/booster_corridor/wheel_odom</odom_topic>
  307        <tf_topic>/booster_corridor/wheel_tf</tf_topic>
  308        <odom_publish_frequency>20</odom_publish_frequency>
  309        <frame_id>wheel_odom</frame_id>
  310        <child_frame_id>base_footprint</child_frame_id>
  311        <max_linear_acceleration>1.25</max_linear_acceleration>
  312        <max_angular_acceleration>2.0</max_angular_acceleration>
  313      </plugin>
  314      <plugin filename="gz-sim-pose-publisher-system" name="gz::sim::systems::PosePublisher">
  315        <publish_model_pose>true</publish_model_pose>
  316        <publish_link_pose>false</publish_link_pose>
  317        <use_pose_vector_msg>true</use_pose_vector_msg>
  318        <update_frequency>20</update_frequency>
  319        <topic>/booster_rgbd/ground_truth</topic>
  320      </plugin>
  321    </model>
  322  </sdf>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;sdf version="1.12"&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |
| 3 | &lt;model name="booster_rgbd_rig"&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 4 | &lt;static&gt;false&lt;/static&gt; | Markup element | Defines or closes the static element. | Parsed by the owning manifest, model or markup loader. | static |
| 5 | &lt;link name="base_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 6 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 7 | &lt;pose&gt;0 0 0.23 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 8 | &lt;mass&gt;9.0&lt;/mass&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 9 | &lt;inertia&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 10 | &lt;ixx&gt;0.55&lt;/ixx&gt; | Markup element | Defines or closes the ixx element. | Parsed by the owning manifest, model or markup loader. | ixx |
| 11 | &lt;iyy&gt;0.65&lt;/iyy&gt; | Markup element | Defines or closes the iyy element. | Parsed by the owning manifest, model or markup loader. | iyy |
| 12 | &lt;izz&gt;0.3&lt;/izz&gt; | Markup element | Defines or closes the izz element. | Parsed by the owning manifest, model or markup loader. | izz |
| 13 | &lt;ixy&gt;0&lt;/ixy&gt; | Markup element | Defines or closes the ixy element. | Parsed by the owning manifest, model or markup loader. | ixy |
| 14 | &lt;iyz&gt;0&lt;/iyz&gt; | Markup element | Defines or closes the iyz element. | Parsed by the owning manifest, model or markup loader. | iyz |
| 15 | &lt;ixz&gt;0&lt;/ixz&gt; | Markup element | Defines or closes the ixz element. | Parsed by the owning manifest, model or markup loader. | ixz |
| 16 | &lt;/inertia&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 17 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 18 | &lt;visual name="chassis"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 19 | &lt;pose&gt;0 0 0.18 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 20 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 21 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 22 | &lt;size&gt;0.42 0.31 0.18&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 23 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 24 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 25 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 26 | &lt;ambient&gt;0.94 0.39 0.11 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 27 | &lt;diffuse&gt;0.94 0.39 0.11 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 28 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 29 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 30 | &lt;collision name="chassis_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 31 | &lt;pose&gt;0 0 0.18 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 32 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 33 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 34 | &lt;size&gt;0.42 0.31 0.18&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 35 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 36 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 37 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 38 | &lt;visual name="mast"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 39 | &lt;pose&gt;-0.055 0 0.74 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 40 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 41 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 42 | &lt;size&gt;0.06 0.06 1.14&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 43 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 44 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 45 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 46 | &lt;ambient&gt;0.15 0.20 0.23 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 47 | &lt;diffuse&gt;0.15 0.20 0.23 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 48 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 49 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 50 | &lt;collision name="mast_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 51 | &lt;pose&gt;-0.055 0 0.74 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 52 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 53 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 54 | &lt;size&gt;0.06 0.06 1.14&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 55 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 56 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 57 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 58 | &lt;visual name="camera_housing"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 59 | &lt;pose&gt;-0.09 0 1.362322 0 0.436332313 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 60 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 61 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 62 | &lt;size&gt;0.12 0.26 0.12&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 63 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 64 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 65 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 66 | &lt;ambient&gt;0.95 0.48 0.12 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 67 | &lt;diffuse&gt;0.95 0.48 0.12 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 68 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 69 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 70 | &lt;collision name="camera_housing_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 71 | &lt;pose&gt;-0.09 0 1.362322 0 0.436332313 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 72 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 73 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 74 | &lt;size&gt;0.12 0.26 0.12&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 75 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 76 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 77 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 78 | &lt;visual name="front_plate"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 79 | &lt;pose&gt;0.212 0 0.19 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 80 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 81 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 82 | &lt;size&gt;0.012 0.22 0.08&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 83 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 84 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 85 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 86 | &lt;ambient&gt;0.93 0.86 0.60 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 87 | &lt;diffuse&gt;0.93 0.86 0.60 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 88 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 89 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 90 | &lt;visual name="front_castor"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 91 | &lt;pose&gt;0.17 0 0.037 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 92 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 93 | &lt;sphere&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 94 | &lt;radius&gt;0.037&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 95 | &lt;/sphere&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 96 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 97 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 98 | &lt;ambient&gt;0.21 0.22 0.24 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 99 | &lt;diffuse&gt;0.21 0.22 0.24 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 100 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 101 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 102 | &lt;collision name="front_castor_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 103 | &lt;pose&gt;0.17 0 0.037 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 104 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 105 | &lt;sphere&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 106 | &lt;radius&gt;0.037&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 107 | &lt;/sphere&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 108 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 109 | &lt;surface&gt; | Markup element | Defines or closes the surface element. | Parsed by the owning manifest, model or markup loader. | surface |
| 110 | &lt;friction&gt; | Markup element | Defines or closes the friction element. | Parsed by the owning manifest, model or markup loader. | friction |
| 111 | &lt;ode&gt; | Markup element | Defines or closes the ode element. | Parsed by the owning manifest, model or markup loader. | ode |
| 112 | &lt;mu&gt;0.005&lt;/mu&gt; | Markup element | Defines or closes the mu element. | Parsed by the owning manifest, model or markup loader. | mu |
| 113 | &lt;mu2&gt;0.005&lt;/mu2&gt; | Markup element | Defines or closes the mu2 element. | Parsed by the owning manifest, model or markup loader. | mu2 |
| 114 | &lt;/ode&gt; | Markup element | Defines or closes the ode element. | Parsed by the owning manifest, model or markup loader. | ode |
| 115 | &lt;/friction&gt; | Markup element | Defines or closes the friction element. | Parsed by the owning manifest, model or markup loader. | friction |
| 116 | &lt;/surface&gt; | Markup element | Defines or closes the surface element. | Parsed by the owning manifest, model or markup loader. | surface |
| 117 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 118 | &lt;visual name="rear_castor"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 119 | &lt;pose&gt;-0.17 0 0.037 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 120 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 121 | &lt;sphere&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 122 | &lt;radius&gt;0.037&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 123 | &lt;/sphere&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 124 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 125 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 126 | &lt;ambient&gt;0.21 0.22 0.24 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 127 | &lt;diffuse&gt;0.21 0.22 0.24 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 128 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 129 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 130 | &lt;collision name="rear_castor_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 131 | &lt;pose&gt;-0.17 0 0.037 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 132 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 133 | &lt;sphere&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 134 | &lt;radius&gt;0.037&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 135 | &lt;/sphere&gt; | Markup element | Defines or closes the sphere element. | Parsed by the owning manifest, model or markup loader. | sphere |
| 136 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 137 | &lt;surface&gt; | Markup element | Defines or closes the surface element. | Parsed by the owning manifest, model or markup loader. | surface |
| 138 | &lt;friction&gt; | Markup element | Defines or closes the friction element. | Parsed by the owning manifest, model or markup loader. | friction |
| 139 | &lt;ode&gt; | Markup element | Defines or closes the ode element. | Parsed by the owning manifest, model or markup loader. | ode |
| 140 | &lt;mu&gt;0.005&lt;/mu&gt; | Markup element | Defines or closes the mu element. | Parsed by the owning manifest, model or markup loader. | mu |
| 141 | &lt;mu2&gt;0.005&lt;/mu2&gt; | Markup element | Defines or closes the mu2 element. | Parsed by the owning manifest, model or markup loader. | mu2 |
| 142 | &lt;/ode&gt; | Markup element | Defines or closes the ode element. | Parsed by the owning manifest, model or markup loader. | ode |
| 143 | &lt;/friction&gt; | Markup element | Defines or closes the friction element. | Parsed by the owning manifest, model or markup loader. | friction |
| 144 | &lt;/surface&gt; | Markup element | Defines or closes the surface element. | Parsed by the owning manifest, model or markup loader. | surface |
| 145 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 146 | &lt;sensor name="base_imu" type="imu"&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 147 | &lt;always_on&gt;true&lt;/always_on&gt; | Markup element | Defines or closes the always_on element. | Parsed by the owning manifest, model or markup loader. | always_on |
| 148 | &lt;update_rate&gt;50&lt;/update_rate&gt; | Markup element | Defines or closes the update_rate element. | Parsed by the owning manifest, model or markup loader. | update_rate |
| 149 | &lt;topic&gt;/booster_corridor/imu&lt;/topic&gt; | Markup element | Defines or closes the topic element. | Parsed by the owning manifest, model or markup loader. | topic |
| 150 | &lt;frame_id&gt;base_footprint&lt;/frame_id&gt; | Markup element | Defines or closes the frame_id element. | Parsed by the owning manifest, model or markup loader. | frame_id |
| 151 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 152 | &lt;sensor name="head_rgbd" type="rgbd_camera"&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 153 | &lt;pose&gt;0 0 1.362322 0 0.436332313 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 154 | &lt;always_on&gt;true&lt;/always_on&gt; | Markup element | Defines or closes the always_on element. | Parsed by the owning manifest, model or markup loader. | always_on |
| 155 | &lt;update_rate&gt;12&lt;/update_rate&gt; | Markup element | Defines or closes the update_rate element. | Parsed by the owning manifest, model or markup loader. | update_rate |
| 156 | &lt;topic&gt;/booster_rgbd&lt;/topic&gt; | Markup element | Defines or closes the topic element. | Parsed by the owning manifest, model or markup loader. | topic |
| 157 | &lt;frame_id&gt;camera_optical_frame&lt;/frame_id&gt; | Markup element | Defines or closes the frame_id element. | Parsed by the owning manifest, model or markup loader. | frame_id |
| 158 | &lt;camera&gt; | Markup element | Defines or closes the camera element. | Parsed by the owning manifest, model or markup loader. | camera |
| 159 | &lt;horizontal_fov&gt;1.52&lt;/horizontal_fov&gt; | Markup element | Defines or closes the horizontal_fov element. | Parsed by the owning manifest, model or markup loader. | horizontal_fov |
| 160 | &lt;image&gt; | Markup element | Defines or closes the image element. | Parsed by the owning manifest, model or markup loader. | image |
| 161 | &lt;width&gt;640&lt;/width&gt; | Markup element | Defines or closes the width element. | Parsed by the owning manifest, model or markup loader. | width |
| 162 | &lt;height&gt;480&lt;/height&gt; | Markup element | Defines or closes the height element. | Parsed by the owning manifest, model or markup loader. | height |
| 163 | &lt;format&gt;R8G8B8&lt;/format&gt; | Markup element | Defines or closes the format element. | Parsed by the owning manifest, model or markup loader. | format |
| 164 | &lt;/image&gt; | Markup element | Defines or closes the image element. | Parsed by the owning manifest, model or markup loader. | image |
| 165 | &lt;clip&gt; | Markup element | Defines or closes the clip element. | Parsed by the owning manifest, model or markup loader. | clip |
| 166 | &lt;near&gt;0.12&lt;/near&gt; | Markup element | Defines or closes the near element. | Parsed by the owning manifest, model or markup loader. | near |
| 167 | &lt;far&gt;8.0&lt;/far&gt; | Markup element | Defines or closes the far element. | Parsed by the owning manifest, model or markup loader. | far |
| 168 | &lt;/clip&gt; | Markup element | Defines or closes the clip element. | Parsed by the owning manifest, model or markup loader. | clip |
| 169 | &lt;/camera&gt; | Markup element | Defines or closes the camera element. | Parsed by the owning manifest, model or markup loader. | camera |
| 170 | &lt;/sensor&gt; | Markup element | Defines or closes the sensor element. | Parsed by the owning manifest, model or markup loader. | sensor |
| 171 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 172 | &lt;link name="left_wheel_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 173 | &lt;pose&gt;0 0.1775 0.105 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 174 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 175 | &lt;mass&gt;0.32&lt;/mass&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 176 | &lt;inertia&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 177 | &lt;ixx&gt;0.001&lt;/ixx&gt; | Markup element | Defines or closes the ixx element. | Parsed by the owning manifest, model or markup loader. | ixx |
| 178 | &lt;iyy&gt;0.0018&lt;/iyy&gt; | Markup element | Defines or closes the iyy element. | Parsed by the owning manifest, model or markup loader. | iyy |
| 179 | &lt;izz&gt;0.001&lt;/izz&gt; | Markup element | Defines or closes the izz element. | Parsed by the owning manifest, model or markup loader. | izz |
| 180 | &lt;ixy&gt;0&lt;/ixy&gt; | Markup element | Defines or closes the ixy element. | Parsed by the owning manifest, model or markup loader. | ixy |
| 181 | &lt;iyz&gt;0&lt;/iyz&gt; | Markup element | Defines or closes the iyz element. | Parsed by the owning manifest, model or markup loader. | iyz |
| 182 | &lt;ixz&gt;0&lt;/ixz&gt; | Markup element | Defines or closes the ixz element. | Parsed by the owning manifest, model or markup loader. | ixz |
| 183 | &lt;/inertia&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 184 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 185 | &lt;visual name="tire"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 186 | &lt;pose&gt;0 0 0 1.57079632679 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 187 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 188 | &lt;cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 189 | &lt;radius&gt;0.105&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 190 | &lt;length&gt;0.045&lt;/length&gt; | Markup element | Defines or closes the length element. | Parsed by the owning manifest, model or markup loader. | length |
| 191 | &lt;/cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 192 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 193 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 194 | &lt;ambient&gt;0.08 0.09 0.10 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 195 | &lt;diffuse&gt;0.08 0.09 0.10 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 196 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 197 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 198 | &lt;collision name="tire_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 199 | &lt;pose&gt;0 0 0 1.57079632679 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 200 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 201 | &lt;cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 202 | &lt;radius&gt;0.105&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 203 | &lt;length&gt;0.045&lt;/length&gt; | Markup element | Defines or closes the length element. | Parsed by the owning manifest, model or markup loader. | length |
| 204 | &lt;/cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 205 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 206 | &lt;surface&gt; | Markup element | Defines or closes the surface element. | Parsed by the owning manifest, model or markup loader. | surface |
| 207 | &lt;friction&gt; | Markup element | Defines or closes the friction element. | Parsed by the owning manifest, model or markup loader. | friction |
| 208 | &lt;ode&gt; | Markup element | Defines or closes the ode element. | Parsed by the owning manifest, model or markup loader. | ode |
| 209 | &lt;mu&gt;1.4&lt;/mu&gt; | Markup element | Defines or closes the mu element. | Parsed by the owning manifest, model or markup loader. | mu |
| 210 | &lt;mu2&gt;1.4&lt;/mu2&gt; | Markup element | Defines or closes the mu2 element. | Parsed by the owning manifest, model or markup loader. | mu2 |
| 211 | &lt;/ode&gt; | Markup element | Defines or closes the ode element. | Parsed by the owning manifest, model or markup loader. | ode |
| 212 | &lt;/friction&gt; | Markup element | Defines or closes the friction element. | Parsed by the owning manifest, model or markup loader. | friction |
| 213 | &lt;/surface&gt; | Markup element | Defines or closes the surface element. | Parsed by the owning manifest, model or markup loader. | surface |
| 214 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 215 | &lt;visual name="hub"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 216 | &lt;pose&gt;0 0 0 1.57079632679 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 217 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 218 | &lt;cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 219 | &lt;radius&gt;0.045&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 220 | &lt;length&gt;0.048&lt;/length&gt; | Markup element | Defines or closes the length element. | Parsed by the owning manifest, model or markup loader. | length |
| 221 | &lt;/cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 222 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 223 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 224 | &lt;ambient&gt;0.76 0.76 0.78 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 225 | &lt;diffuse&gt;0.76 0.76 0.78 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 226 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 227 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 228 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 229 | &lt;joint name="left_wheel_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 230 | &lt;parent&gt;base_link&lt;/parent&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 231 | &lt;child&gt;left_wheel_link&lt;/child&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 232 | &lt;axis&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 233 | &lt;xyz&gt;0 1 0&lt;/xyz&gt; | Markup element | Defines or closes the xyz element. | Parsed by the owning manifest, model or markup loader. | xyz |
| 234 | &lt;/axis&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 235 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 236 | &lt;link name="right_wheel_link"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 237 | &lt;pose&gt;0 -0.1775 0.105 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 238 | &lt;inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 239 | &lt;mass&gt;0.32&lt;/mass&gt; | Markup element | Defines or closes the mass element. | Parsed by the owning manifest, model or markup loader. | mass |
| 240 | &lt;inertia&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 241 | &lt;ixx&gt;0.001&lt;/ixx&gt; | Markup element | Defines or closes the ixx element. | Parsed by the owning manifest, model or markup loader. | ixx |
| 242 | &lt;iyy&gt;0.0018&lt;/iyy&gt; | Markup element | Defines or closes the iyy element. | Parsed by the owning manifest, model or markup loader. | iyy |
| 243 | &lt;izz&gt;0.001&lt;/izz&gt; | Markup element | Defines or closes the izz element. | Parsed by the owning manifest, model or markup loader. | izz |
| 244 | &lt;ixy&gt;0&lt;/ixy&gt; | Markup element | Defines or closes the ixy element. | Parsed by the owning manifest, model or markup loader. | ixy |
| 245 | &lt;iyz&gt;0&lt;/iyz&gt; | Markup element | Defines or closes the iyz element. | Parsed by the owning manifest, model or markup loader. | iyz |
| 246 | &lt;ixz&gt;0&lt;/ixz&gt; | Markup element | Defines or closes the ixz element. | Parsed by the owning manifest, model or markup loader. | ixz |
| 247 | &lt;/inertia&gt; | Markup element | Defines or closes the inertia element. | Parsed by the owning manifest, model or markup loader. | inertia |
| 248 | &lt;/inertial&gt; | Markup element | Defines or closes the inertial element. | Parsed by the owning manifest, model or markup loader. | inertial |
| 249 | &lt;visual name="tire"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 250 | &lt;pose&gt;0 0 0 1.57079632679 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 251 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 252 | &lt;cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 253 | &lt;radius&gt;0.105&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 254 | &lt;length&gt;0.045&lt;/length&gt; | Markup element | Defines or closes the length element. | Parsed by the owning manifest, model or markup loader. | length |
| 255 | &lt;/cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 256 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 257 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 258 | &lt;ambient&gt;0.08 0.09 0.10 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 259 | &lt;diffuse&gt;0.08 0.09 0.10 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 260 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 261 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 262 | &lt;collision name="tire_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 263 | &lt;pose&gt;0 0 0 1.57079632679 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 264 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 265 | &lt;cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 266 | &lt;radius&gt;0.105&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 267 | &lt;length&gt;0.045&lt;/length&gt; | Markup element | Defines or closes the length element. | Parsed by the owning manifest, model or markup loader. | length |
| 268 | &lt;/cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 269 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 270 | &lt;surface&gt; | Markup element | Defines or closes the surface element. | Parsed by the owning manifest, model or markup loader. | surface |
| 271 | &lt;friction&gt; | Markup element | Defines or closes the friction element. | Parsed by the owning manifest, model or markup loader. | friction |
| 272 | &lt;ode&gt; | Markup element | Defines or closes the ode element. | Parsed by the owning manifest, model or markup loader. | ode |
| 273 | &lt;mu&gt;1.4&lt;/mu&gt; | Markup element | Defines or closes the mu element. | Parsed by the owning manifest, model or markup loader. | mu |
| 274 | &lt;mu2&gt;1.4&lt;/mu2&gt; | Markup element | Defines or closes the mu2 element. | Parsed by the owning manifest, model or markup loader. | mu2 |
| 275 | &lt;/ode&gt; | Markup element | Defines or closes the ode element. | Parsed by the owning manifest, model or markup loader. | ode |
| 276 | &lt;/friction&gt; | Markup element | Defines or closes the friction element. | Parsed by the owning manifest, model or markup loader. | friction |
| 277 | &lt;/surface&gt; | Markup element | Defines or closes the surface element. | Parsed by the owning manifest, model or markup loader. | surface |
| 278 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 279 | &lt;visual name="hub"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 280 | &lt;pose&gt;0 0 0 1.57079632679 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 281 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 282 | &lt;cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 283 | &lt;radius&gt;0.045&lt;/radius&gt; | Markup element | Defines or closes the radius element. | Parsed by the owning manifest, model or markup loader. | radius |
| 284 | &lt;length&gt;0.048&lt;/length&gt; | Markup element | Defines or closes the length element. | Parsed by the owning manifest, model or markup loader. | length |
| 285 | &lt;/cylinder&gt; | Markup element | Defines or closes the cylinder element. | Parsed by the owning manifest, model or markup loader. | cylinder |
| 286 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 287 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 288 | &lt;ambient&gt;0.76 0.76 0.78 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 289 | &lt;diffuse&gt;0.76 0.76 0.78 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 290 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 291 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 292 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 293 | &lt;joint name="right_wheel_joint" type="revolute"&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 294 | &lt;parent&gt;base_link&lt;/parent&gt; | Markup element | Defines or closes the parent element. | Parsed by the owning manifest, model or markup loader. | parent |
| 295 | &lt;child&gt;right_wheel_link&lt;/child&gt; | Markup element | Defines or closes the child element. | Parsed by the owning manifest, model or markup loader. | child |
| 296 | &lt;axis&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 297 | &lt;xyz&gt;0 1 0&lt;/xyz&gt; | Markup element | Defines or closes the xyz element. | Parsed by the owning manifest, model or markup loader. | xyz |
| 298 | &lt;/axis&gt; | Markup element | Defines or closes the axis element. | Parsed by the owning manifest, model or markup loader. | axis |
| 299 | &lt;/joint&gt; | Markup element | Defines or closes the joint element. | Parsed by the owning manifest, model or markup loader. | joint |
| 300 | &lt;plugin filename="gz-sim-diff-drive-system" name="gz::sim::systems::DiffDrive"&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 301 | &lt;left_joint&gt;left_wheel_joint&lt;/left_joint&gt; | Markup element | Defines or closes the left_joint element. | Parsed by the owning manifest, model or markup loader. | left_joint |
| 302 | &lt;right_joint&gt;right_wheel_joint&lt;/right_joint&gt; | Markup element | Defines or closes the right_joint element. | Parsed by the owning manifest, model or markup loader. | right_joint |
| 303 | &lt;wheel_separation&gt;0.355&lt;/wheel_separation&gt; | Markup element | Defines or closes the wheel_separation element. | Parsed by the owning manifest, model or markup loader. | wheel_separation |
| 304 | &lt;wheel_radius&gt;0.105&lt;/wheel_radius&gt; | Markup element | Defines or closes the wheel_radius element. | Parsed by the owning manifest, model or markup loader. | wheel_radius |
| 305 | &lt;topic&gt;/booster_corridor/cmd_vel&lt;/topic&gt; | Markup element | Defines or closes the topic element. | Parsed by the owning manifest, model or markup loader. | topic |
| 306 | &lt;odom_topic&gt;/booster_corridor/wheel_odom&lt;/odom_topic&gt; | Markup element | Defines or closes the odom_topic element. | Parsed by the owning manifest, model or markup loader. | odom_topic |
| 307 | &lt;tf_topic&gt;/booster_corridor/wheel_tf&lt;/tf_topic&gt; | Markup element | Defines or closes the tf_topic element. | Parsed by the owning manifest, model or markup loader. | tf_topic |
| 308 | &lt;odom_publish_frequency&gt;20&lt;/odom_publish_frequency&gt; | Markup element | Defines or closes the odom_publish_frequency element. | Parsed by the owning manifest, model or markup loader. | odom_publish_frequency |
| 309 | &lt;frame_id&gt;wheel_odom&lt;/frame_id&gt; | Markup element | Defines or closes the frame_id element. | Parsed by the owning manifest, model or markup loader. | frame_id |
| 310 | &lt;child_frame_id&gt;base_footprint&lt;/child_frame_id&gt; | Markup element | Defines or closes the child_frame_id element. | Parsed by the owning manifest, model or markup loader. | child_frame_id |
| 311 | &lt;max_linear_acceleration&gt;1.25&lt;/max_linear_acceleration&gt; | Markup element | Defines or closes the max_linear_acceleration element. | Parsed by the owning manifest, model or markup loader. | max_linear_acceleration |
| 312 | &lt;max_angular_acceleration&gt;2.0&lt;/max_angular_acceleration&gt; | Markup element | Defines or closes the max_angular_acceleration element. | Parsed by the owning manifest, model or markup loader. | max_angular_acceleration |
| 313 | &lt;/plugin&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 314 | &lt;plugin filename="gz-sim-pose-publisher-system" name="gz::sim::systems::PosePublisher"&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 315 | &lt;publish_model_pose&gt;true&lt;/publish_model_pose&gt; | Markup element | Defines or closes the publish_model_pose element. | Parsed by the owning manifest, model or markup loader. | publish_model_pose |
| 316 | &lt;publish_link_pose&gt;false&lt;/publish_link_pose&gt; | Markup element | Defines or closes the publish_link_pose element. | Parsed by the owning manifest, model or markup loader. | publish_link_pose |
| 317 | &lt;use_pose_vector_msg&gt;true&lt;/use_pose_vector_msg&gt; | Markup element | Defines or closes the use_pose_vector_msg element. | Parsed by the owning manifest, model or markup loader. | use_pose_vector_msg |
| 318 | &lt;update_frequency&gt;20&lt;/update_frequency&gt; | Markup element | Defines or closes the update_frequency element. | Parsed by the owning manifest, model or markup loader. | update_frequency |
| 319 | &lt;topic&gt;/booster_rgbd/ground_truth&lt;/topic&gt; | Markup element | Defines or closes the topic element. | Parsed by the owning manifest, model or markup loader. | topic |
| 320 | &lt;/plugin&gt; | Markup element | Defines or closes the plugin element. | Parsed by the owning manifest, model or markup loader. | plugin |
| 321 | &lt;/model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 322 | &lt;/sdf&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |

<a id="f-8bbd878b6694ec"></a>

#### 10.189 Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_desk/model.config

- Package and format booster_t2_slam · xml · mode depends on caller. 6 lines.
- Role model — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <model>
    3    <name>Corridor desk</name>
    4    <version>1.0</version>
    5    <sdf version="1.12">model.sdf</sdf>
    6  </model>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 3 | &lt;name&gt;Corridor desk&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 4 | &lt;version&gt;1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 5 | &lt;sdf version="1.12"&gt;model.sdf&lt;/sdf&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |
| 6 | &lt;/model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |

<a id="f-ef9d58315d2a66"></a>

#### 10.190 Booster_T2/ros2_ws/src/booster_t2_slam/models/corridor_desk/model.sdf

- Package and format booster_t2_slam · xml · mode depends on caller. 148 lines.
- Role model — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <sdf version="1.12">
    3    <model name="corridor_desk">
    4      <static>true</static>
    5      <link name="desk">
    6        <visual name="top">
    7          <pose>0 0 0.76 0 0 0</pose>
    8          <geometry>
    9            <box>
   10              <size>1.1 0.48 0.09</size>
   11            </box>
   12          </geometry>
   13          <material>
   14            <ambient>0.62 0.41 0.24 1</ambient>
   15            <diffuse>0.62 0.41 0.24 1</diffuse>
   16          </material>
   17        </visual>
   18        <collision name="top_collision">
   19          <pose>0 0 0.76 0 0 0</pose>
   20          <geometry>
   21            <box>
   22              <size>1.1 0.48 0.09</size>
   23            </box>
   24          </geometry>
   25        </collision>
   26        <visual name="leg_00">
   27          <pose>-0.44 -0.17 0.38 0 0 0</pose>
   28          <geometry>
   29            <box>
   30              <size>0.08 0.08 0.76</size>
   31            </box>
   32          </geometry>
   33          <material>
   34            <ambient>0.21 0.26 0.30 1</ambient>
   35            <diffuse>0.21 0.26 0.30 1</diffuse>
   36          </material>
   37        </visual>
   38        <collision name="leg_00_collision">
   39          <pose>-0.44 -0.17 0.38 0 0 0</pose>
   40          <geometry>
   41            <box>
   42              <size>0.08 0.08 0.76</size>
   43            </box>
   44          </geometry>
   45        </collision>
   46        <visual name="leg_01">
   47          <pose>-0.44 0.17 0.38 0 0 0</pose>
   48          <geometry>
   49            <box>
   50              <size>0.08 0.08 0.76</size>
   51            </box>
   52          </geometry>
   53          <material>
   54            <ambient>0.21 0.26 0.30 1</ambient>
   55            <diffuse>0.21 0.26 0.30 1</diffuse>
   56          </material>
   57        </visual>
   58        <collision name="leg_01_collision">
   59          <pose>-0.44 0.17 0.38 0 0 0</pose>
   60          <geometry>
   61            <box>
   62              <size>0.08 0.08 0.76</size>
   63            </box>
   64          </geometry>
   65        </collision>
   66        <visual name="leg_10">
   67          <pose>0.44 -0.17 0.38 0 0 0</pose>
   68          <geometry>
   69            <box>
   70              <size>0.08 0.08 0.76</size>
   71            </box>
   72          </geometry>
   73          <material>
   74            <ambient>0.21 0.26 0.30 1</ambient>
   75            <diffuse>0.21 0.26 0.30 1</diffuse>
   76          </material>
   77        </visual>
   78        <collision name="leg_10_collision">
   79          <pose>0.44 -0.17 0.38 0 0 0</pose>
   80          <geometry>
   81            <box>
   82              <size>0.08 0.08 0.76</size>
   83            </box>
   84          </geometry>
   85        </collision>
   86        <visual name="leg_11">
   87          <pose>0.44 0.17 0.38 0 0 0</pose>
   88          <geometry>
   89            <box>
   90              <size>0.08 0.08 0.76</size>
   91            </box>
   92          </geometry>
   93          <material>
   94            <ambient>0.21 0.26 0.30 1</ambient>
   95            <diffuse>0.21 0.26 0.30 1</diffuse>
   96          </material>
   97        </visual>
   98        <collision name="leg_11_collision">
   99          <pose>0.44 0.17 0.38 0 0 0</pose>
  100          <geometry>
  101            <box>
  102              <size>0.08 0.08 0.76</size>
  103            </box>
  104          </geometry>
  105        </collision>
  106        <visual name="file_box">
  107          <pose>0.26 0.04 0.89 0 0 0.17</pose>
  108          <geometry>
  109            <box>
  110              <size>0.27 0.19 0.20</size>
  111            </box>
  112          </geometry>
  113          <material>
  114            <ambient>0.22 0.48 0.52 1</ambient>
  115            <diffuse>0.22 0.48 0.52 1</diffuse>
  116          </material>
  117        </visual>
  118        <collision name="file_box_collision">
  119          <pose>0.26 0.04 0.89 0 0 0.17</pose>
  120          <geometry>
  121            <box>
  122              <size>0.27 0.19 0.20</size>
  123            </box>
  124          </geometry>
  125        </collision>
  126        <visual name="books">
  127          <pose>-0.27 0.09 0.84 0 0 -0.3</pose>
  128          <geometry>
  129            <box>
  130              <size>0.24 0.17 0.10</size>
  131            </box>
  132          </geometry>
  133          <material>
  134            <ambient>0.64 0.25 0.18 1</ambient>
  135            <diffuse>0.64 0.25 0.18 1</diffuse>
  136          </material>
  137        </visual>
  138        <collision name="books_collision">
  139          <pose>-0.27 0.09 0.84 0 0 -0.3</pose>
  140          <geometry>
  141            <box>
  142              <size>0.24 0.17 0.10</size>
  143            </box>
  144          </geometry>
  145        </collision>
  146      </link>
  147    </model>
  148  </sdf>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;sdf version="1.12"&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |
| 3 | &lt;model name="corridor_desk"&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 4 | &lt;static&gt;true&lt;/static&gt; | Markup element | Defines or closes the static element. | Parsed by the owning manifest, model or markup loader. | static |
| 5 | &lt;link name="desk"&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 6 | &lt;visual name="top"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 7 | &lt;pose&gt;0 0 0.76 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 8 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 9 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 10 | &lt;size&gt;1.1 0.48 0.09&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 11 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 12 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 13 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 14 | &lt;ambient&gt;0.62 0.41 0.24 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 15 | &lt;diffuse&gt;0.62 0.41 0.24 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 16 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 17 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 18 | &lt;collision name="top_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 19 | &lt;pose&gt;0 0 0.76 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 20 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 21 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 22 | &lt;size&gt;1.1 0.48 0.09&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 23 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 24 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 25 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 26 | &lt;visual name="leg_00"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 27 | &lt;pose&gt;-0.44 -0.17 0.38 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 28 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 29 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 30 | &lt;size&gt;0.08 0.08 0.76&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 31 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 32 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 33 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 34 | &lt;ambient&gt;0.21 0.26 0.30 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 35 | &lt;diffuse&gt;0.21 0.26 0.30 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 36 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 37 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 38 | &lt;collision name="leg_00_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 39 | &lt;pose&gt;-0.44 -0.17 0.38 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 40 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 41 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 42 | &lt;size&gt;0.08 0.08 0.76&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 43 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 44 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 45 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 46 | &lt;visual name="leg_01"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 47 | &lt;pose&gt;-0.44 0.17 0.38 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 48 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 49 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 50 | &lt;size&gt;0.08 0.08 0.76&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 51 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 52 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 53 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 54 | &lt;ambient&gt;0.21 0.26 0.30 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 55 | &lt;diffuse&gt;0.21 0.26 0.30 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 56 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 57 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 58 | &lt;collision name="leg_01_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 59 | &lt;pose&gt;-0.44 0.17 0.38 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 60 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 61 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 62 | &lt;size&gt;0.08 0.08 0.76&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 63 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 64 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 65 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 66 | &lt;visual name="leg_10"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 67 | &lt;pose&gt;0.44 -0.17 0.38 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 68 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 69 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 70 | &lt;size&gt;0.08 0.08 0.76&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 71 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 72 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 73 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 74 | &lt;ambient&gt;0.21 0.26 0.30 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 75 | &lt;diffuse&gt;0.21 0.26 0.30 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 76 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 77 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 78 | &lt;collision name="leg_10_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 79 | &lt;pose&gt;0.44 -0.17 0.38 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 80 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 81 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 82 | &lt;size&gt;0.08 0.08 0.76&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 83 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 84 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 85 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 86 | &lt;visual name="leg_11"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 87 | &lt;pose&gt;0.44 0.17 0.38 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 88 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 89 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 90 | &lt;size&gt;0.08 0.08 0.76&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 91 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 92 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 93 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 94 | &lt;ambient&gt;0.21 0.26 0.30 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 95 | &lt;diffuse&gt;0.21 0.26 0.30 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 96 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 97 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 98 | &lt;collision name="leg_11_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 99 | &lt;pose&gt;0.44 0.17 0.38 0 0 0&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 100 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 101 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 102 | &lt;size&gt;0.08 0.08 0.76&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 103 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 104 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 105 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 106 | &lt;visual name="file_box"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 107 | &lt;pose&gt;0.26 0.04 0.89 0 0 0.17&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 108 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 109 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 110 | &lt;size&gt;0.27 0.19 0.20&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 111 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 112 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 113 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 114 | &lt;ambient&gt;0.22 0.48 0.52 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 115 | &lt;diffuse&gt;0.22 0.48 0.52 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 116 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 117 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 118 | &lt;collision name="file_box_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 119 | &lt;pose&gt;0.26 0.04 0.89 0 0 0.17&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 120 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 121 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 122 | &lt;size&gt;0.27 0.19 0.20&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 123 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 124 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 125 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 126 | &lt;visual name="books"&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 127 | &lt;pose&gt;-0.27 0.09 0.84 0 0 -0.3&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 128 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 129 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 130 | &lt;size&gt;0.24 0.17 0.10&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 131 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 132 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 133 | &lt;material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 134 | &lt;ambient&gt;0.64 0.25 0.18 1&lt;/ambient&gt; | Markup element | Defines or closes the ambient element. | Parsed by the owning manifest, model or markup loader. | ambient |
| 135 | &lt;diffuse&gt;0.64 0.25 0.18 1&lt;/diffuse&gt; | Markup element | Defines or closes the diffuse element. | Parsed by the owning manifest, model or markup loader. | diffuse |
| 136 | &lt;/material&gt; | Markup element | Defines or closes the material element. | Parsed by the owning manifest, model or markup loader. | material |
| 137 | &lt;/visual&gt; | Markup element | Defines or closes the visual element. | Parsed by the owning manifest, model or markup loader. | visual |
| 138 | &lt;collision name="books_collision"&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 139 | &lt;pose&gt;-0.27 0.09 0.84 0 0 -0.3&lt;/pose&gt; | Markup element | Defines or closes the pose element. | Parsed by the owning manifest, model or markup loader. | pose |
| 140 | &lt;geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 141 | &lt;box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 142 | &lt;size&gt;0.24 0.17 0.10&lt;/size&gt; | Markup element | Defines or closes the size element. | Parsed by the owning manifest, model or markup loader. | size |
| 143 | &lt;/box&gt; | Markup element | Defines or closes the box element. | Parsed by the owning manifest, model or markup loader. | box |
| 144 | &lt;/geometry&gt; | Markup element | Defines or closes the geometry element. | Parsed by the owning manifest, model or markup loader. | geometry |
| 145 | &lt;/collision&gt; | Markup element | Defines or closes the collision element. | Parsed by the owning manifest, model or markup loader. | collision |
| 146 | &lt;/link&gt; | Markup element | Defines or closes the link element. | Parsed by the owning manifest, model or markup loader. | link |
| 147 | &lt;/model&gt; | Markup element | Defines or closes the model element. | Parsed by the owning manifest, model or markup loader. | model |
| 148 | &lt;/sdf&gt; | Markup element | Defines or closes the sdf element. | Parsed by the owning manifest, model or markup loader. | sdf |

<a id="f-1ba25e96bb5474"></a>

#### 10.191 Booster_T2/ros2_ws/src/booster_t2_slam/package.xml

- Package and format booster_t2_slam · xml · mode depends on caller. 58 lines.
- Role ROS package metadata and dependency declaration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <package format="3">
    3    <name>booster_t2_slam</name>
    4    <version>0.1.0</version>
    5    <description>Booster T2 RGB-D Visual SLAM</description>
    6    <maintainer email="robot-development-team@example.com">
    7      Robot Development Team
    8    </maintainer>
    9    <license>Apache-2.0</license>
   10  
   11    <buildtool_depend>ament_python</buildtool_depend>
   12  
   13    <exec_depend>rclpy</exec_depend>
   14    <exec_depend>launch</exec_depend>
   15    <exec_depend>launch_ros</exec_depend>
   16    <exec_depend>ament_index_python</exec_depend>
   17  
   18    <exec_depend>sensor_msgs</exec_depend>
   19    <exec_depend>sensor_msgs_py</exec_depend>
   20    <exec_depend>std_msgs</exec_depend>
   21    <exec_depend>std_srvs</exec_depend>
   22    <exec_depend>geometry_msgs</exec_depend>
   23    <exec_depend>nav_msgs</exec_depend>
   24    <exec_depend>tf2_ros</exec_depend>
   25    <exec_depend>robot_state_publisher</exec_depend>
   26    <exec_depend>python3-yaml</exec_depend>
   27    <exec_depend>python3-tk</exec_depend>
   28  
   29    <exec_depend>rtabmap_msgs</exec_depend>
   30    <exec_depend>rtabmap_sync</exec_depend>
   31    <exec_depend>rtabmap_odom</exec_depend>
   32    <exec_depend>rtabmap_slam</exec_depend>
   33    <exec_depend>rtabmap_launch</exec_depend>
   34    <exec_depend>rtabmap_util</exec_depend>
   35    <exec_depend>rtabmap_viz</exec_depend>
   36    <exec_depend>rviz2</exec_depend>
   37  
   38    <exec_depend>cv_bridge</exec_depend>
   39    <exec_depend>python3-opencv</exec_depend>
   40    <exec_depend>python3-numpy</exec_depend>
   41    <exec_depend>python3-scipy</exec_depend>
   42  
   43    <exec_depend>ros_gz_bridge</exec_depend>
   44    <exec_depend>ros_gz_interfaces</exec_depend>
   45    <exec_depend>ros_gz_sim</exec_depend>
   46    <exec_depend>rosgraph_msgs</exec_depend>
   47    <exec_depend>tf2_msgs</exec_depend>
   48  
   49    <exec_depend>action_msgs</exec_depend>
   50    <exec_depend>nav2_msgs</exec_depend>
   51    <exec_depend>nav2_planner</exec_depend>
   52    <exec_depend>nav2_navfn_planner</exec_depend>
   53    <exec_depend>nav2_lifecycle_manager</exec_depend>
   54  
   55    <export>
   56      <build_type>ament_python</build_type>
   57    </export>
   58  </package>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;package format="3"&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |
| 3 | &lt;name&gt;booster_t2_slam&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 4 | &lt;version&gt;0.1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 5 | &lt;description&gt;Booster T2 RGB-D Visual SLAM&lt;/description&gt; | Markup element | Defines or closes the description element. | Parsed by the owning manifest, model or markup loader. | description |
| 6 | &lt;maintainer email="robot-development-team@example.com"&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 7 | Robot Development Team | Statement / continuation | Contributes Robot Development Team to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | &lt;/maintainer&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 9 | &lt;license&gt;Apache-2.0&lt;/license&gt; | Markup element | Defines or closes the license element. | Parsed by the owning manifest, model or markup loader. | license |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | &lt;buildtool_depend&gt;ament_python&lt;/buildtool_depend&gt; | Markup element | Defines or closes the buildtool_depend element. | Parsed by the owning manifest, model or markup loader. | buildtool_depend |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | &lt;exec_depend&gt;rclpy&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 14 | &lt;exec_depend&gt;launch&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 15 | &lt;exec_depend&gt;launch_ros&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 16 | &lt;exec_depend&gt;ament_index_python&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;exec_depend&gt;sensor_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 19 | &lt;exec_depend&gt;sensor_msgs_py&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 20 | &lt;exec_depend&gt;std_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 21 | &lt;exec_depend&gt;std_srvs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 22 | &lt;exec_depend&gt;geometry_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 23 | &lt;exec_depend&gt;nav_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 24 | &lt;exec_depend&gt;tf2_ros&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 25 | &lt;exec_depend&gt;robot_state_publisher&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 26 | &lt;exec_depend&gt;python3-yaml&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 27 | &lt;exec_depend&gt;python3-tk&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | &lt;exec_depend&gt;rtabmap_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 30 | &lt;exec_depend&gt;rtabmap_sync&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 31 | &lt;exec_depend&gt;rtabmap_odom&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 32 | &lt;exec_depend&gt;rtabmap_slam&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 33 | &lt;exec_depend&gt;rtabmap_launch&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 34 | &lt;exec_depend&gt;rtabmap_util&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 35 | &lt;exec_depend&gt;rtabmap_viz&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 36 | &lt;exec_depend&gt;rviz2&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;exec_depend&gt;cv_bridge&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 39 | &lt;exec_depend&gt;python3-opencv&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 40 | &lt;exec_depend&gt;python3-numpy&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 41 | &lt;exec_depend&gt;python3-scipy&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | &lt;exec_depend&gt;ros_gz_bridge&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 44 | &lt;exec_depend&gt;ros_gz_interfaces&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 45 | &lt;exec_depend&gt;ros_gz_sim&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 46 | &lt;exec_depend&gt;rosgraph_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 47 | &lt;exec_depend&gt;tf2_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | &lt;exec_depend&gt;action_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 50 | &lt;exec_depend&gt;nav2_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 51 | &lt;exec_depend&gt;nav2_planner&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 52 | &lt;exec_depend&gt;nav2_navfn_planner&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 53 | &lt;exec_depend&gt;nav2_lifecycle_manager&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | &lt;export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 56 | &lt;build_type&gt;ament_python&lt;/build_type&gt; | Markup element | Defines or closes the build_type element. | Parsed by the owning manifest, model or markup loader. | build_type |
| 57 | &lt;/export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 58 | &lt;/package&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |

<a id="f-5eeda27ce3aef4"></a>

#### 10.192 Booster_T2/ros2_ws/src/booster_t2_slam/reference/gazebo_rgbd_slam.launch.py

- Package and format booster_t2_slam · python · simulation. 176 lines.
- Role ROS launch graph for gazebo rgbd slam.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L18.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import os
    4  
    5  from ament_index_python.packages import get_package_share_directory
    6  
    7  from launch import LaunchDescription
    8  from launch.actions import (
    9      DeclareLaunchArgument,
   10      IncludeLaunchDescription,
   11      LogInfo,
   12      SetEnvironmentVariable,
   13      TimerAction,
   14  )
   15  from launch.launch_description_sources import PythonLaunchDescriptionSource
   16  from launch.substitutions import LaunchConfiguration
   17  
   18  def generate_launch_description():
   19      use_sim_time = LaunchConfiguration("use_sim_time")
   20      rviz = LaunchConfiguration("rviz")
   21      rtabmap_viz = LaunchConfiguration("rtabmap_viz")
   22      database_path = LaunchConfiguration("database_path")
   23      rtabmap_args = LaunchConfiguration("rtabmap_args")
   24  
   25      gazebo_launch_file = os.path.join(
   26          get_package_share_directory("humanoid_gazebo"),
   27          "launch",
   28          "humanoid_mobile_base_world.launch.py",
   29      )
   30  
   31      official_rtabmap_launch_file = os.path.join(
   32          get_package_share_directory("rtabmap_launch"),
   33          "launch",
   34          "rtabmap.launch.py",
   35      )
   36  
   37      # Start the custom Gazebo robot and all simulated sensors.
   38      gazebo_launch = IncludeLaunchDescription(
   39          PythonLaunchDescriptionSource(gazebo_launch_file),
   40      )
   41  
   42      # Start RTAB-Map after Gazebo, the robot, TF, odometry and camera
   43      # have had sufficient time to initialize.
   44      rtabmap_launch = IncludeLaunchDescription(
   45          PythonLaunchDescriptionSource(
   46              official_rtabmap_launch_file
   47          ),
   48          launch_arguments={
   49              # Runtime mode
   50              "use_sim_time": use_sim_time,
   51              "localization": "false",
   52              "namespace": "rtabmap",
   53  
   54              # Robot and map frames
   55              "frame_id": "base_footprint",
   56              "map_frame_id": "map",
   57              "map_topic": "map",
   58  
   59              # External Gazebo odometry
   60              "odom_topic": "/odom",
   61              "odom_frame_id": "",
   62  
   63              # RTAB-Map publishes only map -> odom.
   64              "publish_tf_map": "true",
   65  
   66              # Do not start RTAB-Map odometry nodes.
   67              "visual_odometry": "false",
   68              "icp_odometry": "false",
   69              "publish_tf_odom": "false",
   70  
   71              # RGB-D input
   72              "stereo": "false",
   73              "rgb_topic": "/camera/color/image_raw",
   74              "depth_topic": "/camera/depth/image_raw",
   75              "camera_info_topic": "/camera/color/camera_info",
   76  
   77              # Gazebo publishes matching RGB/depth timestamps.
   78              "approx_sync": "false",
   79              "rgbd_sync": "false",
   80  
   81              # Current RTAB-Map queue parameters.
   82              "topic_queue_size": "10",
   83              "sync_queue_size": "10",
   84  
   85              # Raw image transport.
   86              "compressed": "false",
   87  
   88              # Camera and odometry QoS.
   89              "qos": "0",
   90  
   91              # Do not use LiDAR for this RGB-D-only test.
   92              "subscribe_scan": "false",
   93              "subscribe_scan_cloud": "false",
   94  
   95              # Transform timeout.
   96              "wait_for_transform": "0.3",
   97  
   98              # Persistent database.
   99              "database_path": database_path,
  100  
  101              # RTAB-Map command-line parameters.
  102              "args": rtabmap_args,
  103  
  104              # Optional graphical tools.
  105              "rviz": rviz,
  106              "rtabmap_viz": rtabmap_viz,
  107          }.items(),
  108      )
  109  
  110      delayed_rtabmap_start = TimerAction(
  111          period=15.0,
  112          actions=[
  113              LogInfo(
  114                  msg=(
  115                      "Starting RTAB-Map after Gazebo "
  116                      "initialization delay..."
  117                  )
  118              ),
  119              rtabmap_launch,
  120          ],
  121      )
  122  
  123      default_database = os.path.expanduser(
  124          "~/.ros/humanoid_rgbd_mapping.db"
  125      )
  126  
  127      return LaunchDescription([
  128          SetEnvironmentVariable(
  129              name="GAZEBO_MODEL_DATABASE_URI",
  130              value="",
  131          ),
  132  
  133          DeclareLaunchArgument(
  134              "use_sim_time",
  135              default_value="true",
  136              description="Use Gazebo simulation time",
  137          ),
  138  
  139          DeclareLaunchArgument(
  140              "rviz",
  141              default_value="false",
  142              description="Start RViz2",
  143          ),
  144  
  145          DeclareLaunchArgument(
  146              "rtabmap_viz",
  147              default_value="false",
  148              description="Start the RTAB-Map GUI",
  149          ),
  150  
  151          DeclareLaunchArgument(
  152              "database_path",
  153              default_value=default_database,
  154              description="RTAB-Map database file",
  155          ),
  156  
  157          DeclareLaunchArgument(
  158              "rtabmap_args",
  159              default_value=(
  160                  "--delete_db_on_start "
  161                  "--Rtabmap/DetectionRate 2.0 "
  162                  "--Reg/Force3DoF true "
  163                  "--Grid/FromDepth true "
  164                  "--Grid/3D false "
  165                  "--Grid/CellSize 0.05 "
  166                  "--Grid/RangeMax 8.0"
  167              ),
  168              description=(
  169                  "RTAB-Map parameters. Remove "
  170                  "--delete_db_on_start to resume a database."
  171              ),
  172          ),
  173  
  174          gazebo_launch,
  175          delayed_rtabmap_start,
  176      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch.actions import ( | Python import | from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, LogInfo, SetEnvironmentVariable, TimerAction | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | DeclareLaunchArgument, | Statement / continuation | Contributes DeclareLaunchArgument, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | IncludeLaunchDescription, | Statement / continuation | Contributes IncludeLaunchDescription, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | LogInfo, | Statement / continuation | Contributes LogInfo, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | SetEnvironmentVariable, | Statement / continuation | Contributes SetEnvironmentVariable, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | TimerAction, | Statement / continuation | Contributes TimerAction, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 19 | use_sim_time = LaunchConfiguration("use_sim_time") | Assignment / annotation | Updates use_sim_time from LaunchConfiguration('use_sim_time'). | Evaluated in generate_launch_description; state changes may affect later calls. | use_sim_time |
| 20 | rviz = LaunchConfiguration("rviz") | Assignment / annotation | Updates rviz from LaunchConfiguration('rviz'). | Evaluated in generate_launch_description; state changes may affect later calls. | rviz |
| 21 | rtabmap_viz = LaunchConfiguration("rtabmap_viz") | Assignment / annotation | Updates rtabmap_viz from LaunchConfiguration('rtabmap_viz'). | Evaluated in generate_launch_description; state changes may affect later calls. | rtabmap_viz |
| 22 | database_path = LaunchConfiguration("database_path") | Assignment / annotation | Updates database_path from LaunchConfiguration('database_path'). | Evaluated in generate_launch_description; state changes may affect later calls. | database_path |
| 23 | rtabmap_args = LaunchConfiguration("rtabmap_args") | Assignment / annotation | Updates rtabmap_args from LaunchConfiguration('rtabmap_args'). | Evaluated in generate_launch_description; state changes may affect later calls. | rtabmap_args |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | gazebo_launch_file = os.path.join( | Assignment / annotation | Updates gazebo_launch_file from os.path.join(get_package_share_directory('humanoid_gazebo'), 'launch', 'humanoid_mobile_base_world.launch.py'). | Evaluated in generate_launch_description; state changes may affect later calls. | gazebo_launch_file |
| 26 | get_package_share_directory("humanoid_gazebo"), | Function or method call | Applies get_package_share_directory to 'humanoid_gazebo'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 27 | "launch", | Statement / continuation | Contributes "launch", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 28 | "humanoid_mobile_base_world.launch.py", | Statement / continuation | Contributes "humanoid_mobile_base_world.launch.py", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | official_rtabmap_launch_file = os.path.join( | Assignment / annotation | Updates official_rtabmap_launch_file from os.path.join(get_package_share_directory('rtabmap_launch'), 'launch', 'rtabmap.launch.py'). | Evaluated in generate_launch_description; state changes may affect later calls. | official_rtabmap_launch_file |
| 32 | get_package_share_directory("rtabmap_launch"), | Function or method call | Applies get_package_share_directory to 'rtabmap_launch'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 33 | "launch", | Statement / continuation | Contributes "launch", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 34 | "rtabmap.launch.py", | Statement / continuation | Contributes "rtabmap.launch.py", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | # Start the custom Gazebo robot and all simulated sensors. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | gazebo_launch = IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(gazebo_launch_file). Runs in generate_launch_description. | IncludeLaunchDescription |
| 39 | PythonLaunchDescriptionSource(gazebo_launch_file), | Function or method call | Applies PythonLaunchDescriptionSource to gazebo_launch_file. | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 40 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | # Start RTAB-Map after Gazebo, the robot, TF, odometry and camera | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | # have had sufficient time to initialize. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | rtabmap_launch = IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(official_rtabmap_launch_file), launch_arguments={'use_sim_time': use_sim_time, 'localization': 'false', 'namespace': 'rtabmap', 'frame_id': 'bas…. Runs in generate_launch_description. | IncludeLaunchDescription |
| 45 | PythonLaunchDescriptionSource( | Function or method call | Applies PythonLaunchDescriptionSource to official_rtabmap_launch_file. | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 46 | official_rtabmap_launch_file | Statement / continuation | Contributes official_rtabmap_launch_file to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 47 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | launch_arguments={ | Function or method call | Applies {'use_sim_time': use_sim_time, 'localization': 'false', 'namespace': 'rtabmap', 'frame_id': 'base_footprint', 'map_frame_id': 'map', 'map_topic': 'map', 'odom_topic': '/odom', 'odom_frame_id': '', 'publish_tf_map': 'true', 'visual_odometry': 'false', 'icp_odometry': 'false', 'publish_tf_odom': 'false', 'stereo': 'false', 'rgb_topic': '/camera/color/image_raw', 'depth_topic': '/camera/depth/image_raw', 'camera_info_topic': '/camera/color/camera_info', 'approx_sync': 'false', 'rgbd_sync': 'false', 'topic_queue_size': '10', 'sync_queue_size': '10', 'compressed': 'false', 'qos': '0', 'subscribe_scan': 'false', 'subscribe_scan_cloud': 'false', 'wait_for_transform': '0.3', 'database_path': database_path, 'args': rtabmap_args, 'rviz': rviz, 'rtabmap_viz': rtabmap_viz}.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | {'use_sim_time': use_sim_time, 'localization': 'false', 'namespace': 'rtabmap', 'frame_id': 'base_footprint', 'map_frame_id': 'map', 'map_topic': 'map', 'odom_topic': '/odom', 'odom_frame_id': '', 'publish_tf_map': 'true', 'visual_odometry': 'false', 'icp_odometry': 'false', 'publish_tf_odom': 'false', 'stereo': 'false', 'rgb_topic': '/camera/color/image_raw', 'depth_topic': '/camera/depth/image_raw', 'camera_info_topic': '/camera/color/camera_info', 'approx_sync': 'false', 'rgbd_sync': 'false', 'topic_queue_size': '10', 'sync_queue_size': '10', 'compressed': 'false', 'qos': '0', 'subscribe_scan': 'false', 'subscribe_scan_cloud': 'false', 'wait_for_transform': '0.3', 'database_path': database_path, 'args': rtabmap_args, 'rviz': rviz, 'rtabmap_viz': rtabmap_viz}.items |
| 49 | # Runtime mode | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | "use_sim_time": use_sim_time, | Statement / continuation | Contributes "use_sim_time": use_sim_time, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 51 | "localization": "false", | Statement / continuation | Contributes "localization": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 52 | "namespace": "rtabmap", | Statement / continuation | Contributes "namespace": "rtabmap", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | # Robot and map frames | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | "frame_id": "base_footprint", | Statement / continuation | Contributes "frame_id": "base_footprint", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 56 | "map_frame_id": "map", | Statement / continuation | Contributes "map_frame_id": "map", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 57 | "map_topic": "map", | Statement / continuation | Contributes "map_topic": "map", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | # External Gazebo odometry | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | "odom_topic": "/odom", | Statement / continuation | Contributes "odom_topic": "/odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 61 | "odom_frame_id": "", | Statement / continuation | Contributes "odom_frame_id": "", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | # RTAB-Map publishes only map -&gt; odom. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | "publish_tf_map": "true", | Statement / continuation | Contributes "publish_tf_map": "true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | # Do not start RTAB-Map odometry nodes. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | "visual_odometry": "false", | Statement / continuation | Contributes "visual_odometry": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 68 | "icp_odometry": "false", | Statement / continuation | Contributes "icp_odometry": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 69 | "publish_tf_odom": "false", | Statement / continuation | Contributes "publish_tf_odom": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # RGB-D input | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | "stereo": "false", | Statement / continuation | Contributes "stereo": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 73 | "rgb_topic": "/camera/color/image_raw", | Statement / continuation | Contributes "rgb_topic": "/camera/color/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 74 | "depth_topic": "/camera/depth/image_raw", | Statement / continuation | Contributes "depth_topic": "/camera/depth/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 75 | "camera_info_topic": "/camera/color/camera_info", | Statement / continuation | Contributes "camera_info_topic": "/camera/color/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | # Gazebo publishes matching RGB/depth timestamps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | "approx_sync": "false", | Statement / continuation | Contributes "approx_sync": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 79 | "rgbd_sync": "false", | Statement / continuation | Contributes "rgbd_sync": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | # Current RTAB-Map queue parameters. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | "topic_queue_size": "10", | Statement / continuation | Contributes "topic_queue_size": "10", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 83 | "sync_queue_size": "10", | Statement / continuation | Contributes "sync_queue_size": "10", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | # Raw image transport. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | "compressed": "false", | Statement / continuation | Contributes "compressed": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | # Camera and odometry QoS. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | "qos": "0", | Statement / continuation | Contributes "qos": "0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | # Do not use LiDAR for this RGB-D-only test. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | "subscribe_scan": "false", | Statement / continuation | Contributes "subscribe_scan": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 93 | "subscribe_scan_cloud": "false", | Statement / continuation | Contributes "subscribe_scan_cloud": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | # Transform timeout. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | "wait_for_transform": "0.3", | Statement / continuation | Contributes "wait_for_transform": "0.3", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | # Persistent database. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | "database_path": database_path, | Statement / continuation | Contributes "database_path": database_path, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | # RTAB-Map command-line parameters. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | "args": rtabmap_args, | Statement / continuation | Contributes "args": rtabmap_args, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | # Optional graphical tools. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | "rviz": rviz, | Statement / continuation | Contributes "rviz": rviz, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 106 | "rtabmap_viz": rtabmap_viz, | Statement / continuation | Contributes "rtabmap_viz": rtabmap_viz, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 107 | }.items(), | Statement / continuation | Contributes }.items(), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 108 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | delayed_rtabmap_start = TimerAction( | Assignment / annotation | Updates delayed_rtabmap_start from TimerAction(period=15.0, actions=[LogInfo(msg='Starting RTAB-Map after Gazebo initialization delay...'), rtabmap_launch]). | Evaluated in generate_launch_description; state changes may affect later calls. | delayed_rtabmap_start |
| 111 | period=15.0, | Statement / continuation | Contributes period=15.0, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 112 | actions=[ | Statement / continuation | Contributes actions=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 113 | LogInfo( | Function or method call | Applies LogInfo to the configured arguments. | Runs when generate_launch_description reaches the expression. | LogInfo |
| 114 | msg=( | Statement / continuation | Contributes msg=( to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 115 | "Starting RTAB-Map after Gazebo " | Statement / continuation | Contributes "Starting RTAB-Map after Gazebo " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 116 | "initialization delay..." | Statement / continuation | Contributes "initialization delay..." to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 117 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | rtabmap_launch, | Statement / continuation | Contributes rtabmap_launch, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 120 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | default_database = os.path.expanduser( | Assignment / annotation | Updates default_database from os.path.expanduser('~/.ros/humanoid_rgbd_mapping.db'). | Evaluated in generate_launch_description; state changes may affect later calls. | default_database |
| 124 | "~/.ros/humanoid_rgbd_mapping.db" | Statement / continuation | Contributes "~/.ros/humanoid_rgbd_mapping.db" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 125 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | return LaunchDescription([ | Return | Exits with LaunchDescription([SetEnvironmentVariable(name='GAZEBO_MODEL_DATABASE_URI', value=''), DeclareLaunchArgument('use_sim_time', default_value='true…. | Control and any result return to the caller. | Caller |
| 128 | SetEnvironmentVariable( | Function or method call | Applies SetEnvironmentVariable to the configured arguments. | Runs when generate_launch_description reaches the expression. | SetEnvironmentVariable |
| 129 | name="GAZEBO_MODEL_DATABASE_URI", | Statement / continuation | Contributes name="GAZEBO_MODEL_DATABASE_URI", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 130 | value="", | Statement / continuation | Contributes value="", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 131 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_sim_time', default_value='true', description='Use Gazebo simulation time'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 134 | "use_sim_time", | Statement / continuation | Contributes "use_sim_time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 135 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 136 | description="Use Gazebo simulation time", | Statement / continuation | Contributes description="Use Gazebo simulation time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 137 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz', default_value='false', description='Start RViz2'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 140 | "rviz", | Statement / continuation | Contributes "rviz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 141 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 142 | description="Start RViz2", | Statement / continuation | Contributes description="Start RViz2", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 143 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rtabmap_viz', default_value='false', description='Start the RTAB-Map GUI'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 146 | "rtabmap_viz", | Statement / continuation | Contributes "rtabmap_viz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 147 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 148 | description="Start the RTAB-Map GUI", | Statement / continuation | Contributes description="Start the RTAB-Map GUI", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 149 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value=default_database, description='RTAB-Map database file'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 152 | "database_path", | Statement / continuation | Contributes "database_path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 153 | default_value=default_database, | Statement / continuation | Contributes default_value=default_database, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 154 | description="RTAB-Map database file", | Statement / continuation | Contributes description="RTAB-Map database file", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 155 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rtabmap_args', default_value='--delete_db_on_start --Rtabmap/DetectionRate 2.0 --Reg/Force3DoF true --Grid/FromDepth true --Grid/3D false --Grid/CellSize 0.05 --Grid/RangeMa…. Runs in generate_launch_description. | DeclareLaunchArgument |
| 158 | "rtabmap_args", | Statement / continuation | Contributes "rtabmap_args", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 159 | default_value=( | Statement / continuation | Contributes default_value=( to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 160 | "--delete_db_on_start " | Statement / continuation | Contributes "--delete_db_on_start " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 161 | "--Rtabmap/DetectionRate 2.0 " | Statement / continuation | Contributes "--Rtabmap/DetectionRate 2.0 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 162 | "--Reg/Force3DoF true " | Statement / continuation | Contributes "--Reg/Force3DoF true " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 163 | "--Grid/FromDepth true " | Statement / continuation | Contributes "--Grid/FromDepth true " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 164 | "--Grid/3D false " | Statement / continuation | Contributes "--Grid/3D false " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 165 | "--Grid/CellSize 0.05 " | Statement / continuation | Contributes "--Grid/CellSize 0.05 " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 166 | "--Grid/RangeMax 8.0" | Statement / continuation | Contributes "--Grid/RangeMax 8.0" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 167 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | description=( | Statement / continuation | Contributes description=( to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 169 | "RTAB-Map parameters. Remove " | Statement / continuation | Contributes "RTAB-Map parameters. Remove " to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 170 | "--delete_db_on_start to resume a database." | Statement / continuation | Contributes "--delete_db_on_start to resume a database." to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 171 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | gazebo_launch, | Statement / continuation | Contributes gazebo_launch, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 175 | delayed_rtabmap_start, | Statement / continuation | Contributes delayed_rtabmap_start, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 176 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1c549e9217f03d"></a>

#### 10.193 Booster_T2/ros2_ws/src/booster_t2_slam/reference/rgbd_odometry_test.launch.py

- Package and format booster_t2_slam · python · mode depends on caller. 63 lines.
- Role ROS launch graph for rgbd odometry test.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L8.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  from launch import LaunchDescription
    4  from launch.actions import DeclareLaunchArgument
    5  from launch.substitutions import LaunchConfiguration
    6  from launch_ros.actions import Node
    7  
    8  def generate_launch_description():
    9      use_sim_time = LaunchConfiguration("use_sim_time")
   10  
   11      return LaunchDescription([
   12          DeclareLaunchArgument(
   13              "use_sim_time",
   14              default_value="true",
   15              description="Use the Gazebo simulation clock",
   16          ),
   17  
   18          Node(
   19              package="rtabmap_odom",
   20              executable="rgbd_odometry",
   21              name="rgbd_odometry",
   22              output="screen",
   23  
   24              parameters=[{
   25                  "use_sim_time": use_sim_time,
   26  
   27                  # Robot pose frame.
   28                  "frame_id": "base_footprint",
   29  
   30                  # Separate visual-odometry coordinate frame.
   31                  "odom_frame_id": "rgbd_odom",
   32  
   33                  # Gazebo already publishes odom -> base_footprint.
   34                  "publish_tf": False,
   35  
   36                  # Gazebo RGB, depth and CameraInfo have identical stamps.
   37                  "approx_sync": False,
   38  
   39                  # Input subscriber queues.
   40                  "topic_queue_size": 10,
   41                  "sync_queue_size": 10,
   42              }],
   43  
   44              remappings=[
   45                  (
   46                      "rgb/image",
   47                      "/camera/color/image_raw",
   48                  ),
   49                  (
   50                      "depth/image",
   51                      "/camera/depth/image_raw",
   52                  ),
   53                  (
   54                      "rgb/camera_info",
   55                      "/camera/color/camera_info",
   56                  ),
   57                  (
   58                      "odom",
   59                      "/rgbd_odom",
   60                  ),
   61              ],
   62          ),
   63      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 9 | use_sim_time = LaunchConfiguration("use_sim_time") | Assignment / annotation | Updates use_sim_time from LaunchConfiguration('use_sim_time'). | Evaluated in generate_launch_description; state changes may affect later calls. | use_sim_time |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('use_sim_time', default_value='true', description='Use the Gazebo simulation clock'), Node(package='rta…. | Control and any result return to the caller. | Caller |
| 12 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_sim_time', default_value='true', description='Use the Gazebo simulation clock'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 13 | "use_sim_time", | Statement / continuation | Contributes "use_sim_time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | description="Use the Gazebo simulation clock", | Statement / continuation | Contributes description="Use the Gazebo simulation clock", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 16 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_odom', executable='rgbd_odometry', name='rgbd_odometry', output='screen', parameters=[{'use_sim_time': use_sim_time, 'frame_id': 'base_footprint', 'odom_fram…. Runs in generate_launch_description. | Node |
| 19 | package="rtabmap_odom", | Statement / continuation | Contributes package="rtabmap_odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | executable="rgbd_odometry", | Statement / continuation | Contributes executable="rgbd_odometry", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | name="rgbd_odometry", | Statement / continuation | Contributes name="rgbd_odometry", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | "use_sim_time": use_sim_time, | Statement / continuation | Contributes "use_sim_time": use_sim_time, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | # Robot pose frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | "frame_id": "base_footprint", | Statement / continuation | Contributes "frame_id": "base_footprint", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | # Separate visual-odometry coordinate frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | "odom_frame_id": "rgbd_odom", | Statement / continuation | Contributes "odom_frame_id": "rgbd_odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | # Gazebo already publishes odom -&gt; base_footprint. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | "publish_tf": False, | Statement / continuation | Contributes "publish_tf": False, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | # Gazebo RGB, depth and CameraInfo have identical stamps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | "approx_sync": False, | Statement / continuation | Contributes "approx_sync": False, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | # Input subscriber queues. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | "topic_queue_size": 10, | Statement / continuation | Contributes "topic_queue_size": 10, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | "sync_queue_size": 10, | Statement / continuation | Contributes "sync_queue_size": 10, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 45 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | "rgb/image", | Statement / continuation | Contributes "rgb/image", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 47 | "/camera/color/image_raw", | Statement / continuation | Contributes "/camera/color/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | "depth/image", | Statement / continuation | Contributes "depth/image", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 51 | "/camera/depth/image_raw", | Statement / continuation | Contributes "/camera/depth/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 52 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | "rgb/camera_info", | Statement / continuation | Contributes "rgb/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 55 | "/camera/color/camera_info", | Statement / continuation | Contributes "/camera/color/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 56 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | "odom", | Statement / continuation | Contributes "odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 59 | "/rgbd_odom", | Statement / continuation | Contributes "/rgbd_odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5343c625c91f11"></a>

#### 10.194 Booster_T2/ros2_ws/src/booster_t2_slam/reference/rtabmap_rgbd_mapping.launch.py

- Package and format booster_t2_slam · python · mode depends on caller. 100 lines.
- Role ROS launch graph for rtabmap rgbd mapping.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L12.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import os
    4  
    5  from ament_index_python.packages import get_package_share_directory
    6  from launch import LaunchDescription
    7  from launch.actions import DeclareLaunchArgument
    8  from launch.actions import IncludeLaunchDescription
    9  from launch.launch_description_sources import PythonLaunchDescriptionSource
   10  from launch.substitutions import LaunchConfiguration
   11  
   12  def generate_launch_description():
   13      use_sim_time = LaunchConfiguration("use_sim_time")
   14      rviz = LaunchConfiguration("rviz")
   15      rtabmap_viz = LaunchConfiguration("rtabmap_viz")
   16  
   17      official_launch = os.path.join(
   18          get_package_share_directory("rtabmap_launch"),
   19          "launch",
   20          "rtabmap.launch.py",
   21      )
   22  
   23      database_path = os.path.expanduser(
   24          "~/.ros/humanoid_rgbd_mapping.db"
   25      )
   26  
   27      rtabmap = IncludeLaunchDescription(
   28          PythonLaunchDescriptionSource(official_launch),
   29          launch_arguments={
   30              # Runtime
   31              "use_sim_time": use_sim_time,
   32              "localization": "false",
   33              "namespace": "rtabmap",
   34  
   35              # Robot and TF frames
   36              "frame_id": "base_footprint",
   37              "map_frame_id": "map",
   38  
   39              # Keep this empty so RTAB-Map reads the /odom topic.
   40              "odom_frame_id": "",
   41              "odom_topic": "/odom",
   42  
   43              # RTAB-Map publishes map -> odom.
   44              "publish_tf_map": "true",
   45  
   46              # Do not start another odometry estimator.
   47              "visual_odometry": "false",
   48              "icp_odometry": "false",
   49              "publish_tf_odom": "false",
   50  
   51              # Gazebo RGB, depth and CameraInfo have matching timestamps.
   52              "approx_sync": "false",
   53              "rgbd_sync": "false",
   54              "topic_queue_size": "10",
   55              "sync_queue_size": "10",
   56  
   57              # Gazebo RGB-D camera topics
   58              "rgb_topic": "/camera/color/image_raw",
   59              "depth_topic": "/camera/depth/image_raw",
   60              "camera_info_topic": "/camera/color/camera_info",
   61  
   62              # Do not subscribe to LiDAR in this visual-only test.
   63              "subscribe_scan": "false",
   64              "subscribe_scan_cloud": "false",
   65  
   66              # Use raw camera topics.
   67              "compressed": "false",
   68              "qos": "0",
   69  
   70              # Start a new database for each test run.
   71              "database_path": database_path,
   72              "args": "--delete_db_on_start",
   73  
   74              # Optional visualization
   75              "rviz": rviz,
   76              "rtabmap_viz": rtabmap_viz,
   77          }.items(),
   78      )
   79  
   80      return LaunchDescription([
   81          DeclareLaunchArgument(
   82              "use_sim_time",
   83              default_value="true",
   84              description="Use Gazebo simulation time",
   85          ),
   86  
   87          DeclareLaunchArgument(
   88              "rviz",
   89              default_value="false",
   90              description="Start RViz2 with RTAB-Map configuration",
   91          ),
   92  
   93          DeclareLaunchArgument(
   94              "rtabmap_viz",
   95              default_value="false",
   96              description="Start the RTAB-Map graphical interface",
   97          ),
   98  
   99          rtabmap,
  100      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch.actions import IncludeLaunchDescription | Python import | from launch.actions import IncludeLaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 13 | use_sim_time = LaunchConfiguration("use_sim_time") | Assignment / annotation | Updates use_sim_time from LaunchConfiguration('use_sim_time'). | Evaluated in generate_launch_description; state changes may affect later calls. | use_sim_time |
| 14 | rviz = LaunchConfiguration("rviz") | Assignment / annotation | Updates rviz from LaunchConfiguration('rviz'). | Evaluated in generate_launch_description; state changes may affect later calls. | rviz |
| 15 | rtabmap_viz = LaunchConfiguration("rtabmap_viz") | Assignment / annotation | Updates rtabmap_viz from LaunchConfiguration('rtabmap_viz'). | Evaluated in generate_launch_description; state changes may affect later calls. | rtabmap_viz |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | official_launch = os.path.join( | Assignment / annotation | Updates official_launch from os.path.join(get_package_share_directory('rtabmap_launch'), 'launch', 'rtabmap.launch.py'). | Evaluated in generate_launch_description; state changes may affect later calls. | official_launch |
| 18 | get_package_share_directory("rtabmap_launch"), | Function or method call | Applies get_package_share_directory to 'rtabmap_launch'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 19 | "launch", | Statement / continuation | Contributes "launch", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | "rtabmap.launch.py", | Statement / continuation | Contributes "rtabmap.launch.py", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | database_path = os.path.expanduser( | Assignment / annotation | Updates database_path from os.path.expanduser('~/.ros/humanoid_rgbd_mapping.db'). | Evaluated in generate_launch_description; state changes may affect later calls. | database_path |
| 24 | "~/.ros/humanoid_rgbd_mapping.db" | Statement / continuation | Contributes "~/.ros/humanoid_rgbd_mapping.db" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | rtabmap = IncludeLaunchDescription( | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(official_launch), launch_arguments={'use_sim_time': use_sim_time, 'localization': 'false', 'namespace': 'rtabmap', 'frame_id': 'base_footprint',…. Runs in generate_launch_description. | IncludeLaunchDescription |
| 28 | PythonLaunchDescriptionSource(official_launch), | Function or method call | Applies PythonLaunchDescriptionSource to official_launch. | Runs when generate_launch_description reaches the expression. | PythonLaunchDescriptionSource |
| 29 | launch_arguments={ | Function or method call | Applies {'use_sim_time': use_sim_time, 'localization': 'false', 'namespace': 'rtabmap', 'frame_id': 'base_footprint', 'map_frame_id': 'map', 'odom_frame_id': '', 'odom_topic': '/odom', 'publish_tf_map': 'true', 'visual_odometry': 'false', 'icp_odometry': 'false', 'publish_tf_odom': 'false', 'approx_sync': 'false', 'rgbd_sync': 'false', 'topic_queue_size': '10', 'sync_queue_size': '10', 'rgb_topic': '/camera/color/image_raw', 'depth_topic': '/camera/depth/image_raw', 'camera_info_topic': '/camera/color/camera_info', 'subscribe_scan': 'false', 'subscribe_scan_cloud': 'false', 'compressed': 'false', 'qos': '0', 'database_path': database_path, 'args': '--delete_db_on_start', 'rviz': rviz, 'rtabmap_viz': rtabmap_viz}.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | {'use_sim_time': use_sim_time, 'localization': 'false', 'namespace': 'rtabmap', 'frame_id': 'base_footprint', 'map_frame_id': 'map', 'odom_frame_id': '', 'odom_topic': '/odom', 'publish_tf_map': 'true', 'visual_odometry': 'false', 'icp_odometry': 'false', 'publish_tf_odom': 'false', 'approx_sync': 'false', 'rgbd_sync': 'false', 'topic_queue_size': '10', 'sync_queue_size': '10', 'rgb_topic': '/camera/color/image_raw', 'depth_topic': '/camera/depth/image_raw', 'camera_info_topic': '/camera/color/camera_info', 'subscribe_scan': 'false', 'subscribe_scan_cloud': 'false', 'compressed': 'false', 'qos': '0', 'database_path': database_path, 'args': '--delete_db_on_start', 'rviz': rviz, 'rtabmap_viz': rtabmap_viz}.items |
| 30 | # Runtime | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | "use_sim_time": use_sim_time, | Statement / continuation | Contributes "use_sim_time": use_sim_time, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 | "localization": "false", | Statement / continuation | Contributes "localization": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 33 | "namespace": "rtabmap", | Statement / continuation | Contributes "namespace": "rtabmap", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | # Robot and TF frames | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | "frame_id": "base_footprint", | Statement / continuation | Contributes "frame_id": "base_footprint", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 37 | "map_frame_id": "map", | Statement / continuation | Contributes "map_frame_id": "map", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | # Keep this empty so RTAB-Map reads the /odom topic. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | "odom_frame_id": "", | Statement / continuation | Contributes "odom_frame_id": "", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | "odom_topic": "/odom", | Statement / continuation | Contributes "odom_topic": "/odom", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | # RTAB-Map publishes map -&gt; odom. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | "publish_tf_map": "true", | Statement / continuation | Contributes "publish_tf_map": "true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | # Do not start another odometry estimator. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | "visual_odometry": "false", | Statement / continuation | Contributes "visual_odometry": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 | "icp_odometry": "false", | Statement / continuation | Contributes "icp_odometry": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 49 | "publish_tf_odom": "false", | Statement / continuation | Contributes "publish_tf_odom": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | # Gazebo RGB, depth and CameraInfo have matching timestamps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | "approx_sync": "false", | Statement / continuation | Contributes "approx_sync": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 53 | "rgbd_sync": "false", | Statement / continuation | Contributes "rgbd_sync": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 54 | "topic_queue_size": "10", | Statement / continuation | Contributes "topic_queue_size": "10", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 55 | "sync_queue_size": "10", | Statement / continuation | Contributes "sync_queue_size": "10", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | # Gazebo RGB-D camera topics | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | "rgb_topic": "/camera/color/image_raw", | Statement / continuation | Contributes "rgb_topic": "/camera/color/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 59 | "depth_topic": "/camera/depth/image_raw", | Statement / continuation | Contributes "depth_topic": "/camera/depth/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | "camera_info_topic": "/camera/color/camera_info", | Statement / continuation | Contributes "camera_info_topic": "/camera/color/camera_info", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | # Do not subscribe to LiDAR in this visual-only test. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | "subscribe_scan": "false", | Statement / continuation | Contributes "subscribe_scan": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 64 | "subscribe_scan_cloud": "false", | Statement / continuation | Contributes "subscribe_scan_cloud": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | # Use raw camera topics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 | "compressed": "false", | Statement / continuation | Contributes "compressed": "false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 68 | "qos": "0", | Statement / continuation | Contributes "qos": "0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | # Start a new database for each test run. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | "database_path": database_path, | Statement / continuation | Contributes "database_path": database_path, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 72 | "args": "--delete_db_on_start", | Statement / continuation | Contributes "args": "--delete_db_on_start", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | # Optional visualization | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | "rviz": rviz, | Statement / continuation | Contributes "rviz": rviz, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 76 | "rtabmap_viz": rtabmap_viz, | Statement / continuation | Contributes "rtabmap_viz": rtabmap_viz, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 77 | }.items(), | Statement / continuation | Contributes }.items(), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('use_sim_time', default_value='true', description='Use Gazebo simulation time'), DeclareLaunchArgument(…. | Control and any result return to the caller. | Caller |
| 81 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_sim_time', default_value='true', description='Use Gazebo simulation time'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 82 | "use_sim_time", | Statement / continuation | Contributes "use_sim_time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 83 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 84 | description="Use Gazebo simulation time", | Statement / continuation | Contributes description="Use Gazebo simulation time", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 85 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz', default_value='false', description='Start RViz2 with RTAB-Map configuration'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 88 | "rviz", | Statement / continuation | Contributes "rviz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 89 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 90 | description="Start RViz2 with RTAB-Map configuration", | Statement / continuation | Contributes description="Start RViz2 with RTAB-Map configuration", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 91 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rtabmap_viz', default_value='false', description='Start the RTAB-Map graphical interface'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 94 | "rtabmap_viz", | Statement / continuation | Contributes "rtabmap_viz", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 95 | default_value="false", | Statement / continuation | Contributes default_value="false", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 96 | description="Start the RTAB-Map graphical interface", | Statement / continuation | Contributes description="Start the RTAB-Map graphical interface", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 97 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | rtabmap, | Statement / continuation | Contributes rtabmap, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 100 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-eb00959c706909"></a>

#### 10.195 Booster_T2/ros2_ws/src/booster_t2_slam/setup.cfg

- Package and format booster_t2_slam · ini · mode depends on caller. 5 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```ini
    1  [develop]
    2  script_dir=$base/lib/booster_t2_slam
    3  
    4  [install]
    5  install_scripts=$base/lib/booster_t2_slam
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | [develop] | Statement / continuation | Contributes [develop] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | script_dir=$base/lib/booster_t2_slam | Configuration field | Sets script_dir to $base/lib/booster_t2_slam. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | [install] | Statement / continuation | Contributes [install] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | install_scripts=$base/lib/booster_t2_slam | Configuration field | Sets install_scripts to $base/lib/booster_t2_slam. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-c9ba31604b9e47"></a>

#### 10.196 Booster_T2/ros2_ws/src/booster_t2_slam/setup.py

- Package and format booster_t2_slam · python · mode depends on caller. 55 lines.
- Role Package build, installation or entry-point configuration.
- Entry Python package build.
- References [Booster_T2/ros2_ws/src/booster_t2_bringup/setup.py](part_001.md#f-a5f80dd1cb652b), [Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py](part_001.md#f-24d7b710c5dfc6), [Booster_T2/ros2_ws/src/booster_t2_perception/setup.py](part_013.md#f-58d49e9773c1a4), [Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py](part_013.md#f-785a879426ea7a), [Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py](part_014.md#f-54224d84f746a7).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_bringup/setup.py](part_001.md#f-a5f80dd1cb652b), [Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py](part_001.md#f-24d7b710c5dfc6), [Booster_T2/ros2_ws/src/booster_t2_perception/setup.py](part_013.md#f-58d49e9773c1a4), [Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py](part_013.md#f-785a879426ea7a), [Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py](part_014.md#f-54224d84f746a7).

**Original source with line numbers**

```python
    1  from glob import glob
    2  from pathlib import Path
    3  from setuptools import setup
    4  
    5  package_name = "booster_t2_slam"
    6  
    7  setup(
    8      name=package_name,
    9      version="0.1.0",
   10      packages=[package_name],
   11      data_files=[
   12          (
   13              "share/ament_index/resource_index/packages",
   14              ["resource/" + package_name],
   15          ),
   16          (
   17              "share/" + package_name,
   18              ["package.xml"],
   19          ),
   20          (
   21              "share/" + package_name + "/launch",
   22              glob("launch/*.launch.py"),
   23          ),
   24          ("share/" + package_name + "/worlds", glob("worlds/*.sdf")),
   25          ("share/" + package_name + "/config", glob("config/*")),
   26          *[
   27              (f"share/{package_name}/{folder}", sorted(glob(f"{folder}/*")))
   28              for folder in sorted(Path("models").iterdir())
   29              if folder.is_dir()
   30          ],
   31      ],
   32      entry_points={
   33          "console_scripts": [
   34              "physical_frontier = booster_t2_slam.physical_frontier:main",
   35              "autonomy_permit = booster_t2_slam.autonomy_permit:main",
   36              "sim_cart_pose = booster_t2_slam.sim_cart_pose:main",
   37              "cart_keyboard = booster_t2_slam.cart_keyboard:main",
   38              "validate_slam = booster_t2_slam.validate_slam:main",
   39              "benchmark_slam = booster_t2_slam.benchmark_slam:main",
   40              "gazebo_camera_route = booster_t2_slam.gazebo_camera_route:main",
   41              "gazebo_corridor_mission = booster_t2_slam.gazebo_corridor_mission:main",
   42              "gazebo_corridor_odometry = booster_t2_slam.gazebo_corridor_odometry:main",
   43              "gazebo_path_follower = booster_t2_slam.gazebo_path_follower:main",
   44              "corridor_apriltags = booster_t2_slam.corridor_apriltags:main",
   45              "rgbd_navigation_goal = booster_t2_slam.rgbd_navigation_goal:main",
   46              "rgbd_playback_node = booster_t2_slam.rgbd_playback_node:main",
   47          ],
   48      },
   49      install_requires=["setuptools"],
   50      zip_safe=True,
   51      maintainer="Robot Development Team",
   52      maintainer_email="robot-development-team@example.com",
   53      description="Booster T2 RGB-D Visual SLAM",
   54      license="Apache-2.0",
   55  )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from glob import glob | Python import | from glob import glob | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | from setuptools import setup | Python import | from setuptools import setup | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | package_name = "booster_t2_slam" | Assignment / annotation | Updates package_name from 'booster_t2_slam'. | Evaluated in module / file scope; state changes may affect later calls. | package_name |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | setup( | Function or method call | Applies setup to the configured arguments. | Runs when module / file scope reaches the expression. | setup |
| 8 | name=package_name, | Statement / continuation | Contributes name=package_name, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | version="0.1.0", | Statement / continuation | Contributes version="0.1.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | packages=[package_name], | Statement / continuation | Contributes packages=[package_name], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | data_files=[ | Statement / continuation | Contributes data_files=[ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | "share/ament_index/resource_index/packages", | Statement / continuation | Contributes "share/ament_index/resource_index/packages", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | ["resource/" + package_name], | Statement / continuation | Contributes ["resource/" + package_name], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | "share/" + package_name, | Statement / continuation | Contributes "share/" + package_name, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ["package.xml"], | Statement / continuation | Contributes ["package.xml"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | "share/" + package_name + "/launch", | Statement / continuation | Contributes "share/" + package_name + "/launch", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | glob("launch/*.launch.py"), | Function or method call | Applies glob to 'launch/*.launch.py'. | Runs when module / file scope reaches the expression. | glob |
| 23 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | ("share/" + package_name + "/worlds", glob("worlds/*.sdf")), | Function or method call | Applies glob to 'worlds/*.sdf'. | Runs when module / file scope reaches the expression. | glob |
| 25 | ("share/" + package_name + "/config", glob("config/*")), | Function or method call | Applies glob to 'config/*'. | Runs when module / file scope reaches the expression. | glob |
| 26 | *[ | Statement / continuation | Contributes *[ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | (f"share/{package_name}/{folder}", sorted(glob(f"{folder}/*"))) | Function or method call | Applies sorted to glob(f'{folder}/*'). | Runs when module / file scope reaches the expression. | sorted |
| 28 | for folder in sorted(Path("models").iterdir()) | Function or method call | Applies sorted to Path('models').iterdir(). | Runs when module / file scope reaches the expression. | sorted |
| 29 | if folder.is_dir() | Function or method call | Applies folder.is_dir to the configured arguments. | Runs when module / file scope reaches the expression. | folder.is_dir |
| 30 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | entry_points={ | Statement / continuation | Contributes entry_points={ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | "console_scripts": [ | Statement / continuation | Contributes "console_scripts": [ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | "physical_frontier = booster_t2_slam.physical_frontier:main", | Statement / continuation | Contributes "physical_frontier = booster_t2_slam.physical_frontier:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | "autonomy_permit = booster_t2_slam.autonomy_permit:main", | Statement / continuation | Contributes "autonomy_permit = booster_t2_slam.autonomy_permit:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | "sim_cart_pose = booster_t2_slam.sim_cart_pose:main", | Statement / continuation | Contributes "sim_cart_pose = booster_t2_slam.sim_cart_pose:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | "cart_keyboard = booster_t2_slam.cart_keyboard:main", | Statement / continuation | Contributes "cart_keyboard = booster_t2_slam.cart_keyboard:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "validate_slam = booster_t2_slam.validate_slam:main", | Statement / continuation | Contributes "validate_slam = booster_t2_slam.validate_slam:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "benchmark_slam = booster_t2_slam.benchmark_slam:main", | Statement / continuation | Contributes "benchmark_slam = booster_t2_slam.benchmark_slam:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "gazebo_camera_route = booster_t2_slam.gazebo_camera_route:main", | Statement / continuation | Contributes "gazebo_camera_route = booster_t2_slam.gazebo_camera_route:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | "gazebo_corridor_mission = booster_t2_slam.gazebo_corridor_mission:main", | Statement / continuation | Contributes "gazebo_corridor_mission = booster_t2_slam.gazebo_corridor_mission:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | "gazebo_corridor_odometry = booster_t2_slam.gazebo_corridor_odometry:main", | Statement / continuation | Contributes "gazebo_corridor_odometry = booster_t2_slam.gazebo_corridor_odometry:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | "gazebo_path_follower = booster_t2_slam.gazebo_path_follower:main", | Statement / continuation | Contributes "gazebo_path_follower = booster_t2_slam.gazebo_path_follower:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "corridor_apriltags = booster_t2_slam.corridor_apriltags:main", | Statement / continuation | Contributes "corridor_apriltags = booster_t2_slam.corridor_apriltags:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "rgbd_navigation_goal = booster_t2_slam.rgbd_navigation_goal:main", | Statement / continuation | Contributes "rgbd_navigation_goal = booster_t2_slam.rgbd_navigation_goal:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "rgbd_playback_node = booster_t2_slam.rgbd_playback_node:main", | Statement / continuation | Contributes "rgbd_playback_node = booster_t2_slam.rgbd_playback_node:main", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | install_requires=["setuptools"], | Statement / continuation | Contributes install_requires=["setuptools"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | zip_safe=True, | Statement / continuation | Contributes zip_safe=True, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | maintainer="Robot Development Team", | Statement / continuation | Contributes maintainer="Robot Development Team", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | maintainer_email="robot-development-team@example.com", | Statement / continuation | Contributes maintainer_email="robot-development-team@example.com", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | description="Booster T2 RGB-D Visual SLAM", | Statement / continuation | Contributes description="Booster T2 RGB-D Visual SLAM", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | license="Apache-2.0", | Statement / continuation | Contributes license="Apache-2.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

