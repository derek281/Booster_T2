# Source atlas · Part 1

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Next part](part_002.md)

## 10. Source atlas

Each subsection includes numbered original lines and matching static annotations. Python statements are classified by their parsed node and enclosing scope. C++, shell, markup, configs and frontend code combine recognizable syntax with file-level context. Dynamic call targets, mechanical behavior and all effects of deleting arbitrary lines cannot be proved by static extraction.


### Source group booster_interface

<a id="f-ca630bc3bfd336"></a>

#### 10.1 Booster_T2/ros2_ws/src/booster_ros2_interface/.gitignore

- Package and format booster_interface · text · mode depends on caller. 4 lines.
- Role .gitignore — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  build
    2  install
    3  log
    4  .vscode
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | build | Statement / continuation | Contributes build to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | install | Statement / continuation | Contributes install to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | log | Statement / continuation | Contributes log to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | .vscode | Statement / continuation | Contributes .vscode to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-829bce910c075a"></a>

#### 10.2 Booster_T2/ros2_ws/src/booster_ros2_interface/CMakeLists.txt

- Package and format booster_interface · cmake · mode depends on caller. 47 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cmake
    1  cmake_minimum_required(VERSION 3.8)
    2  project(booster_interface)
    3  
    4  if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
    5    add_compile_options(-Wall -Wextra -Wpedantic)
    6  endif()
    7  
    8  # 查找依赖
    9  find_package(ament_cmake REQUIRED)
   10  find_package(rclcpp REQUIRED)
   11  find_package(rosidl_default_generators REQUIRED)
   12  
   13  # 生成消息文件
   14  rosidl_generate_interfaces(${PROJECT_NAME}
   15    "msg/BoosterApiReqMsg.msg"
   16    "msg/BoosterApiRespMsg.msg"
   17    "msg/ButtonEventMsg.msg"
   18    "msg/MotorState.msg"
   19    "msg/MotorCmd.msg"
   20    "msg/LowCmd.msg"
   21    "msg/ImuState.msg"
   22    "msg/LowState.msg"
   23    "msg/RawBytesMsg.msg"
   24    "msg/Odometer.msg"
   25    "msg/FallDownState.msg"
   26    "msg/RemoteControllerState.msg"
   27    "msg/HandCommand.msg"
   28    "msg/HandDdsMsg.msg"
   29    "msg/HandParam.msg"
   30    "msg/ProneBodyControlStatus.msg"
   31    "msg/RobotStatesMsg.msg"
   32    "msg/RobotReplayTrajID.msg"
   33    "msg/Subtitle.msg"
   34    "srv/RpcService.srv"
   35    "srv/AgentService.srv"
   36  )
   37  
   38  # 安装头文件
   39  install(DIRECTORY include/
   40    DESTINATION include/
   41  )
   42  
   43  # 导出依赖
   44  ament_export_dependencies(rosidl_default_runtime)
   45  ament_export_include_directories(include)
   46  
   47  ament_package()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | cmake_minimum_required(VERSION 3.8) | CMake command / argument | Contributes cmake_minimum_required(VERSION 3.8) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 2 | project(booster_interface) | CMake command / argument | Contributes project(booster_interface) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang") | CMake command / argument | Contributes if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 5 | add_compile_options(-Wall -Wextra -Wpedantic) | CMake command / argument | Contributes add_compile_options(-Wall -Wextra -Wpedantic) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 6 | endif() | CMake command / argument | Contributes endif() to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | # 查找依赖 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | find_package(ament_cmake REQUIRED) | CMake command / argument | Contributes find_package(ament_cmake REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 10 | find_package(rclcpp REQUIRED) | CMake command / argument | Contributes find_package(rclcpp REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 11 | find_package(rosidl_default_generators REQUIRED) | CMake command / argument | Contributes find_package(rosidl_default_generators REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | # 生成消息文件 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | rosidl_generate_interfaces(${PROJECT_NAME} | CMake command / argument | Contributes rosidl_generate_interfaces(${PROJECT_NAME} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 15 | "msg/BoosterApiReqMsg.msg" | CMake command / argument | Contributes "msg/BoosterApiReqMsg.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 16 | "msg/BoosterApiRespMsg.msg" | CMake command / argument | Contributes "msg/BoosterApiRespMsg.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 17 | "msg/ButtonEventMsg.msg" | CMake command / argument | Contributes "msg/ButtonEventMsg.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 18 | "msg/MotorState.msg" | CMake command / argument | Contributes "msg/MotorState.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 19 | "msg/MotorCmd.msg" | CMake command / argument | Contributes "msg/MotorCmd.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 20 | "msg/LowCmd.msg" | CMake command / argument | Contributes "msg/LowCmd.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 21 | "msg/ImuState.msg" | CMake command / argument | Contributes "msg/ImuState.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 22 | "msg/LowState.msg" | CMake command / argument | Contributes "msg/LowState.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 23 | "msg/RawBytesMsg.msg" | CMake command / argument | Contributes "msg/RawBytesMsg.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 24 | "msg/Odometer.msg" | CMake command / argument | Contributes "msg/Odometer.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 25 | "msg/FallDownState.msg" | CMake command / argument | Contributes "msg/FallDownState.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 26 | "msg/RemoteControllerState.msg" | CMake command / argument | Contributes "msg/RemoteControllerState.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 27 | "msg/HandCommand.msg" | CMake command / argument | Contributes "msg/HandCommand.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 28 | "msg/HandDdsMsg.msg" | CMake command / argument | Contributes "msg/HandDdsMsg.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 29 | "msg/HandParam.msg" | CMake command / argument | Contributes "msg/HandParam.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 30 | "msg/ProneBodyControlStatus.msg" | CMake command / argument | Contributes "msg/ProneBodyControlStatus.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 31 | "msg/RobotStatesMsg.msg" | CMake command / argument | Contributes "msg/RobotStatesMsg.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 32 | "msg/RobotReplayTrajID.msg" | CMake command / argument | Contributes "msg/RobotReplayTrajID.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 33 | "msg/Subtitle.msg" | CMake command / argument | Contributes "msg/Subtitle.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 34 | "srv/RpcService.srv" | CMake command / argument | Contributes "srv/RpcService.srv" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 35 | "srv/AgentService.srv" | CMake command / argument | Contributes "srv/AgentService.srv" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 36 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | # 安装头文件 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | install(DIRECTORY include/ | CMake command / argument | Contributes install(DIRECTORY include/ to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 40 | DESTINATION include/ | CMake command / argument | Contributes DESTINATION include/ to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 41 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | # 导出依赖 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | ament_export_dependencies(rosidl_default_runtime) | CMake command / argument | Contributes ament_export_dependencies(rosidl_default_runtime) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 45 | ament_export_include_directories(include) | CMake command / argument | Contributes ament_export_include_directories(include) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | ament_package() | CMake command / argument | Contributes ament_package() to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |

<a id="f-84028140ea713f"></a>

#### 10.3 Booster_T2/ros2_ws/src/booster_ros2_interface/include/booster_interface/booster_interface/message_utils.hpp

- Package and format booster_interface · cpp · mode depends on caller. 97 lines.
- Role message utils — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include "booster_interface/msg/booster_api_req_msg.hpp"
    4  #include <booster/robot/common/robot_shared.hpp>
    5  #include <booster/robot/common/entities.hpp>
    6  #include <booster/robot/b1/b1_api_const.hpp>
    7  #include <booster/robot/b1/b1_loco_api.hpp>
    8  
    9  namespace booster_interface {
   10  
   11  using namespace booster::robot::b1;
   12  using namespace booster::robot;
   13  
   14  inline msg::BoosterApiReqMsg ConstructMsg(LocoApiId api_id, std::string json_body) {
   15      msg::BoosterApiReqMsg msg;
   16      msg.api_id = static_cast<int64_t>(api_id);
   17      msg.body = json_body;
   18      return msg;
   19  }
   20  
   21  template <LocoApiId api_id, typename ParameterType = void, typename... Args>
   22  msg::BoosterApiReqMsg CreateMsg(Args &&...args) {
   23      if constexpr (std::is_same_v<ParameterType, void>) {
   24          return ConstructMsg(api_id, "");
   25      } else {
   26          ParameterType param(std::forward<Args>(args)...);
   27          return ConstructMsg(api_id, param.ToJson().dump());
   28      }
   29  }
   30  
   31  /**
   32   * @deprecated Legacy API – Use the newer template interface above instead.
   33   * This version is no longer actively maintained.
   34   */
   35  inline msg::BoosterApiReqMsg CreateChangeModeMsg(booster::robot::RobotMode mode) {
   36      ChangeModeParameter change_mode(mode);
   37      std::string param = change_mode.ToJson().dump();
   38      return ConstructMsg(LocoApiId::kChangeMode, param);
   39  }
   40  inline msg::BoosterApiReqMsg CreateMoveMsg(float vx, float vy, float vyaw) {
   41      MoveParameter move(vx, vy, vyaw);
   42      std::string param = move.ToJson().dump();
   43      return ConstructMsg(LocoApiId::kMove, param);
   44  }
   45  inline msg::BoosterApiReqMsg CreateRotateHeadMsg(float pitch, float yaw) {
   46      RotateHeadParameter head_ctrl(pitch, yaw);
   47      std::string param = head_ctrl.ToJson().dump();
   48      return ConstructMsg(LocoApiId::kRotateHead, param);
   49  }
   50  inline msg::BoosterApiReqMsg CreateRotateHeadWithDirectionMsg(int pitch_direction, int yaw_direction) {
   51      RotateHeadWithDirectionParameter head_ctrl(pitch_direction, yaw_direction);
   52      std::string param = head_ctrl.ToJson().dump();
   53      return ConstructMsg(LocoApiId::kRotateHeadWithDirection, param);
   54  }
   55  inline msg::BoosterApiReqMsg CreateWaveHandMsg(HandIndex hand_index, HandAction hand_action) {
   56      WaveHandParameter wave_hand(hand_index, hand_action);
   57      std::string body = wave_hand.ToJson().dump();
   58      return ConstructMsg(LocoApiId::kWaveHand, body);
   59  }
   60  inline msg::BoosterApiReqMsg CreateLieDownMsg() {
   61      return ConstructMsg(LocoApiId::kLieDown, "");
   62  }
   63  inline msg::BoosterApiReqMsg CreateGetUpMsg() {
   64      return ConstructMsg(LocoApiId::kGetUp, "");
   65  }
   66  inline msg::BoosterApiReqMsg CreateMoveHandEndEffectorWithAuxMsg(
   67      const Posture &target_posture,
   68      const Posture &aux_posture,
   69      int time_millis,
   70      HandIndex hand_index) {
   71      MoveHandEndEffectorParameter move_hand(target_posture, aux_posture, time_millis, hand_index);
   72      std::string param = move_hand.ToJson().dump();
   73      return ConstructMsg(LocoApiId::kMoveHandEndEffector, param);
   74  }
   75  inline msg::BoosterApiReqMsg CreateMoveHandEndEffectorMsg(
   76      const Posture &target_posture,
   77      int time_millis,
   78      HandIndex hand_index) {
   79      MoveHandEndEffectorParameter move_hand(target_posture, time_millis, hand_index);
   80      std::string param = move_hand.ToJson().dump();
   81      return ConstructMsg(LocoApiId::kMoveHandEndEffector, param);
   82  }
   83  inline msg::BoosterApiReqMsg CreateControlGripperMsg(
   84      const GripperMotionParameter &motion_param,
   85      GripperControlMode mode,
   86      HandIndex hand_index) {
   87      ControlGripperParameter control_gripper(motion_param, mode, hand_index);
   88      std::string param = control_gripper.ToJson().dump();
   89      return ConstructMsg(LocoApiId::kControlGripper, param);
   90  }
   91  inline msg::BoosterApiReqMsg CreateSwitchHandEndEffectorControlModeMsg(bool switch_on) {
   92      SwitchHandEndEffectorControlModeParameter switch_param(switch_on);
   93      std::string param = switch_param.ToJson().dump();
   94      return ConstructMsg(LocoApiId::kSwitchHandEndEffectorControlMode, param);
   95  }
   96  
   97  } // namespace booster_interface
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_interface/msg/booster_api_req_msg.hpp" | Preprocessor directive | Applies #include "booster_interface/msg/booster_api_req_msg.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;booster/robot/common/robot_shared.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/robot_shared.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;booster/robot/common/entities.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/entities.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;booster/robot/b1/b1_api_const.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_api_const.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/b1/b1_loco_api.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_interface { | Type, namespace or function declaration | Introduces namespace booster_interface {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | using namespace booster::robot::b1; | Type, namespace or function declaration | Introduces using namespace booster::robot::b1;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 | using namespace booster::robot; | Type, namespace or function declaration | Introduces using namespace booster::robot;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | inline msg::BoosterApiReqMsg ConstructMsg(LocoApiId api_id, std::string json_body) { | Call, signature or argument list | Uses ConstructMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ConstructMsg |
| 15 | msg::BoosterApiReqMsg msg; | Statement / continuation | Contributes msg::BoosterApiReqMsg msg; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | msg.api_id = static_cast&lt;int64_t&gt;(api_id); | Assignment / declaration | Sets or initializes state with msg.api_id = static_cast&lt;int64_t&gt;(api_id);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | msg.body = json_body; | Assignment / declaration | Sets or initializes state with msg.body = json_body;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | return msg; | Control transfer | Executes return msg; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | template &lt;LocoApiId api_id, typename ParameterType = void, typename... Args&gt; | Assignment / declaration | Sets or initializes state with template &lt;LocoApiId api_id, typename ParameterType = void, typename... Args&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | msg::BoosterApiReqMsg CreateMsg(Args &&...args) { | Call, signature or argument list | Uses CreateMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateMsg |
| 23 | if constexpr (std::is_same_v&lt;ParameterType, void&gt;) { | Call, signature or argument list | Uses constexpr in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | constexpr |
| 24 | return ConstructMsg(api_id, ""); | Control transfer | Executes return ConstructMsg(api_id, ""); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } else { | Statement / continuation | Contributes } else { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ParameterType param(std::forward&lt;Args&gt;(args)...); | Call, signature or argument list | Uses param in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | param |
| 27 | return ConstructMsg(api_id, param.ToJson().dump()); | Control transfer | Executes return ConstructMsg(api_id, param.ToJson().dump()); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | * @deprecated Legacy API – Use the newer template interface above instead. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | * This version is no longer actively maintained. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | inline msg::BoosterApiReqMsg CreateChangeModeMsg(booster::robot::RobotMode mode) { | Call, signature or argument list | Uses CreateChangeModeMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateChangeModeMsg |
| 36 | ChangeModeParameter change_mode(mode); | Call, signature or argument list | Uses change_mode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | change_mode |
| 37 | std::string param = change_mode.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string param = change_mode.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | return ConstructMsg(LocoApiId::kChangeMode, param); | Control transfer | Executes return ConstructMsg(LocoApiId::kChangeMode, param); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | inline msg::BoosterApiReqMsg CreateMoveMsg(float vx, float vy, float vyaw) { | Call, signature or argument list | Uses CreateMoveMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateMoveMsg |
| 41 | MoveParameter move(vx, vy, vyaw); | Call, signature or argument list | Uses move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move |
| 42 | std::string param = move.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string param = move.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | return ConstructMsg(LocoApiId::kMove, param); | Control transfer | Executes return ConstructMsg(LocoApiId::kMove, param); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | inline msg::BoosterApiReqMsg CreateRotateHeadMsg(float pitch, float yaw) { | Call, signature or argument list | Uses CreateRotateHeadMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateRotateHeadMsg |
| 46 | RotateHeadParameter head_ctrl(pitch, yaw); | Call, signature or argument list | Uses head_ctrl in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | head_ctrl |
| 47 | std::string param = head_ctrl.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string param = head_ctrl.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | return ConstructMsg(LocoApiId::kRotateHead, param); | Control transfer | Executes return ConstructMsg(LocoApiId::kRotateHead, param); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | inline msg::BoosterApiReqMsg CreateRotateHeadWithDirectionMsg(int pitch_direction, int yaw_direction) { | Call, signature or argument list | Uses CreateRotateHeadWithDirectionMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateRotateHeadWithDirectionMsg |
| 51 | RotateHeadWithDirectionParameter head_ctrl(pitch_direction, yaw_direction); | Call, signature or argument list | Uses head_ctrl in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | head_ctrl |
| 52 | std::string param = head_ctrl.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string param = head_ctrl.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | return ConstructMsg(LocoApiId::kRotateHeadWithDirection, param); | Control transfer | Executes return ConstructMsg(LocoApiId::kRotateHeadWithDirection, param); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | inline msg::BoosterApiReqMsg CreateWaveHandMsg(HandIndex hand_index, HandAction hand_action) { | Call, signature or argument list | Uses CreateWaveHandMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateWaveHandMsg |
| 56 | WaveHandParameter wave_hand(hand_index, hand_action); | Call, signature or argument list | Uses wave_hand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wave_hand |
| 57 | std::string body = wave_hand.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string body = wave_hand.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | return ConstructMsg(LocoApiId::kWaveHand, body); | Control transfer | Executes return ConstructMsg(LocoApiId::kWaveHand, body); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | inline msg::BoosterApiReqMsg CreateLieDownMsg() { | Call, signature or argument list | Uses CreateLieDownMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateLieDownMsg |
| 61 | return ConstructMsg(LocoApiId::kLieDown, ""); | Control transfer | Executes return ConstructMsg(LocoApiId::kLieDown, ""); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | inline msg::BoosterApiReqMsg CreateGetUpMsg() { | Call, signature or argument list | Uses CreateGetUpMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateGetUpMsg |
| 64 | return ConstructMsg(LocoApiId::kGetUp, ""); | Control transfer | Executes return ConstructMsg(LocoApiId::kGetUp, ""); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | inline msg::BoosterApiReqMsg CreateMoveHandEndEffectorWithAuxMsg( | Call, signature or argument list | Uses CreateMoveHandEndEffectorWithAuxMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateMoveHandEndEffectorWithAuxMsg |
| 67 | const Posture &target_posture, | Statement / continuation | Contributes const Posture &target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | const Posture &aux_posture, | Statement / continuation | Contributes const Posture &aux_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | int time_millis, | Statement / continuation | Contributes int time_millis, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | HandIndex hand_index) { | Statement / continuation | Contributes HandIndex hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | MoveHandEndEffectorParameter move_hand(target_posture, aux_posture, time_millis, hand_index); | Call, signature or argument list | Uses move_hand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move_hand |
| 72 | std::string param = move_hand.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string param = move_hand.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | return ConstructMsg(LocoApiId::kMoveHandEndEffector, param); | Control transfer | Executes return ConstructMsg(LocoApiId::kMoveHandEndEffector, param); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | inline msg::BoosterApiReqMsg CreateMoveHandEndEffectorMsg( | Call, signature or argument list | Uses CreateMoveHandEndEffectorMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateMoveHandEndEffectorMsg |
| 76 | const Posture &target_posture, | Statement / continuation | Contributes const Posture &target_posture, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | int time_millis, | Statement / continuation | Contributes int time_millis, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | HandIndex hand_index) { | Statement / continuation | Contributes HandIndex hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | MoveHandEndEffectorParameter move_hand(target_posture, time_millis, hand_index); | Call, signature or argument list | Uses move_hand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move_hand |
| 80 | std::string param = move_hand.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string param = move_hand.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | return ConstructMsg(LocoApiId::kMoveHandEndEffector, param); | Control transfer | Executes return ConstructMsg(LocoApiId::kMoveHandEndEffector, param); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | inline msg::BoosterApiReqMsg CreateControlGripperMsg( | Call, signature or argument list | Uses CreateControlGripperMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateControlGripperMsg |
| 84 | const GripperMotionParameter &motion_param, | Statement / continuation | Contributes const GripperMotionParameter &motion_param, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | GripperControlMode mode, | Statement / continuation | Contributes GripperControlMode mode, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | HandIndex hand_index) { | Statement / continuation | Contributes HandIndex hand_index) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | ControlGripperParameter control_gripper(motion_param, mode, hand_index); | Call, signature or argument list | Uses control_gripper in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | control_gripper |
| 88 | std::string param = control_gripper.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string param = control_gripper.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | return ConstructMsg(LocoApiId::kControlGripper, param); | Control transfer | Executes return ConstructMsg(LocoApiId::kControlGripper, param); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | inline msg::BoosterApiReqMsg CreateSwitchHandEndEffectorControlModeMsg(bool switch_on) { | Call, signature or argument list | Uses CreateSwitchHandEndEffectorControlModeMsg in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateSwitchHandEndEffectorControlModeMsg |
| 92 | SwitchHandEndEffectorControlModeParameter switch_param(switch_on); | Call, signature or argument list | Uses switch_param in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | switch_param |
| 93 | std::string param = switch_param.ToJson().dump(); | Assignment / declaration | Sets or initializes state with std::string param = switch_param.ToJson().dump();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | return ConstructMsg(LocoApiId::kSwitchHandEndEffectorControlMode, param); | Control transfer | Executes return ConstructMsg(LocoApiId::kSwitchHandEndEffectorControlMode, param); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | } // namespace booster_interface | Statement / continuation | Contributes } // namespace booster_interface to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8d2fcf11be7d9a"></a>

#### 10.4 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/BoosterApiReqMsg.msg

- Package and format booster_interface · text · mode depends on caller. 2 lines.
- Role BoosterApiReqMsg — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by [Booster_T2/python/tests/test_sdk_contract.py](part_077.md#f-2021e1e0364539).

**Original source with line numbers**

```text
    1  int64 api_id
    2  string body
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | int64 api_id | ROS interface declaration | Contributes int64 api_id to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | string body | ROS interface declaration | Contributes string body to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-938ab7ed8aaad0"></a>

#### 10.5 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/BoosterApiRespMsg.msg

- Package and format booster_interface · text · mode depends on caller. 2 lines.
- Role BoosterApiRespMsg — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by [Booster_T2/python/tests/test_sdk_contract.py](part_077.md#f-2021e1e0364539).

**Original source with line numbers**

```text
    1  int64 status
    2  string body
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | int64 status | ROS interface declaration | Contributes int64 status to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | string body | ROS interface declaration | Contributes string body to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-06924556d54e02"></a>

#### 10.6 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ButtonEventMsg.msg

- Package and format booster_interface · text · mode depends on caller. 14 lines.
- Role ButtonEventMsg — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  # constants
    2  int8 PRESS_DOWN=0
    3  int8 PRESS_UP=1
    4  int8 SINGLE_CLICK=0
    5  int8 DOUBLE_CLICK=1
    6  int8 TRIPLE_CLICK=0
    7  int8 LONG_PRESS_START=1
    8  int8 LONG_PRESS_HOLD=0
    9  int8 LONG_PRESS_END=1
   10  
   11  
   12  # fields
   13  int8 event
   14  int32 button
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # constants | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | int8 PRESS_DOWN=0 | ROS interface declaration | Contributes int8 PRESS_DOWN=0 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | int8 PRESS_UP=1 | ROS interface declaration | Contributes int8 PRESS_UP=1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | int8 SINGLE_CLICK=0 | ROS interface declaration | Contributes int8 SINGLE_CLICK=0 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | int8 DOUBLE_CLICK=1 | ROS interface declaration | Contributes int8 DOUBLE_CLICK=1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 6 | int8 TRIPLE_CLICK=0 | ROS interface declaration | Contributes int8 TRIPLE_CLICK=0 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 7 | int8 LONG_PRESS_START=1 | ROS interface declaration | Contributes int8 LONG_PRESS_START=1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 8 | int8 LONG_PRESS_HOLD=0 | ROS interface declaration | Contributes int8 LONG_PRESS_HOLD=0 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 9 | int8 LONG_PRESS_END=1 | ROS interface declaration | Contributes int8 LONG_PRESS_END=1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | # fields | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | int8 event | ROS interface declaration | Contributes int8 event to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 14 | int32 button | ROS interface declaration | Contributes int32 button to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-43acc72e5ce37a"></a>

#### 10.7 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/FallDownState.msg

- Package and format booster_interface · text · mode depends on caller. 7 lines.
- Role FallDownState — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  uint32 IS_READY=0
    2  uint32 IS_FALLING=1
    3  uint32 HAS_FALLEN=2
    4  uint32 IS_GETTING_UP=3
    5  
    6  uint32 fall_down_state
    7  bool is_recovery_available
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | uint32 IS_READY=0 | ROS interface declaration | Contributes uint32 IS_READY=0 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | uint32 IS_FALLING=1 | ROS interface declaration | Contributes uint32 IS_FALLING=1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | uint32 HAS_FALLEN=2 | ROS interface declaration | Contributes uint32 HAS_FALLEN=2 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | uint32 IS_GETTING_UP=3 | ROS interface declaration | Contributes uint32 IS_GETTING_UP=3 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | uint32 fall_down_state | ROS interface declaration | Contributes uint32 fall_down_state to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 7 | bool is_recovery_available | ROS interface declaration | Contributes bool is_recovery_available to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-40ccda7c399269"></a>

#### 10.8 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandActionStatus.msg

- Package and format booster_interface · text · mode depends on caller. 1 lines.
- Role HandActionStatus — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  uint32 hand_action
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | uint32 hand_action | ROS interface declaration | Contributes uint32 hand_action to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-b106a121b904d3"></a>

#### 10.9 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandCommand.msg

- Package and format booster_interface · text · mode depends on caller. 4 lines.
- Role HandCommand — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  HandParam[] hand_param
    2  int32 force_mode
    3  int32 hand_index
    4  int32 hand_type
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | HandParam[] hand_param | ROS interface declaration | Contributes HandParam[] hand_param to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | int32 force_mode | ROS interface declaration | Contributes int32 force_mode to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | int32 hand_index | ROS interface declaration | Contributes int32 hand_index to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | int32 hand_type | ROS interface declaration | Contributes int32 hand_type to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-de6894600356f8"></a>

#### 10.10 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandDdsMsg.msg

- Package and format booster_interface · text · mode depends on caller. 1 lines.
- Role HandDdsMsg — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  HandCommand[] hands_vec
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | HandCommand[] hands_vec | ROS interface declaration | Contributes HandCommand[] hands_vec to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-8bc5814ed8dcff"></a>

#### 10.11 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/HandParam.msg

- Package and format booster_interface · text · mode depends on caller. 4 lines.
- Role HandParam — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  int32 angle
    2  int32 force
    3  int32 speed
    4  int32 seq
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | int32 angle | ROS interface declaration | Contributes int32 angle to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | int32 force | ROS interface declaration | Contributes int32 force to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | int32 speed | ROS interface declaration | Contributes int32 speed to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | int32 seq | ROS interface declaration | Contributes int32 seq to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-28fbf728f5354a"></a>

#### 10.12 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ImuState.msg

- Package and format booster_interface · text · mode depends on caller. 6 lines.
- Role ImuState — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  # 欧拉角信息（0 -> roll ,0 -> pitch ,0 -> yaw）
    2  float32[3] rpy
    3  # 角速度信息（0 -> x ,0 -> y ,0 -> z）
    4  float32[3] gyro
    5  # 加速度信息（0 -> x ,0 -> y ,0 -> z）
    6  float32[3] acc
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # 欧拉角信息（0 -&gt; roll ,0 -&gt; pitch ,0 -&gt; yaw） | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | float32[3] rpy | ROS interface declaration | Contributes float32[3] rpy to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | # 角速度信息（0 -&gt; x ,0 -&gt; y ,0 -&gt; z） | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | float32[3] gyro | ROS interface declaration | Contributes float32[3] gyro to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | # 加速度信息（0 -&gt; x ,0 -&gt; y ,0 -&gt; z） | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | float32[3] acc | ROS interface declaration | Contributes float32[3] acc to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-0439330f2d3d7d"></a>

#### 10.13 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/LowCmd.msg

- Package and format booster_interface · text · mode depends on caller. 8 lines.
- Role LowCmd — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  # constants
    2  int8 CMD_TYPE_PARALLEL=0
    3  int8 CMD_TYPE_SERIAL=1
    4  
    5  # fields
    6  # use CMD_TYPE_PARALLEL or CMD_TYPE_SERIAL
    7  int8 cmd_type
    8  MotorCmd[] motor_cmd
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # constants | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | int8 CMD_TYPE_PARALLEL=0 | ROS interface declaration | Contributes int8 CMD_TYPE_PARALLEL=0 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | int8 CMD_TYPE_SERIAL=1 | ROS interface declaration | Contributes int8 CMD_TYPE_SERIAL=1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | # fields | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | # use CMD_TYPE_PARALLEL or CMD_TYPE_SERIAL | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | int8 cmd_type | ROS interface declaration | Contributes int8 cmd_type to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 8 | MotorCmd[] motor_cmd | ROS interface declaration | Contributes MotorCmd[] motor_cmd to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-11545069c0daa6"></a>

#### 10.14 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/LowState.msg

- Package and format booster_interface · text · mode depends on caller. 3 lines.
- Role LowState — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  ImuState imu_state
    2  MotorState[] motor_state_parallel
    3  MotorState[] motor_state_serial
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | ImuState imu_state | ROS interface declaration | Contributes ImuState imu_state to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | MotorState[] motor_state_parallel | ROS interface declaration | Contributes MotorState[] motor_state_parallel to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | MotorState[] motor_state_serial | ROS interface declaration | Contributes MotorState[] motor_state_serial to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-9df5b9e1d60e57"></a>

#### 10.15 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/MotorCmd.msg

- Package and format booster_interface · text · mode depends on caller. 7 lines.
- Role MotorCmd — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  int8 mode
    2  float32 q
    3  float32 dq
    4  float32 tau
    5  float32 kp
    6  float32 kd
    7  float32 weight
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | int8 mode | ROS interface declaration | Contributes int8 mode to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | float32 q | ROS interface declaration | Contributes float32 q to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | float32 dq | ROS interface declaration | Contributes float32 dq to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | float32 tau | ROS interface declaration | Contributes float32 tau to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | float32 kp | ROS interface declaration | Contributes float32 kp to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 6 | float32 kd | ROS interface declaration | Contributes float32 kd to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 7 | float32 weight | ROS interface declaration | Contributes float32 weight to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-9e971872a83e5e"></a>

#### 10.16 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/MotorState.msg

- Package and format booster_interface · text · mode depends on caller. 11 lines.
- Role MotorState — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  int8 mode
    2  float32 q
    3  float32 dq
    4  float32 ddq
    5  float32 tau_est
    6  # 电机温度信息：类型：int8_t ，可按照实际数值显示（范围：-100 - 150）。
    7  int8 temperature
    8  # 电机丢包信息：可按照实际数值显示（范围：0-9999999999）。
    9  uint32 lost
   10  # 当前电机通信频率+电机错误标志位：（数组：0-电机错误标志位（范围：0-255，可按照实际数值显示），1-当前电机通信频率（范围：0-800，可按照实际数值显示））
   11  uint32[2] reserve
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | int8 mode | ROS interface declaration | Contributes int8 mode to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | float32 q | ROS interface declaration | Contributes float32 q to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | float32 dq | ROS interface declaration | Contributes float32 dq to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | float32 ddq | ROS interface declaration | Contributes float32 ddq to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | float32 tau_est | ROS interface declaration | Contributes float32 tau_est to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 6 | # 电机温度信息：类型：int8_t ，可按照实际数值显示（范围：-100 - 150）。 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | int8 temperature | ROS interface declaration | Contributes int8 temperature to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 8 | # 电机丢包信息：可按照实际数值显示（范围：0-9999999999）。 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | uint32 lost | ROS interface declaration | Contributes uint32 lost to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 10 | # 当前电机通信频率+电机错误标志位：（数组：0-电机错误标志位（范围：0-255，可按照实际数值显示），1-当前电机通信频率（范围：0-800，可按照实际数值显示）） | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | uint32[2] reserve | ROS interface declaration | Contributes uint32[2] reserve to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-e62d0646cdfbbf"></a>

#### 10.17 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/Odometer.msg

- Package and format booster_interface · text · mode depends on caller. 3 lines.
- Role Odometer — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  float32 x
    2  float32 y
    3  float32 theta
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | float32 x | ROS interface declaration | Contributes float32 x to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | float32 y | ROS interface declaration | Contributes float32 y to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | float32 theta | ROS interface declaration | Contributes float32 theta to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-27f15e37addb46"></a>

#### 10.18 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/ProneBodyControlStatus.msg

- Package and format booster_interface · text · mode depends on caller. 1 lines.
- Role ProneBodyControlStatus — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  int32 posture
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | int32 posture | ROS interface declaration | Contributes int32 posture to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-a0990bc13572ca"></a>

#### 10.19 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RawBytesMsg.msg

- Package and format booster_interface · text · mode depends on caller. 1 lines.
- Role RawBytesMsg — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  char[] msg
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | char[] msg | ROS interface declaration | Contributes char[] msg to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-a7eb192bbbc02f"></a>

#### 10.20 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RemoteControllerState.msg

- Package and format booster_interface · text · mode depends on caller. 28 lines.
- Role RemoteControllerState — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  uint32 event  # SDL_EventType, value reference from SDL2/SDL_events.h
    2  float32 lx # left stick horizontal direction, push left to -1, push right to 1
    3  float32 ly # left stick vertical direction, push front to -1, push back to 1
    4  float32 rx # right stick horizontal direction, push left to -1, push right to 1
    5  float32 ry # right stick vertical direction, push front to -1, push back to 1
    6  bool a
    7  bool b
    8  bool x
    9  bool y
   10  bool lb
   11  bool rb
   12  bool lt
   13  bool rt
   14  bool ls
   15  bool rs
   16  bool back
   17  bool start
   18  
   19  bool hat_c # Hat centered
   20  bool hat_u # Hat up
   21  bool hat_d # Hat down
   22  bool hat_l # Hat left
   23  bool hat_r # Hat right
   24  bool hat_lu # Hat left up
   25  bool hat_ld # Hat left down
   26  bool hat_ru # Hat right up
   27  bool hat_rd # Hat right down
   28  uint8 hat_pos # Hat position, value reference from SDL2/SDL_joystick.h
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | uint32 event  # SDL_EventType, value reference from SDL2/SDL_events.h | ROS interface declaration | Contributes uint32 event # SDL_EventType, value reference from SDL2/SDL_events.h to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | float32 lx # left stick horizontal direction, push left to -1, push right to 1 | ROS interface declaration | Contributes float32 lx # left stick horizontal direction, push left to -1, push right to 1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | float32 ly # left stick vertical direction, push front to -1, push back to 1 | ROS interface declaration | Contributes float32 ly # left stick vertical direction, push front to -1, push back to 1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | float32 rx # right stick horizontal direction, push left to -1, push right to 1 | ROS interface declaration | Contributes float32 rx # right stick horizontal direction, push left to -1, push right to 1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | float32 ry # right stick vertical direction, push front to -1, push back to 1 | ROS interface declaration | Contributes float32 ry # right stick vertical direction, push front to -1, push back to 1 to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 6 | bool a | ROS interface declaration | Contributes bool a to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 7 | bool b | ROS interface declaration | Contributes bool b to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 8 | bool x | ROS interface declaration | Contributes bool x to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 9 | bool y | ROS interface declaration | Contributes bool y to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 10 | bool lb | ROS interface declaration | Contributes bool lb to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 11 | bool rb | ROS interface declaration | Contributes bool rb to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 12 | bool lt | ROS interface declaration | Contributes bool lt to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 13 | bool rt | ROS interface declaration | Contributes bool rt to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 14 | bool ls | ROS interface declaration | Contributes bool ls to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 15 | bool rs | ROS interface declaration | Contributes bool rs to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 16 | bool back | ROS interface declaration | Contributes bool back to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 17 | bool start | ROS interface declaration | Contributes bool start to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | bool hat_c # Hat centered | ROS interface declaration | Contributes bool hat_c # Hat centered to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 20 | bool hat_u # Hat up | ROS interface declaration | Contributes bool hat_u # Hat up to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 21 | bool hat_d # Hat down | ROS interface declaration | Contributes bool hat_d # Hat down to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 22 | bool hat_l # Hat left | ROS interface declaration | Contributes bool hat_l # Hat left to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 23 | bool hat_r # Hat right | ROS interface declaration | Contributes bool hat_r # Hat right to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 24 | bool hat_lu # Hat left up | ROS interface declaration | Contributes bool hat_lu # Hat left up to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 25 | bool hat_ld # Hat left down | ROS interface declaration | Contributes bool hat_ld # Hat left down to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 26 | bool hat_ru # Hat right up | ROS interface declaration | Contributes bool hat_ru # Hat right up to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 27 | bool hat_rd # Hat right down | ROS interface declaration | Contributes bool hat_rd # Hat right down to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 28 | uint8 hat_pos # Hat position, value reference from SDL2/SDL_joystick.h | ROS interface declaration | Contributes uint8 hat_pos # Hat position, value reference from SDL2/SDL_joystick.h to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-c1aca074b85ed2"></a>

#### 10.21 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RobotReplayTrajID.msg

- Package and format booster_interface · text · mode depends on caller. 1 lines.
- Role RobotReplayTrajID — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  string id
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | string id | ROS interface declaration | Contributes string id to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-355d9d30af3a21"></a>

#### 10.22 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/RobotStatesMsg.msg

- Package and format booster_interface · text · mode depends on caller. 5 lines.
- Role RobotStatesMsg — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  
    2  #fields
    3  int32 current_mode
    4  int32 current_body_control
    5  int32[] current_actions
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2 | #fields | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | int32 current_mode | ROS interface declaration | Contributes int32 current_mode to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | int32 current_body_control | ROS interface declaration | Contributes int32 current_body_control to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | int32[] current_actions | ROS interface declaration | Contributes int32[] current_actions to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-78d3d192d2cfa2"></a>

#### 10.23 Booster_T2/ros2_ws/src/booster_ros2_interface/msg/Subtitle.msg

- Package and format booster_interface · text · mode depends on caller. 8 lines.
- Role Subtitle — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  string magic_number
    2  string text
    3  string language
    4  string user_id  # Indicates the source of the subtitle. If it's from the robot, it will be the fixed value "BoosterRobot". Otherwise, it represents a human and may be a random string.
    5  int32 seq  # subtitle sequence
    6  bool definite  # Indicates whether the subtitle is a complete sentence.
    7  bool paragraph  # Indicates whether the subtitle is a complete paragraph.
    8  int32 round_id
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | string magic_number | ROS interface declaration | Contributes string magic_number to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | string text | ROS interface declaration | Contributes string text to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | string language | ROS interface declaration | Contributes string language to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | string user_id  # Indicates the source of the subtitle. If it's from the robot, it will be the fixed value "BoosterRobot". Otherwise, it represents a human and may be a random string. | ROS interface declaration | Contributes string user_id # Indicates the source of the subtitle. If it's from the robot, it will be the fixed value "BoosterRobot". Otherwise, it represen… to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | int32 seq  # subtitle sequence | ROS interface declaration | Contributes int32 seq # subtitle sequence to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 6 | bool definite  # Indicates whether the subtitle is a complete sentence. | ROS interface declaration | Contributes bool definite # Indicates whether the subtitle is a complete sentence. to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 7 | bool paragraph  # Indicates whether the subtitle is a complete paragraph. | ROS interface declaration | Contributes bool paragraph # Indicates whether the subtitle is a complete paragraph. to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 8 | int32 round_id | ROS interface declaration | Contributes int32 round_id to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-74fb3b6e90b828"></a>

#### 10.24 Booster_T2/ros2_ws/src/booster_ros2_interface/package.xml

- Package and format booster_interface · xml · mode depends on caller. 20 lines.
- Role ROS package metadata and dependency declaration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
    3  <package format="3">
    4    <name>booster_interface</name>
    5    <version>0.0.0</version>
    6    <description>TODO: Package description</description>
    7    <maintainer email="wuyuanye@boosterobotics.com">leo</maintainer>
    8    <license>TODO: License declaration</license>
    9  
   10    <buildtool_depend>ament_cmake</buildtool_depend>
   11    <build_depend>rosidl_default_generators</build_depend>
   12    <depend>rclcpp</depend>
   13    <exec_depend>rosidl_default_runtime</exec_depend>
   14    <member_of_group>rosidl_interface_packages</member_of_group>
   15  
   16    <export>
   17      <build_type>ament_cmake</build_type>
   18    </export>
   19  
   20  </package>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?&gt; | Statement / continuation | Contributes &lt;?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | &lt;package format="3"&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |
| 4 | &lt;name&gt;booster_interface&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 5 | &lt;version&gt;0.0.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 6 | &lt;description&gt;TODO: Package description&lt;/description&gt; | Markup element | Defines or closes the description element. | Parsed by the owning manifest, model or markup loader. | description |
| 7 | &lt;maintainer email="wuyuanye@boosterobotics.com"&gt;leo&lt;/maintainer&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 8 | &lt;license&gt;TODO: License declaration&lt;/license&gt; | Markup element | Defines or closes the license element. | Parsed by the owning manifest, model or markup loader. | license |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | &lt;buildtool_depend&gt;ament_cmake&lt;/buildtool_depend&gt; | Markup element | Defines or closes the buildtool_depend element. | Parsed by the owning manifest, model or markup loader. | buildtool_depend |
| 11 | &lt;build_depend&gt;rosidl_default_generators&lt;/build_depend&gt; | Markup element | Defines or closes the build_depend element. | Parsed by the owning manifest, model or markup loader. | build_depend |
| 12 | &lt;depend&gt;rclcpp&lt;/depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 13 | &lt;exec_depend&gt;rosidl_default_runtime&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 14 | &lt;member_of_group&gt;rosidl_interface_packages&lt;/member_of_group&gt; | Markup element | Defines or closes the member_of_group element. | Parsed by the owning manifest, model or markup loader. | member_of_group |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | &lt;export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 17 | &lt;build_type&gt;ament_cmake&lt;/build_type&gt; | Markup element | Defines or closes the build_type element. | Parsed by the owning manifest, model or markup loader. | build_type |
| 18 | &lt;/export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | &lt;/package&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |

<a id="f-cfb24e0496c059"></a>

#### 10.25 Booster_T2/ros2_ws/src/booster_ros2_interface/srv/AgentService.srv

- Package and format booster_interface · text · mode depends on caller. 3 lines.
- Role AgentService — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  string body
    2  ---
    3  string body
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | string body | ROS interface declaration | Contributes string body to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | --- | ROS interface declaration | Contributes --- to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | string body | ROS interface declaration | Contributes string body to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-b4569e7927d16f"></a>

#### 10.26 Booster_T2/ros2_ws/src/booster_ros2_interface/srv/RpcService.srv

- Package and format booster_interface · text · mode depends on caller. 4 lines.
- Role RpcService — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by [Booster_T2/python/tests/test_sdk_contract.py](part_077.md#f-2021e1e0364539).

**Original source with line numbers**

```text
    1  booster_interface/BoosterApiReqMsg msg
    2  ---
    3  booster_interface/BoosterApiRespMsg msg
    4  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | booster_interface/BoosterApiReqMsg msg | ROS interface declaration | Contributes booster_interface/BoosterApiReqMsg msg to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | --- | ROS interface declaration | Contributes --- to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | booster_interface/BoosterApiRespMsg msg | ROS interface declaration | Contributes booster_interface/BoosterApiRespMsg msg to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |


### Source group booster_msgs

<a id="f-a2810e9c65489b"></a>

#### 10.27 Booster_T2/ros2_ws/src/booster_sdk_msgs/CMakeLists.txt

- Package and format booster_msgs · cmake · hardware-facing or SDK; inspect gates. 23 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cmake
    1  cmake_minimum_required(VERSION 3.8)
    2  project(booster_msgs)
    3  
    4  # ROS 2 definitions of the Booster SDK's own DDS types (booster_msgs::msg::dds_::*,
    5  # booster_msgs::audio::dds_::*), so ROS 2 nodes can talk to the robot's audio
    6  # service exactly like libbooster_robotics_sdk.a does. See README.md.
    7  find_package(ament_cmake REQUIRED)
    8  find_package(rosidl_default_generators REQUIRED)
    9  
   10  # The audio types live in the IDL module booster_msgs::audio (not ::msg), which
   11  # only the .idl route preserves. rosidl_generator_rs (if installed) accepts
   12  # msg/srv/action folders only, and Rust bindings are not needed here.
   13  list(FILTER AMENT_EXTENSIONS_rosidl_generate_idl_interfaces EXCLUDE REGEX "rosidl_generator_rs")
   14  
   15  rosidl_generate_interfaces(${PROJECT_NAME}
   16    "msg/RpcReqMsg.msg"
   17    "msg/RpcRespMsg.msg"
   18    "audio/AudioTopicHeader.idl"
   19    "audio/AudioCaptureFrameTopic.idl"
   20  )
   21  
   22  ament_export_dependencies(rosidl_default_runtime)
   23  ament_package()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | cmake_minimum_required(VERSION 3.8) | CMake command / argument | Contributes cmake_minimum_required(VERSION 3.8) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 2 | project(booster_msgs) | CMake command / argument | Contributes project(booster_msgs) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | # ROS 2 definitions of the Booster SDK's own DDS types (booster_msgs::msg::dds_::*, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | # booster_msgs::audio::dds_::*), so ROS 2 nodes can talk to the robot's audio | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | # service exactly like libbooster_robotics_sdk.a does. See README.md. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | find_package(ament_cmake REQUIRED) | CMake command / argument | Contributes find_package(ament_cmake REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 8 | find_package(rosidl_default_generators REQUIRED) | CMake command / argument | Contributes find_package(rosidl_default_generators REQUIRED) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | # The audio types live in the IDL module booster_msgs::audio (not ::msg), which | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | # only the .idl route preserves. rosidl_generator_rs (if installed) accepts | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | # msg/srv/action folders only, and Rust bindings are not needed here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | list(FILTER AMENT_EXTENSIONS_rosidl_generate_idl_interfaces EXCLUDE REGEX "rosidl_generator_rs") | CMake command / argument | Contributes list(FILTER AMENT_EXTENSIONS_rosidl_generate_idl_interfaces EXCLUDE REGEX "rosidl_generator_rs") to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | rosidl_generate_interfaces(${PROJECT_NAME} | CMake command / argument | Contributes rosidl_generate_interfaces(${PROJECT_NAME} to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 16 | "msg/RpcReqMsg.msg" | CMake command / argument | Contributes "msg/RpcReqMsg.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 17 | "msg/RpcRespMsg.msg" | CMake command / argument | Contributes "msg/RpcRespMsg.msg" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 18 | "audio/AudioTopicHeader.idl" | CMake command / argument | Contributes "audio/AudioTopicHeader.idl" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 19 | "audio/AudioCaptureFrameTopic.idl" | CMake command / argument | Contributes "audio/AudioCaptureFrameTopic.idl" to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 20 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | ament_export_dependencies(rosidl_default_runtime) | CMake command / argument | Contributes ament_export_dependencies(rosidl_default_runtime) to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |
| 23 | ament_package() | CMake command / argument | Contributes ament_package() to target, dependency or install configuration. | Evaluated during configuration or applied during build/install. | CMake target or input |

<a id="f-e85e122ca4d720"></a>

#### 10.28 Booster_T2/ros2_ws/src/booster_sdk_msgs/audio/AudioCaptureFrameTopic.idl

- Package and format booster_msgs · text · hardware-facing or SDK; inspect gates. 22 lines.
- Role AudioCaptureFrameTopic — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References [Booster_T2/ros2_ws/src/booster_sdk_msgs/audio/AudioTopicHeader.idl](#f-3a775a4a0477e4).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  #include "booster_msgs/audio/AudioTopicHeader.idl"
    2  
    3  module booster_msgs {
    4    module audio {
    5      struct AudioCaptureFrameTopic {
    6        booster_msgs::audio::AudioTopicHeader header;
    7        int64 frame_seq;
    8        boolean raw_valid;
    9        int32 raw_sample_rate_hz;
   10        int32 raw_channels;
   11        int32 raw_bits_per_sample;
   12        int32 raw_frame_samples_per_channel;
   13        sequence<int16> raw_pcm;
   14        boolean naec_valid;
   15        int32 naec_sample_rate_hz;
   16        int32 naec_channels;
   17        int32 naec_bits_per_sample;
   18        int32 naec_frame_samples_per_channel;
   19        sequence<int16> naec_pcm;
   20      };
   21    };
   22  };
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_msgs/audio/AudioTopicHeader.idl" | Preprocessor directive | Applies #include "booster_msgs/audio/AudioTopicHeader.idl" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | module booster_msgs { | ROS interface declaration | Contributes module booster_msgs { to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | module audio { | ROS interface declaration | Contributes module audio { to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | struct AudioCaptureFrameTopic { | ROS interface declaration | Contributes struct AudioCaptureFrameTopic { to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 6 | booster_msgs::audio::AudioTopicHeader header; | Configuration field | Sets booster_msgs to :audio::AudioTopicHeader header;. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | int64 frame_seq; | ROS interface declaration | Contributes int64 frame_seq; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 8 | boolean raw_valid; | ROS interface declaration | Contributes boolean raw_valid; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 9 | int32 raw_sample_rate_hz; | ROS interface declaration | Contributes int32 raw_sample_rate_hz; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 10 | int32 raw_channels; | ROS interface declaration | Contributes int32 raw_channels; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 11 | int32 raw_bits_per_sample; | ROS interface declaration | Contributes int32 raw_bits_per_sample; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 12 | int32 raw_frame_samples_per_channel; | ROS interface declaration | Contributes int32 raw_frame_samples_per_channel; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 13 | sequence&lt;int16&gt; raw_pcm; | ROS interface declaration | Contributes sequence&lt;int16&gt; raw_pcm; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 14 | boolean naec_valid; | ROS interface declaration | Contributes boolean naec_valid; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 15 | int32 naec_sample_rate_hz; | ROS interface declaration | Contributes int32 naec_sample_rate_hz; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 16 | int32 naec_channels; | ROS interface declaration | Contributes int32 naec_channels; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 17 | int32 naec_bits_per_sample; | ROS interface declaration | Contributes int32 naec_bits_per_sample; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 18 | int32 naec_frame_samples_per_channel; | ROS interface declaration | Contributes int32 naec_frame_samples_per_channel; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 19 | sequence&lt;int16&gt; naec_pcm; | ROS interface declaration | Contributes sequence&lt;int16&gt; naec_pcm; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3a775a4a0477e4"></a>

#### 10.29 Booster_T2/ros2_ws/src/booster_sdk_msgs/audio/AudioTopicHeader.idl

- Package and format booster_msgs · text · hardware-facing or SDK; inspect gates. 11 lines.
- Role AudioTopicHeader — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_sdk_msgs/audio/AudioCaptureFrameTopic.idl](#f-e85e122ca4d720).

**Original source with line numbers**

```text
    1  module booster_msgs {
    2    module audio {
    3      struct AudioTopicHeader {
    4        string client_id;
    5        string request_id;
    6        uint32 session_type;
    7        int64 session_id;
    8        int64 timestamp_ms;
    9      };
   10    };
   11  };
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | module booster_msgs { | ROS interface declaration | Contributes module booster_msgs { to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | module audio { | ROS interface declaration | Contributes module audio { to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | struct AudioTopicHeader { | ROS interface declaration | Contributes struct AudioTopicHeader { to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 4 | string client_id; | ROS interface declaration | Contributes string client_id; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 5 | string request_id; | ROS interface declaration | Contributes string request_id; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 6 | uint32 session_type; | ROS interface declaration | Contributes uint32 session_type; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 7 | int64 session_id; | ROS interface declaration | Contributes int64 session_id; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 8 | int64 timestamp_ms; | ROS interface declaration | Contributes int64 timestamp_ms; to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 9 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1e1dec61d79f03"></a>

#### 10.30 Booster_T2/ros2_ws/src/booster_sdk_msgs/msg/RpcReqMsg.msg

- Package and format booster_msgs · text · hardware-facing or SDK; inspect gates. 3 lines.
- Role RpcReqMsg — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  string uuid
    2  string header
    3  string body
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | string uuid | ROS interface declaration | Contributes string uuid to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | string header | ROS interface declaration | Contributes string header to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | string body | ROS interface declaration | Contributes string body to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-c4869eb34ea088"></a>

#### 10.31 Booster_T2/ros2_ws/src/booster_sdk_msgs/msg/RpcRespMsg.msg

- Package and format booster_msgs · text · hardware-facing or SDK; inspect gates. 3 lines.
- Role RpcRespMsg — ROS 2 node, interface, configuration or launch support.
- Entry Interface generation.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```text
    1  string uuid
    2  string header
    3  string body
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | string uuid | ROS interface declaration | Contributes string uuid to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 2 | string header | ROS interface declaration | Contributes string header to the generated interface layout. | Compiled into message and service bindings. | Interface generator |
| 3 | string body | ROS interface declaration | Contributes string body to the generated interface layout. | Compiled into message and service bindings. | Interface generator |

<a id="f-4f2bdcedc3aacf"></a>

#### 10.32 Booster_T2/ros2_ws/src/booster_sdk_msgs/package.xml

- Package and format booster_msgs · xml · hardware-facing or SDK; inspect gates. 18 lines.
- Role ROS package metadata and dependency declaration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
    3  <package format="3">
    4    <name>booster_msgs</name>
    5    <version>0.1.0</version>
    6    <description>ROS 2 definitions of the Booster SDK RPC envelope and audio capture types (wire-identical to libbooster_robotics_sdk.a)</description>
    7    <maintainer email="member1@example.com">member1</maintainer>
    8    <license>Proprietary</license>
    9  
   10    <buildtool_depend>ament_cmake</buildtool_depend>
   11    <build_depend>rosidl_default_generators</build_depend>
   12    <exec_depend>rosidl_default_runtime</exec_depend>
   13    <member_of_group>rosidl_interface_packages</member_of_group>
   14  
   15    <export>
   16      <build_type>ament_cmake</build_type>
   17    </export>
   18  </package>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?&gt; | Statement / continuation | Contributes &lt;?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | &lt;package format="3"&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |
| 4 | &lt;name&gt;booster_msgs&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 5 | &lt;version&gt;0.1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 6 | &lt;description&gt;ROS 2 definitions of the Booster SDK RPC envelope and audio capture types (wire-identical to libbooster_robotics_sdk.a)&lt;/description&gt; | Markup element | Defines or closes the description element. | Parsed by the owning manifest, model or markup loader. | description |
| 7 | &lt;maintainer email="member1@example.com"&gt;member1&lt;/maintainer&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 8 | &lt;license&gt;Proprietary&lt;/license&gt; | Markup element | Defines or closes the license element. | Parsed by the owning manifest, model or markup loader. | license |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | &lt;buildtool_depend&gt;ament_cmake&lt;/buildtool_depend&gt; | Markup element | Defines or closes the buildtool_depend element. | Parsed by the owning manifest, model or markup loader. | buildtool_depend |
| 11 | &lt;build_depend&gt;rosidl_default_generators&lt;/build_depend&gt; | Markup element | Defines or closes the build_depend element. | Parsed by the owning manifest, model or markup loader. | build_depend |
| 12 | &lt;exec_depend&gt;rosidl_default_runtime&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 13 | &lt;member_of_group&gt;rosidl_interface_packages&lt;/member_of_group&gt; | Markup element | Defines or closes the member_of_group element. | Parsed by the owning manifest, model or markup loader. | member_of_group |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | &lt;export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 16 | &lt;build_type&gt;ament_cmake&lt;/build_type&gt; | Markup element | Defines or closes the build_type element. | Parsed by the owning manifest, model or markup loader. | build_type |
| 17 | &lt;/export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 18 | &lt;/package&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |


### Source group booster_t2_bringup

<a id="f-fe771279b14b1d"></a>

#### 10.33 Booster_T2/ros2_ws/src/booster_t2_bringup/booster_t2_bringup/__init__.py

- Package and format booster_t2_bringup · python · mode depends on caller. 0 lines.
- Role init — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |

<a id="f-b1c30a4853f325"></a>

#### 10.34 Booster_T2/ros2_ws/src/booster_t2_bringup/launch/full_system.launch.py

- Package and format booster_t2_bringup · python · mode depends on caller. 79 lines.
- Role ROS launch graph for full system.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions assemble L13, generate_launch_description L59, value L14, include L17.

**Original source with line numbers**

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

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Start a single simulation or physical observation graph.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription, OpaqueFunction | Python import | from launch.actions import DeclareLaunchArgument, GroupAction, IncludeLaunchDescription, OpaqueFunction | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch.launch_description_sources import PythonLaunchDescriptionSource | Python import | from launch.launch_description_sources import PythonLaunchDescriptionSource | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch_ros.actions import Node, SetRemap | Python import | from launch_ros.actions import Node, SetRemap | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | def assemble(context): | Function definition | Binds assemble with arguments context . | Defines the callable during module or class initialization; body runs on invocation. | assemble |
| 14 | def value(name): | Function definition | Binds value with arguments name . | Defines the callable during module or class initialization; body runs on invocation. | value |
| 15 | return LaunchConfiguration(name).perform(context) | Return | Exits with LaunchConfiguration(name).perform(context). | Control and any result return to the caller. | Caller |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | def include(package, file, **arguments): | Function definition | Binds include with arguments package, file, **arguments . | Defines the callable during module or class initialization; body runs on invocation. | include |
| 18 | launch = Path(get_package_share_directory(package)) / "launch" / file | Assignment / annotation | Updates launch from Path(get_package_share_directory(package)) / 'launch' / file. | Evaluated in assemble.include; state changes may affect later calls. | launch |
| 19 | return IncludeLaunchDescription(PythonLaunchDescriptionSource(str(launch)), | Launch inclusion | Loads another launch description with the supplied arguments and condition. | PythonLaunchDescriptionSource(str(launch)), launch_arguments=arguments.items(). Runs in assemble.include. | IncludeLaunchDescription |
| 20 | launch_arguments=arguments.items()) | Function or method call | Applies arguments.items to the configured arguments. | Runs when assemble.include reaches the expression. | arguments.items |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | mode = value("mode") | Assignment / annotation | Updates mode from value('mode'). | Evaluated in assemble; state changes may affect later calls. | mode |
| 23 | sim = mode == "SIM" | Assignment / annotation | Updates sim from mode == 'SIM'. | Evaluated in assemble; state changes may affect later calls. | sim |
| 24 | clock = {"use_sim_time": sim} | Assignment / annotation | Updates clock from {'use_sim_time': sim}. | Evaluated in assemble; state changes may affect later calls. | clock |
| 25 | if value("enable_auto_scan") == "true" and (not sim or value("start_simulator") == "false"): | Conditional | Checks value('enable_auto_scan') == 'true' and (not sim or value('start_simulator') == 'false'). | Only the matching branch executes in assemble. | Branch body |
| 26 | raise RuntimeError("Automatic head scanning requires the verified simulated head interface") | Exception | Raises RuntimeError('Automatic head scanning requires the verified simulated head interface'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 27 | rgb_topics = {key: value(key) for key in ("rgb_topic", "depth_topic", "camera_info_topic")} | Assignment / annotation | Updates rgb_topics from {key: value(key) for key in ('rgb_topic', 'depth_topic', 'camera_info_topic')}. | Evaluated in assemble; state changes may affect later calls. | rgb_topics |
| 28 | actions = [ | Assignment / annotation | Updates actions from [Node(package='booster_t2_native_adapter', executable='input_monitor', parameters=[clock, rgb_topics]), Node(package='booster_t2_sim2real', executable='capture…. | Evaluated in assemble; state changes may affect later calls. | actions |
| 29 | Node(package="booster_t2_native_adapter", executable="input_monitor", parameters=[clock, rgb_topics]), | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_native_adapter', executable='input_monitor', parameters=[clock, rgb_topics]. Runs in assemble. | Node |
| 30 | Node(package="booster_t2_sim2real", executable="capture", parameters=[clock, { | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_sim2real', executable='capture', parameters=[clock, {'mode': mode, 'joint_topic': value('joint_topic'), 'motion_directory': value('motion_directory')}]. Runs in assemble. | Node |
| 31 | "mode": mode, "joint_topic": value("joint_topic"), "motion_directory": value("motion_directory"), | Function or method call | Applies value to 'joint_topic'. | Runs when assemble reaches the expression. | value |
| 32 | }]), | Statement / continuation | Contributes }]), to the surrounding expression, declaration or configuration. | Interpreted in assemble; effects depend on adjacent lines. | Enclosing construct |
| 33 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | args = {"rviz": value("enable_rviz"), **rgb_topics} | Assignment / annotation | Updates args from {'rviz': value('enable_rviz'), **rgb_topics}. | Evaluated in assemble; state changes may affect later calls. | args |
| 35 | if value("database_path"): | Conditional | Checks value('database_path'). | Only the matching branch executes in assemble. | Branch body |
| 36 | args["database_path"] = value("database_path") | Assignment / annotation | Updates args['database_path'] from value('database_path'). | Evaluated in assemble; state changes may affect later calls. | args['database_path'] |
| 37 | if sim and value("start_simulator") == "true": | Conditional | Checks sim and value('start_simulator') == 'true'. | Only the matching branch executes in assemble. | Branch body |
| 38 | actions.append(include("booster_t2_slam", "simulation.launch.py", **args, | Function or method call | Applies actions.append to include('booster_t2_slam', 'simulation.launch.py', **args, gazebo_gui=value('gazebo_gui'), keyboard=value('keyboard'), head_scan=value('enable_a…. | Runs when assemble reaches the expression. | actions.append |
| 39 | gazebo_gui=value("gazebo_gui"), keyboard=value("keyboard"), | Function or method call | Applies value to 'gazebo_gui'. | Runs when assemble reaches the expression. | value |
| 40 | head_scan=value("enable_auto_scan"), enable_slam=value("enable_slam"))) | Function or method call | Applies value to 'enable_auto_scan'. | Runs when assemble reaches the expression. | value |
| 41 | if value("enable_auto_scan") == "true": | Conditional | Checks value('enable_auto_scan') == 'true'. | Only the matching branch executes in assemble. | Branch body |
| 42 | actions.append(Node(package="booster_t2_sim2real", executable="stationary_scan", parameters=[clock], | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_sim2real', executable='stationary_scan', parameters=[clock], remappings=[('/boostercamera/head/rgb', rgb_topics['rgb_topic']), ('/boostercamera/head/depth…. Runs in assemble. | Node |
| 43 | remappings=[("/boostercamera/head/rgb", rgb_topics["rgb_topic"]), | Statement / continuation | Contributes remappings=[("/boostercamera/head/rgb", rgb_topics["rgb_topic"]), to the surrounding expression, declaration or configuration. | Interpreted in assemble; effects depend on adjacent lines. | Enclosing construct |
| 44 | ("/boostercamera/head/depth", rgb_topics["depth_topic"]), | Statement / continuation | Contributes ("/boostercamera/head/depth", rgb_topics["depth_topic"]), to the surrounding expression, declaration or configuration. | Interpreted in assemble; effects depend on adjacent lines. | Enclosing construct |
| 45 | ("/boostercamera/head/rgb/camera_info", rgb_topics["camera_info_topic"])])) | Statement / continuation | Contributes ("/boostercamera/head/rgb/camera_info", rgb_topics["camera_info_topic"])])) to the surrounding expression, declaration or configuration. | Interpreted in assemble; effects depend on adjacent lines. | Enclosing construct |
| 46 | elif not sim and value("enable_slam") == "true": | Conditional | Checks not sim and value('enable_slam') == 'true'. | Only the matching branch executes in assemble. | Branch body |
| 47 | actions.append(include("booster_t2_slam", "physical_robot.launch.py", **args, use_sim_time="false")) | Function or method call | Applies actions.append to include('booster_t2_slam', 'physical_robot.launch.py', **args, use_sim_time='false'). | Runs when assemble reaches the expression. | actions.append |
| 48 | if value("enable_exploration") == "true": | Conditional | Checks value('enable_exploration') == 'true'. | Only the matching branch executes in assemble. | Branch body |
| 49 | actions.append(Node(package="booster_t2_slam", executable="physical_frontier", parameters=[clock, {"depth_topic": rgb_topics["depth_topic"]}])) | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_slam', executable='physical_frontier', parameters=[clock, {'depth_topic': rgb_topics['depth_topic']}]. Runs in assemble. | Node |
| 50 | if value("enable_perception") == "true": | Conditional | Checks value('enable_perception') == 'true'. | Only the matching branch executes in assemble. | Branch body |
| 51 | actions.append(GroupAction([ | Function or method call | Applies actions.append to GroupAction([SetRemap(src='/camera/image_raw', dst=rgb_topics['rgb_topic']), include('booster_t2_perception', 'combined_perception.launch.py', u…. | Runs when assemble reaches the expression. | actions.append |
| 52 | SetRemap(src="/camera/image_raw", dst=rgb_topics["rgb_topic"]), | Name remapping | Remaps a resource name in the launch scope. It does not create a writer. | src='/camera/image_raw', dst=rgb_topics['rgb_topic']. Runs in assemble. | SetRemap |
| 53 | include("booster_t2_perception", "combined_perception.launch.py", use_fake_camera="false", | Function or method call | Applies include to 'booster_t2_perception', 'combined_perception.launch.py'. | Runs when assemble reaches the expression. | include |
| 54 | enable_ocr=value("enable_ocr"), enable_yolo=value("enable_yolo")), | Function or method call | Applies value to 'enable_ocr'. | Runs when assemble reaches the expression. | value |
| 55 | ])) | Statement / continuation | Contributes ])) to the surrounding expression, declaration or configuration. | Interpreted in assemble; effects depend on adjacent lines. | Enclosing construct |
| 56 | return actions | Return | Exits with actions. | Control and any result return to the caller. | Caller |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 60 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('mode', default_value='SIM', choices=['SIM', 'SHADOW', 'REAL']), DeclareLaunchArgument('enable_rviz', d…. | Control and any result return to the caller. | Caller |
| 61 | DeclareLaunchArgument("mode", default_value="SIM", choices=["SIM", "SHADOW", "REAL"]), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'mode', default_value='SIM', choices=['SIM', 'SHADOW', 'REAL']. Runs in generate_launch_description. | DeclareLaunchArgument |
| 62 | DeclareLaunchArgument("enable_rviz", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_rviz', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 63 | DeclareLaunchArgument("gazebo_gui", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gazebo_gui', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 64 | DeclareLaunchArgument("keyboard", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'keyboard', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 65 | DeclareLaunchArgument("start_simulator", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'start_simulator', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 66 | DeclareLaunchArgument("enable_slam", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_slam', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 67 | DeclareLaunchArgument("enable_auto_scan", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_auto_scan', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 68 | DeclareLaunchArgument("enable_exploration", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_exploration', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 69 | DeclareLaunchArgument("enable_perception", default_value="false"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_perception', default_value='false'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 70 | DeclareLaunchArgument("enable_ocr", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_ocr', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 71 | DeclareLaunchArgument("enable_yolo", default_value="true"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_yolo', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 72 | DeclareLaunchArgument("rgb_topic", default_value="/boostercamera/head/rgb"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgb_topic', default_value='/boostercamera/head/rgb'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 73 | DeclareLaunchArgument("depth_topic", default_value="/boostercamera/head/depth"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_topic', default_value='/boostercamera/head/depth'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 74 | DeclareLaunchArgument("camera_info_topic", default_value="/boostercamera/head/rgb/camera_info"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_info_topic', default_value='/boostercamera/head/rgb/camera_info'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 75 | DeclareLaunchArgument("database_path", default_value=""), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 76 | DeclareLaunchArgument("joint_topic", default_value="/joint_states"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'joint_topic', default_value='/joint_states'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 77 | DeclareLaunchArgument("motion_directory", default_value="~/.ros/booster_motions"), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'motion_directory', default_value='~/.ros/booster_motions'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 78 | OpaqueFunction(function=assemble), | Function or method call | Applies OpaqueFunction to the configured arguments. | Runs when generate_launch_description reaches the expression. | OpaqueFunction |
| 79 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-740f24a74dedf8"></a>

#### 10.35 Booster_T2/ros2_ws/src/booster_t2_bringup/package.xml

- Package and format booster_t2_bringup · xml · mode depends on caller. 16 lines.
- Role ROS package metadata and dependency declaration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <package format="3">
    3    <name>booster_t2_bringup</name>
    4    <version>0.1.0</version>
    5    <description>Integrated Booster T2 bringup</description>
    6    <maintainer email="robot-development-team@example.com">Booster T2 development</maintainer>
    7    <license>Apache-2.0</license>
    8    <buildtool_depend>ament_python</buildtool_depend>
    9    <exec_depend>launch</exec_depend>
   10    <exec_depend>launch_ros</exec_depend>
   11    <exec_depend>ament_index_python</exec_depend>
   12    <exec_depend>booster_t2_slam</exec_depend>
   13    <exec_depend>booster_t2_native_adapter</exec_depend>
   14    <exec_depend>booster_t2_sim2real</exec_depend>
   15    <export><build_type>ament_python</build_type></export>
   16  </package>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;package format="3"&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |
| 3 | &lt;name&gt;booster_t2_bringup&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 4 | &lt;version&gt;0.1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 5 | &lt;description&gt;Integrated Booster T2 bringup&lt;/description&gt; | Markup element | Defines or closes the description element. | Parsed by the owning manifest, model or markup loader. | description |
| 6 | &lt;maintainer email="robot-development-team@example.com"&gt;Booster T2 development&lt;/maintainer&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 7 | &lt;license&gt;Apache-2.0&lt;/license&gt; | Markup element | Defines or closes the license element. | Parsed by the owning manifest, model or markup loader. | license |
| 8 | &lt;buildtool_depend&gt;ament_python&lt;/buildtool_depend&gt; | Markup element | Defines or closes the buildtool_depend element. | Parsed by the owning manifest, model or markup loader. | buildtool_depend |
| 9 | &lt;exec_depend&gt;launch&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 10 | &lt;exec_depend&gt;launch_ros&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 11 | &lt;exec_depend&gt;ament_index_python&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 12 | &lt;exec_depend&gt;booster_t2_slam&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 13 | &lt;exec_depend&gt;booster_t2_native_adapter&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 14 | &lt;exec_depend&gt;booster_t2_sim2real&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 15 | &lt;export&gt;&lt;build_type&gt;ament_python&lt;/build_type&gt;&lt;/export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 16 | &lt;/package&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |

<a id="f-60410c143d7f54"></a>

#### 10.36 Booster_T2/ros2_ws/src/booster_t2_bringup/setup.cfg

- Package and format booster_t2_bringup · ini · mode depends on caller. 4 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```ini
    1  [develop]
    2  script_dir=$base/lib/booster_t2_bringup
    3  [install]
    4  install_scripts=$base/lib/booster_t2_bringup
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | [develop] | Statement / continuation | Contributes [develop] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | script_dir=$base/lib/booster_t2_bringup | Configuration field | Sets script_dir to $base/lib/booster_t2_bringup. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | [install] | Statement / continuation | Contributes [install] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | install_scripts=$base/lib/booster_t2_bringup | Configuration field | Sets install_scripts to $base/lib/booster_t2_bringup. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-a5f80dd1cb652b"></a>

#### 10.37 Booster_T2/ros2_ws/src/booster_t2_bringup/setup.py

- Package and format booster_t2_bringup · python · mode depends on caller. 16 lines.
- Role Package build, installation or entry-point configuration.
- Entry Python package build.
- References [Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py](#f-24d7b710c5dfc6), [Booster_T2/ros2_ws/src/booster_t2_perception/setup.py](part_013.md#f-58d49e9773c1a4), [Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py](part_013.md#f-785a879426ea7a), [Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py](part_014.md#f-54224d84f746a7), [Booster_T2/ros2_ws/src/booster_t2_slam/setup.py](part_016.md#f-c9ba31604b9e47).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py](#f-24d7b710c5dfc6), [Booster_T2/ros2_ws/src/booster_t2_perception/setup.py](part_013.md#f-58d49e9773c1a4), [Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py](part_013.md#f-785a879426ea7a), [Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py](part_014.md#f-54224d84f746a7), [Booster_T2/ros2_ws/src/booster_t2_slam/setup.py](part_016.md#f-c9ba31604b9e47).

**Original source with line numbers**

```python
    1  from glob import glob
    2  
    3  from setuptools import setup
    4  
    5  
    6  setup(
    7      name="booster_t2_bringup",
    8      version="0.1.0",
    9      packages=["booster_t2_bringup"],
   10      data_files=[
   11          ("share/ament_index/resource_index/packages", ["resource/booster_t2_bringup"]),
   12          ("share/booster_t2_bringup", ["package.xml"]),
   13          ("share/booster_t2_bringup/launch", glob("launch/*.launch.py")),
   14      ],
   15      entry_points={"console_scripts": []},
   16  )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from glob import glob | Python import | from glob import glob | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from setuptools import setup | Python import | from setuptools import setup | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | setup( | Function or method call | Applies setup to the configured arguments. | Runs when module / file scope reaches the expression. | setup |
| 7 | name="booster_t2_bringup", | Statement / continuation | Contributes name="booster_t2_bringup", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | version="0.1.0", | Statement / continuation | Contributes version="0.1.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | packages=["booster_t2_bringup"], | Statement / continuation | Contributes packages=["booster_t2_bringup"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | data_files=[ | Statement / continuation | Contributes data_files=[ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ("share/ament_index/resource_index/packages", ["resource/booster_t2_bringup"]), | Statement / continuation | Contributes ("share/ament_index/resource_index/packages", ["resource/booster_t2_bringup"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ("share/booster_t2_bringup", ["package.xml"]), | Statement / continuation | Contributes ("share/booster_t2_bringup", ["package.xml"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ("share/booster_t2_bringup/launch", glob("launch/*.launch.py")), | Function or method call | Applies glob to 'launch/*.launch.py'. | Runs when module / file scope reaches the expression. | glob |
| 14 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | entry_points={"console_scripts": []}, | Statement / continuation | Contributes entry_points={"console_scripts": []}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |


### Source group booster_t2_native_adapter

<a id="f-06117cabb183db"></a>

#### 10.38 Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/__init__.py

- Package and format booster_t2_native_adapter · python · hardware-facing or SDK; inspect gates. 0 lines.
- Role init — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |

<a id="f-4338d001aeaaad"></a>

#### 10.39 Booster_T2/ros2_ws/src/booster_t2_native_adapter/booster_t2_native_adapter/input_monitor.py

- Package and format booster_t2_native_adapter · python · hardware-facing or SDK; inspect gates. 94 lines.
- Role Check the actual input topics without republishing data or claiming native names..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions InputMonitor L15, main L86, __init__ L16, receive L40, report L49.

**Original source with line numbers**

```python
    1  """Check the actual input topics without republishing data or claiming native names."""
    2  
    3  import time
    4  
    5  from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus, KeyValue
    6  import rclpy
    7  from rclpy.executors import ExternalShutdownException
    8  from rclpy.node import Node
    9  from rclpy.qos import qos_profile_sensor_data
   10  from rclpy.time import Time
   11  from sensor_msgs.msg import CameraInfo, Image
   12  from tf2_ros import Buffer, TransformException, TransformListener
   13  
   14  
   15  class InputMonitor(Node):
   16      def __init__(self):
   17          super().__init__("booster_input_monitor")
   18          defaults = {
   19              "rgb": (Image, "/boostercamera/head/rgb"),
   20              "depth": (Image, "/boostercamera/head/depth"),
   21              "camera_info": (CameraInfo, "/boostercamera/head/rgb/camera_info"),
   22          }
   23          self.topics = {}
   24          self.recent = {}
   25          self.last_summary = ""
   26          self.base = self.declare_parameter("base_frame", "base_footprint").value
   27          self.buffer = Buffer()
   28          self.listener = TransformListener(self.buffer, self)
   29          for key, (kind, default) in defaults.items():
   30              topic = self.declare_parameter(f"{key}_topic", default).value
   31              self.topics[key] = topic
   32              self.create_subscription(kind, topic, lambda msg, key=key: self.receive(key, msg),
   33                                       qos_profile_sensor_data)
   34          self.publisher = self.create_publisher(DiagnosticArray, "/booster/common/diagnostics", 10)
   35          # Continue diagnosing a missing /clock in SIM.
   36          from rclpy.clock import Clock, ClockType
   37          self.timer_clock = Clock(clock_type=ClockType.STEADY_TIME)
   38          self.create_timer(1.0, self.report, clock=self.timer_clock)
   39  
   40      def receive(self, key, msg):
   41          stamp = Time.from_msg(msg.header.stamp).nanoseconds
   42          valid = stamp > 0 and bool(msg.header.frame_id) and msg.width > 0 and msg.height > 0
   43          if key == "camera_info":
   44              valid = valid and msg.k[0] > 0 and msg.k[4] > 0
   45          else:
   46              valid = valid and bool(msg.data)
   47          self.recent[key] = time.monotonic(), stamp, msg.header.frame_id, valid
   48  
   49      def report(self):
   50          now = time.monotonic()
   51          statuses = []
   52          for key, topic in self.topics.items():
   53              sample = self.recent.get(key)
   54              if self.count_publishers(topic) == 0:
   55                  message = "No publisher discovered"
   56              elif sample is None:
   57                  message = "Publisher present, no samples received"
   58              elif now - sample[0] > 2:
   59                  message = "Samples stopped"
   60              elif not sample[3]:
   61                  message = "Invalid stamp, frame, or payload"
   62              else:
   63                  message = "Receiving"
   64              statuses.append(DiagnosticStatus(name=f"RGB-D {key}", message=message,
   65                                               level=DiagnosticStatus.OK if message == "Receiving" else DiagnosticStatus.WARN,
   66                                               values=[KeyValue(key="topic", value=topic)]))
   67          problems = [f"{s.name}: {s.message}" for s in statuses if s.level != DiagnosticStatus.OK]
   68          if not problems:
   69              stamps = [sample[1] for sample in self.recent.values()]
   70              if max(stamps) - min(stamps) > 250_000_000:
   71                  problems.append("Latest RGB-D stamps differ by more than 250 ms")
   72              camera = self.recent["rgb"][2]
   73              try:
   74                  self.buffer.lookup_transform(self.base, camera, Time())
   75              except TransformException:
   76                  problems.append(f"Waiting for TF {self.base} → {camera}")
   77          summary = "; ".join(problems) or "RGB-D inputs and camera TF present"
   78          statuses.append(DiagnosticStatus(name="RGB-D readiness", message=summary,
   79                                           level=DiagnosticStatus.WARN if problems else DiagnosticStatus.OK))
   80          self.publisher.publish(DiagnosticArray(status=statuses))
   81          if summary != self.last_summary:
   82              self.get_logger().info(summary)
   83              self.last_summary = summary
   84  
   85  
   86  def main():
   87      with rclpy.init():
   88          node = InputMonitor()
   89          try:
   90              rclpy.spin(node)
   91          except (KeyboardInterrupt, ExternalShutdownException):
   92              pass
   93          finally:
   94              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Check the actual input topics without republishing data or claiming native names.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus, KeyValue | Python import | from diagnostic_msgs.msg import DiagnosticArray, DiagnosticStatus, KeyValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from sensor_msgs.msg import CameraInfo, Image | Python import | from sensor_msgs.msg import CameraInfo, Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | class InputMonitor(Node): | Class definition | Binds InputMonitor with bases Node. | Class body is evaluated when the definition is reached. | InputMonitor |
| 16 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 17 | super().__init__("booster_input_monitor") | Function or method call | Applies super().__init__ to 'booster_input_monitor'. | Runs when InputMonitor.__init__ reaches the expression. | super().__init__ |
| 18 | defaults = { | Assignment / annotation | Updates defaults from {'rgb': (Image, '/boostercamera/head/rgb'), 'depth': (Image, '/boostercamera/head/depth'), 'camera_info': (CameraInfo, '/boostercamera/head/rgb/camera_info')}. | Evaluated in InputMonitor.__init__; state changes may affect later calls. | defaults |
| 19 | "rgb": (Image, "/boostercamera/head/rgb"), | Statement / continuation | Contributes "rgb": (Image, "/boostercamera/head/rgb"), to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.__init__; effects depend on adjacent lines. | Enclosing construct |
| 20 | "depth": (Image, "/boostercamera/head/depth"), | Statement / continuation | Contributes "depth": (Image, "/boostercamera/head/depth"), to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.__init__; effects depend on adjacent lines. | Enclosing construct |
| 21 | "camera_info": (CameraInfo, "/boostercamera/head/rgb/camera_info"), | Statement / continuation | Contributes "camera_info": (CameraInfo, "/boostercamera/head/rgb/camera_info"), to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.__init__; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | self.topics = {} | Assignment / annotation | Updates self.topics from {}. | Evaluated in InputMonitor.__init__; state changes may affect later calls. | self.topics |
| 24 | self.recent = {} | Assignment / annotation | Updates self.recent from {}. | Evaluated in InputMonitor.__init__; state changes may affect later calls. | self.recent |
| 25 | self.last_summary = "" | Assignment / annotation | Updates self.last_summary from ''. | Evaluated in InputMonitor.__init__; state changes may affect later calls. | self.last_summary |
| 26 | self.base = self.declare_parameter("base_frame", "base_footprint").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'base_frame', 'base_footprint'. Runs in InputMonitor.__init__. | self.declare_parameter |
| 27 | self.buffer = Buffer() | Assignment / annotation | Updates self.buffer from Buffer(). | Evaluated in InputMonitor.__init__; state changes may affect later calls. | self.buffer |
| 28 | self.listener = TransformListener(self.buffer, self) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | self.buffer, self. Runs in InputMonitor.__init__. | TransformListener |
| 29 | for key, (kind, default) in defaults.items(): | Iteration | Binds (key, (kind, default)) for members of defaults.items(). | Repeats the enclosed operations in InputMonitor.__init__. | Loop body |
| 30 | topic = self.declare_parameter(f"{key}_topic", default).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | f'{key}_topic', default. Runs in InputMonitor.__init__. | self.declare_parameter |
| 31 | self.topics[key] = topic | Assignment / annotation | Updates self.topics[key] from topic. | Evaluated in InputMonitor.__init__; state changes may affect later calls. | self.topics[key] |
| 32 | self.create_subscription(kind, topic, lambda msg, key=key: self.receive(key, msg), | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | kind, topic, lambda msg, key=key: self.receive(key, msg), qos_profile_sensor_data. Runs in InputMonitor.__init__. | self.create_subscription |
| 33 | qos_profile_sensor_data) | Statement / continuation | Contributes qos_profile_sensor_data) to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.__init__; effects depend on adjacent lines. | Enclosing construct |
| 34 | self.publisher = self.create_publisher(DiagnosticArray, "/booster/common/diagnostics", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | DiagnosticArray, '/booster/common/diagnostics', 10. Runs in InputMonitor.__init__. | self.create_publisher |
| 35 | # Continue diagnosing a missing /clock in SIM. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | from rclpy.clock import Clock, ClockType | Python import | from rclpy.clock import Clock, ClockType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | self.timer_clock = Clock(clock_type=ClockType.STEADY_TIME) | Assignment / annotation | Updates self.timer_clock from Clock(clock_type=ClockType.STEADY_TIME). | Evaluated in InputMonitor.__init__; state changes may affect later calls. | self.timer_clock |
| 38 | self.create_timer(1.0, self.report, clock=self.timer_clock) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 1.0, self.report, clock=self.timer_clock. Runs in InputMonitor.__init__. | self.create_timer |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def receive(self, key, msg): | Function definition | Binds receive with arguments self, key, msg . | Defines the callable during module or class initialization; body runs on invocation. | receive |
| 41 | stamp = Time.from_msg(msg.header.stamp).nanoseconds | Assignment / annotation | Updates stamp from Time.from_msg(msg.header.stamp).nanoseconds. | Evaluated in InputMonitor.receive; state changes may affect later calls. | stamp |
| 42 | valid = stamp &gt; 0 and bool(msg.header.frame_id) and msg.width &gt; 0 and msg.height &gt; 0 | Assignment / annotation | Updates valid from stamp &gt; 0 and bool(msg.header.frame_id) and (msg.width &gt; 0) and (msg.height &gt; 0). | Evaluated in InputMonitor.receive; state changes may affect later calls. | valid |
| 43 | if key == "camera_info": | Conditional | Checks key == 'camera_info'. | Only the matching branch executes in InputMonitor.receive. | Branch body |
| 44 | valid = valid and msg.k[0] &gt; 0 and msg.k[4] &gt; 0 | Assignment / annotation | Updates valid from valid and msg.k[0] &gt; 0 and (msg.k[4] &gt; 0). | Evaluated in InputMonitor.receive; state changes may affect later calls. | valid |
| 45 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.receive; effects depend on adjacent lines. | Enclosing construct |
| 46 | valid = valid and bool(msg.data) | Assignment / annotation | Updates valid from valid and bool(msg.data). | Evaluated in InputMonitor.receive; state changes may affect later calls. | valid |
| 47 | self.recent[key] = time.monotonic(), stamp, msg.header.frame_id, valid | Assignment / annotation | Updates self.recent[key] from (time.monotonic(), stamp, msg.header.frame_id, valid). | Evaluated in InputMonitor.receive; state changes may affect later calls. | self.recent[key] |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def report(self): | Function definition | Binds report with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | report |
| 50 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in InputMonitor.report; state changes may affect later calls. | now |
| 51 | statuses = [] | Assignment / annotation | Updates statuses from []. | Evaluated in InputMonitor.report; state changes may affect later calls. | statuses |
| 52 | for key, topic in self.topics.items(): | Iteration | Binds (key, topic) for members of self.topics.items(). | Repeats the enclosed operations in InputMonitor.report. | Loop body |
| 53 | sample = self.recent.get(key) | Assignment / annotation | Updates sample from self.recent.get(key). | Evaluated in InputMonitor.report; state changes may affect later calls. | sample |
| 54 | if self.count_publishers(topic) == 0: | Conditional | Checks self.count_publishers(topic) == 0. | Only the matching branch executes in InputMonitor.report. | Branch body |
| 55 | message = "No publisher discovered" | Assignment / annotation | Updates message from 'No publisher discovered'. | Evaluated in InputMonitor.report; state changes may affect later calls. | message |
| 56 | elif sample is None: | Conditional | Checks sample is None. | Only the matching branch executes in InputMonitor.report. | Branch body |
| 57 | message = "Publisher present, no samples received" | Assignment / annotation | Updates message from 'Publisher present, no samples received'. | Evaluated in InputMonitor.report; state changes may affect later calls. | message |
| 58 | elif now - sample[0] &gt; 2: | Conditional | Checks now - sample[0] &gt; 2. | Only the matching branch executes in InputMonitor.report. | Branch body |
| 59 | message = "Samples stopped" | Assignment / annotation | Updates message from 'Samples stopped'. | Evaluated in InputMonitor.report; state changes may affect later calls. | message |
| 60 | elif not sample[3]: | Conditional | Checks not sample[3]. | Only the matching branch executes in InputMonitor.report. | Branch body |
| 61 | message = "Invalid stamp, frame, or payload" | Assignment / annotation | Updates message from 'Invalid stamp, frame, or payload'. | Evaluated in InputMonitor.report; state changes may affect later calls. | message |
| 62 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.report; effects depend on adjacent lines. | Enclosing construct |
| 63 | message = "Receiving" | Assignment / annotation | Updates message from 'Receiving'. | Evaluated in InputMonitor.report; state changes may affect later calls. | message |
| 64 | statuses.append(DiagnosticStatus(name=f"RGB-D {key}", message=message, | Function or method call | Applies statuses.append to DiagnosticStatus(name=f'RGB-D {key}', message=message, level=DiagnosticStatus.OK if message == 'Receiving' else DiagnosticStatus.WARN, values=[K…. | Runs when InputMonitor.report reaches the expression. | statuses.append |
| 65 | level=DiagnosticStatus.OK if message == "Receiving" else DiagnosticStatus.WARN, | Statement / continuation | Contributes level=DiagnosticStatus.OK if message == "Receiving" else DiagnosticStatus.WARN, to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.report; effects depend on adjacent lines. | Enclosing construct |
| 66 | values=[KeyValue(key="topic", value=topic)])) | Function or method call | Applies KeyValue to the configured arguments. | Runs when InputMonitor.report reaches the expression. | KeyValue |
| 67 | problems = [f"{s.name}: {s.message}" for s in statuses if s.level != DiagnosticStatus.OK] | Assignment / annotation | Updates problems from [f'{s.name}: {s.message}' for s in statuses if s.level != DiagnosticStatus.OK]. | Evaluated in InputMonitor.report; state changes may affect later calls. | problems |
| 68 | if not problems: | Conditional | Checks not problems. | Only the matching branch executes in InputMonitor.report. | Branch body |
| 69 | stamps = [sample[1] for sample in self.recent.values()] | Assignment / annotation | Updates stamps from [sample[1] for sample in self.recent.values()]. | Evaluated in InputMonitor.report; state changes may affect later calls. | stamps |
| 70 | if max(stamps) - min(stamps) &gt; 250_000_000: | Conditional | Checks max(stamps) - min(stamps) &gt; 250000000. | Only the matching branch executes in InputMonitor.report. | Branch body |
| 71 | problems.append("Latest RGB-D stamps differ by more than 250 ms") | Function or method call | Applies problems.append to 'Latest RGB-D stamps differ by more than 250 ms'. | Runs when InputMonitor.report reaches the expression. | problems.append |
| 72 | camera = self.recent["rgb"][2] | Assignment / annotation | Updates camera from self.recent['rgb'][2]. | Evaluated in InputMonitor.report; state changes may affect later calls. | camera |
| 73 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.report; effects depend on adjacent lines. | Enclosing construct |
| 74 | self.buffer.lookup_transform(self.base, camera, Time()) | Function or method call | Applies self.buffer.lookup_transform to self.base, camera, Time(). | Runs when InputMonitor.report reaches the expression. | self.buffer.lookup_transform |
| 75 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.report; effects depend on adjacent lines. | Enclosing construct |
| 76 | problems.append(f"Waiting for TF {self.base} → {camera}") | Function or method call | Applies problems.append to f'Waiting for TF {self.base} → {camera}'. | Runs when InputMonitor.report reaches the expression. | problems.append |
| 77 | summary = "; ".join(problems) or "RGB-D inputs and camera TF present" | Assignment / annotation | Updates summary from '; '.join(problems) or 'RGB-D inputs and camera TF present'. | Evaluated in InputMonitor.report; state changes may affect later calls. | summary |
| 78 | statuses.append(DiagnosticStatus(name="RGB-D readiness", message=summary, | Function or method call | Applies statuses.append to DiagnosticStatus(name='RGB-D readiness', message=summary, level=DiagnosticStatus.WARN if problems else DiagnosticStatus.OK). | Runs when InputMonitor.report reaches the expression. | statuses.append |
| 79 | level=DiagnosticStatus.WARN if problems else DiagnosticStatus.OK)) | Statement / continuation | Contributes level=DiagnosticStatus.WARN if problems else DiagnosticStatus.OK)) to the surrounding expression, declaration or configuration. | Interpreted in InputMonitor.report; effects depend on adjacent lines. | Enclosing construct |
| 80 | self.publisher.publish(DiagnosticArray(status=statuses)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | DiagnosticArray(status=statuses). Runs in InputMonitor.report. | self.publisher.publish |
| 81 | if summary != self.last_summary: | Conditional | Checks summary != self.last_summary. | Only the matching branch executes in InputMonitor.report. | Branch body |
| 82 | self.get_logger().info(summary) | Function or method call | Applies self.get_logger().info to summary. | Runs when InputMonitor.report reaches the expression. | self.get_logger().info |
| 83 | self.last_summary = summary | Assignment / annotation | Updates self.last_summary from summary. | Evaluated in InputMonitor.report; state changes may affect later calls. | self.last_summary |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 87 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 88 | node = InputMonitor() | Assignment / annotation | Updates node from InputMonitor(). | Evaluated in main; state changes may affect later calls. | node |
| 89 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 90 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 91 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 92 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 94 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-0172b2042d5dbb"></a>

#### 10.40 Booster_T2/ros2_ws/src/booster_t2_native_adapter/package.xml

- Package and format booster_t2_native_adapter · xml · hardware-facing or SDK; inspect gates. 14 lines.
- Role ROS package metadata and dependency declaration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <package format="3">
    3    <name>booster_t2_native_adapter</name>
    4    <version>0.1.0</version>
    5    <description>Read-only Booster input diagnostics</description>
    6    <maintainer email="robot-development-team@example.com">Booster T2 development</maintainer>
    7    <license>Apache-2.0</license>
    8    <buildtool_depend>ament_python</buildtool_depend>
    9    <exec_depend>sensor_msgs</exec_depend>
   10    <exec_depend>diagnostic_msgs</exec_depend>
   11    <exec_depend>tf2_ros</exec_depend>
   12    <exec_depend>rclpy</exec_depend>
   13    <export><build_type>ament_python</build_type></export>
   14  </package>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;package format="3"&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |
| 3 | &lt;name&gt;booster_t2_native_adapter&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 4 | &lt;version&gt;0.1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 5 | &lt;description&gt;Read-only Booster input diagnostics&lt;/description&gt; | Markup element | Defines or closes the description element. | Parsed by the owning manifest, model or markup loader. | description |
| 6 | &lt;maintainer email="robot-development-team@example.com"&gt;Booster T2 development&lt;/maintainer&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 7 | &lt;license&gt;Apache-2.0&lt;/license&gt; | Markup element | Defines or closes the license element. | Parsed by the owning manifest, model or markup loader. | license |
| 8 | &lt;buildtool_depend&gt;ament_python&lt;/buildtool_depend&gt; | Markup element | Defines or closes the buildtool_depend element. | Parsed by the owning manifest, model or markup loader. | buildtool_depend |
| 9 | &lt;exec_depend&gt;sensor_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 10 | &lt;exec_depend&gt;diagnostic_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 11 | &lt;exec_depend&gt;tf2_ros&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 12 | &lt;exec_depend&gt;rclpy&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 13 | &lt;export&gt;&lt;build_type&gt;ament_python&lt;/build_type&gt;&lt;/export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 14 | &lt;/package&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |

<a id="f-251ade89348c77"></a>

#### 10.41 Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.cfg

- Package and format booster_t2_native_adapter · ini · hardware-facing or SDK; inspect gates. 4 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```ini
    1  [develop]
    2  script_dir=$base/lib/booster_t2_native_adapter
    3  [install]
    4  install_scripts=$base/lib/booster_t2_native_adapter
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | [develop] | Statement / continuation | Contributes [develop] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | script_dir=$base/lib/booster_t2_native_adapter | Configuration field | Sets script_dir to $base/lib/booster_t2_native_adapter. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | [install] | Statement / continuation | Contributes [install] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | install_scripts=$base/lib/booster_t2_native_adapter | Configuration field | Sets install_scripts to $base/lib/booster_t2_native_adapter. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-24d7b710c5dfc6"></a>

#### 10.42 Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py

- Package and format booster_t2_native_adapter · python · hardware-facing or SDK; inspect gates. 16 lines.
- Role Package build, installation or entry-point configuration.
- Entry Python package build.
- References [Booster_T2/ros2_ws/src/booster_t2_bringup/setup.py](#f-a5f80dd1cb652b), [Booster_T2/ros2_ws/src/booster_t2_perception/setup.py](part_013.md#f-58d49e9773c1a4), [Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py](part_013.md#f-785a879426ea7a), [Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py](part_014.md#f-54224d84f746a7), [Booster_T2/ros2_ws/src/booster_t2_slam/setup.py](part_016.md#f-c9ba31604b9e47).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_bringup/setup.py](#f-a5f80dd1cb652b), [Booster_T2/ros2_ws/src/booster_t2_perception/setup.py](part_013.md#f-58d49e9773c1a4), [Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py](part_013.md#f-785a879426ea7a), [Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py](part_014.md#f-54224d84f746a7), [Booster_T2/ros2_ws/src/booster_t2_slam/setup.py](part_016.md#f-c9ba31604b9e47).

**Original source with line numbers**

```python
    1  from glob import glob
    2  
    3  from setuptools import setup
    4  
    5  
    6  setup(
    7      name="booster_t2_native_adapter",
    8      version="0.1.0",
    9      packages=["booster_t2_native_adapter"],
   10      data_files=[
   11          ("share/ament_index/resource_index/packages", ["resource/booster_t2_native_adapter"]),
   12          ("share/booster_t2_native_adapter", ["package.xml"]),
   13          ("share/booster_t2_native_adapter/launch", glob("launch/*.launch.py")),
   14      ],
   15      entry_points={"console_scripts": ['input_monitor = booster_t2_native_adapter.input_monitor:main']},
   16  )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from glob import glob | Python import | from glob import glob | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from setuptools import setup | Python import | from setuptools import setup | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | setup( | Function or method call | Applies setup to the configured arguments. | Runs when module / file scope reaches the expression. | setup |
| 7 | name="booster_t2_native_adapter", | Statement / continuation | Contributes name="booster_t2_native_adapter", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | version="0.1.0", | Statement / continuation | Contributes version="0.1.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | packages=["booster_t2_native_adapter"], | Statement / continuation | Contributes packages=["booster_t2_native_adapter"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | data_files=[ | Statement / continuation | Contributes data_files=[ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ("share/ament_index/resource_index/packages", ["resource/booster_t2_native_adapter"]), | Statement / continuation | Contributes ("share/ament_index/resource_index/packages", ["resource/booster_t2_native_adapter"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ("share/booster_t2_native_adapter", ["package.xml"]), | Statement / continuation | Contributes ("share/booster_t2_native_adapter", ["package.xml"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ("share/booster_t2_native_adapter/launch", glob("launch/*.launch.py")), | Function or method call | Applies glob to 'launch/*.launch.py'. | Runs when module / file scope reaches the expression. | glob |
| 14 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | entry_points={"console_scripts": ['input_monitor = booster_t2_native_adapter.input_monitor:main']}, | Statement / continuation | Contributes entry_points={"console_scripts": ['input_monitor = booster_t2_native_adapter.input_monitor:main']}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |


### Source group booster_t2_perception

<a id="f-8500eaed8bdd5f"></a>

#### 10.43 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/__init__.py

- Package and format booster_t2_perception · python · mode depends on caller. 0 lines.
- Role init — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |

<a id="f-10e7c4afe58e38"></a>

#### 10.44 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 124 lines.
- Role debug image saver node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions DebugImageSaverNode L16, main L108, __init__ L27, image_callback L68.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  from pathlib import Path
    4  
    5  import cv2
    6  import rclpy
    7  from rclpy.node import Node
    8  
    9  from sensor_msgs.msg import Image
   10  from cv_bridge import CvBridge
   11  
   12  
   13  from booster_t2_perception.paths import perception_log_dir
   14  
   15  
   16  class DebugImageSaverNode(Node):
   17      """
   18      Save ROS image topic frames to image files.
   19  
   20      Default target:
   21          topic:      /perception/debug_image
   22          output dir: /offline_pkg/04_TEST_LOGS/yolo_debug_images
   23  
   24      This is mainly for checking YOLO annotated output images.
   25      """
   26  
   27      def __init__(self):
   28          super().__init__("debug_image_saver_node")
   29  
   30          self.declare_parameter("image_topic", "/perception/debug_image")
   31          self.declare_parameter("output_dir", str(perception_log_dir() / "yolo_debug_images"))
   32          self.declare_parameter("filename_prefix", "yolo_debug")
   33          self.declare_parameter("save_every_n_frames", 1)
   34          self.declare_parameter("max_images", 5)
   35  
   36          self.image_topic = self.get_parameter("image_topic").value
   37          self.output_dir = Path(self.get_parameter("output_dir").value)
   38          self.filename_prefix = self.get_parameter("filename_prefix").value
   39          self.save_every_n_frames = int(self.get_parameter("save_every_n_frames").value)
   40          self.max_images = int(self.get_parameter("max_images").value)
   41  
   42          if self.save_every_n_frames < 1:
   43              self.save_every_n_frames = 1
   44  
   45          if self.max_images < 1:
   46              self.max_images = 1
   47  
   48          self.output_dir.mkdir(parents=True, exist_ok=True)
   49  
   50          self.bridge = CvBridge()
   51          self.frame_count = 0
   52          self.saved_count = 0
   53  
   54          self.subscription = self.create_subscription(
   55              Image,
   56              self.image_topic,
   57              self.image_callback,
   58              10
   59          )
   60  
   61          self.get_logger().info("Debug image saver node started.")
   62          self.get_logger().info(f"Subscribe topic: {self.image_topic}")
   63          self.get_logger().info(f"Output dir: {self.output_dir}")
   64          self.get_logger().info(f"Filename prefix: {self.filename_prefix}")
   65          self.get_logger().info(f"Save every N frames: {self.save_every_n_frames}")
   66          self.get_logger().info(f"Max images: {self.max_images}")
   67  
   68      def image_callback(self, msg):
   69          self.frame_count += 1
   70  
   71          if self.frame_count % self.save_every_n_frames != 0:
   72              return
   73  
   74          try:
   75              cv_image = self.bridge.imgmsg_to_cv2(
   76                  msg,
   77                  desired_encoding="bgr8"
   78              )
   79  
   80              stamp_sec = msg.header.stamp.sec
   81              stamp_nanosec = msg.header.stamp.nanosec
   82  
   83              filename = (
   84                  f"{self.filename_prefix}_"
   85                  f"{self.saved_count:04d}_"
   86                  f"{stamp_sec}_{stamp_nanosec}.jpg"
   87              )
   88  
   89              output_path = self.output_dir / filename
   90  
   91              ok = cv2.imwrite(str(output_path), cv_image)
   92  
   93              if not ok:
   94                  raise RuntimeError(f"cv2.imwrite failed: {output_path}")
   95  
   96              self.saved_count += 1
   97  
   98              self.get_logger().info(f"Saved image: {output_path}")
   99  
  100              if self.saved_count >= self.max_images:
  101                  self.get_logger().info("Max image count reached. Shutting down.")
  102                  rclpy.shutdown()
  103  
  104          except Exception as error:
  105              self.get_logger().error(f"Failed to save debug image: {error}")
  106  
  107  
  108  def main(args=None):
  109      rclpy.init(args=args)
  110  
  111      node = DebugImageSaverNode()
  112  
  113      try:
  114          rclpy.spin(node)
  115      except KeyboardInterrupt:
  116          pass
  117      finally:
  118          if rclpy.ok():
  119              node.destroy_node()
  120              rclpy.shutdown()
  121  
  122  
  123  if __name__ == "__main__":
  124      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from booster_t2_perception.paths import perception_log_dir | Python import | from booster_t2_perception.paths import perception_log_dir | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class DebugImageSaverNode(Node): | Class definition | Binds DebugImageSaverNode with bases Node. | Class body is evaluated when the definition is reached. | DebugImageSaverNode |
| 17 | """ | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 18 | Save ROS image topic frames to image files. | Statement / continuation | Contributes Save ROS image topic frames to image files. to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | Default target: | Statement / continuation | Contributes Default target: to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 21 | topic:      /perception/debug_image | Statement / continuation | Contributes topic: /perception/debug_image to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 22 | output dir: /offline_pkg/04_TEST_LOGS/yolo_debug_images | Statement / continuation | Contributes output dir: /offline_pkg/04_TEST_LOGS/yolo_debug_images to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | This is mainly for checking YOLO annotated output images. | Statement / continuation | Contributes This is mainly for checking YOLO annotated output images. to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 25 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 28 | super().__init__("debug_image_saver_node") | Function or method call | Applies super().__init__ to 'debug_image_saver_node'. | Runs when DebugImageSaverNode.__init__ reaches the expression. | super().__init__ |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | self.declare_parameter("image_topic", "/perception/debug_image") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_topic', '/perception/debug_image'. Runs in DebugImageSaverNode.__init__. | self.declare_parameter |
| 31 | self.declare_parameter("output_dir", str(perception_log_dir() / "yolo_debug_images")) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'output_dir', str(perception_log_dir() / 'yolo_debug_images'). Runs in DebugImageSaverNode.__init__. | self.declare_parameter |
| 32 | self.declare_parameter("filename_prefix", "yolo_debug") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'filename_prefix', 'yolo_debug'. Runs in DebugImageSaverNode.__init__. | self.declare_parameter |
| 33 | self.declare_parameter("save_every_n_frames", 1) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'save_every_n_frames', 1. Runs in DebugImageSaverNode.__init__. | self.declare_parameter |
| 34 | self.declare_parameter("max_images", 5) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'max_images', 5. Runs in DebugImageSaverNode.__init__. | self.declare_parameter |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | self.image_topic = self.get_parameter("image_topic").value | ROS parameter lookup | Reads the current configured value. | 'image_topic'. Runs in DebugImageSaverNode.__init__. | self.get_parameter |
| 37 | self.output_dir = Path(self.get_parameter("output_dir").value) | ROS parameter lookup | Reads the current configured value. | 'output_dir'. Runs in DebugImageSaverNode.__init__. | self.get_parameter |
| 38 | self.filename_prefix = self.get_parameter("filename_prefix").value | ROS parameter lookup | Reads the current configured value. | 'filename_prefix'. Runs in DebugImageSaverNode.__init__. | self.get_parameter |
| 39 | self.save_every_n_frames = int(self.get_parameter("save_every_n_frames").value) | ROS parameter lookup | Reads the current configured value. | 'save_every_n_frames'. Runs in DebugImageSaverNode.__init__. | self.get_parameter |
| 40 | self.max_images = int(self.get_parameter("max_images").value) | ROS parameter lookup | Reads the current configured value. | 'max_images'. Runs in DebugImageSaverNode.__init__. | self.get_parameter |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if self.save_every_n_frames &lt; 1: | Conditional | Checks self.save_every_n_frames &lt; 1. | Only the matching branch executes in DebugImageSaverNode.__init__. | Branch body |
| 43 | self.save_every_n_frames = 1 | Assignment / annotation | Updates self.save_every_n_frames from 1. | Evaluated in DebugImageSaverNode.__init__; state changes may affect later calls. | self.save_every_n_frames |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | if self.max_images &lt; 1: | Conditional | Checks self.max_images &lt; 1. | Only the matching branch executes in DebugImageSaverNode.__init__. | Branch body |
| 46 | self.max_images = 1 | Assignment / annotation | Updates self.max_images from 1. | Evaluated in DebugImageSaverNode.__init__; state changes may affect later calls. | self.max_images |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | self.output_dir.mkdir(parents=True, exist_ok=True) | Function or method call | Applies self.output_dir.mkdir to the configured arguments. | Runs when DebugImageSaverNode.__init__ reaches the expression. | self.output_dir.mkdir |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in DebugImageSaverNode.__init__; state changes may affect later calls. | self.bridge |
| 51 | self.frame_count = 0 | Assignment / annotation | Updates self.frame_count from 0. | Evaluated in DebugImageSaverNode.__init__; state changes may affect later calls. | self.frame_count |
| 52 | self.saved_count = 0 | Assignment / annotation | Updates self.saved_count from 0. | Evaluated in DebugImageSaverNode.__init__; state changes may affect later calls. | self.saved_count |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | self.subscription = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.image_topic, self.image_callback, 10. Runs in DebugImageSaverNode.__init__. | self.create_subscription |
| 55 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | self.image_topic, | Statement / continuation | Contributes self.image_topic, to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 57 | self.image_callback, | Statement / continuation | Contributes self.image_callback, to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 58 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 59 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | self.get_logger().info("Debug image saver node started.") | Function or method call | Applies self.get_logger().info to 'Debug image saver node started.'. | Runs when DebugImageSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 62 | self.get_logger().info(f"Subscribe topic: {self.image_topic}") | Function or method call | Applies self.get_logger().info to f'Subscribe topic: {self.image_topic}'. | Runs when DebugImageSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 63 | self.get_logger().info(f"Output dir: {self.output_dir}") | Function or method call | Applies self.get_logger().info to f'Output dir: {self.output_dir}'. | Runs when DebugImageSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 64 | self.get_logger().info(f"Filename prefix: {self.filename_prefix}") | Function or method call | Applies self.get_logger().info to f'Filename prefix: {self.filename_prefix}'. | Runs when DebugImageSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 65 | self.get_logger().info(f"Save every N frames: {self.save_every_n_frames}") | Function or method call | Applies self.get_logger().info to f'Save every N frames: {self.save_every_n_frames}'. | Runs when DebugImageSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 66 | self.get_logger().info(f"Max images: {self.max_images}") | Function or method call | Applies self.get_logger().info to f'Max images: {self.max_images}'. | Runs when DebugImageSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def image_callback(self, msg): | Function definition | Binds image_callback with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 69 | self.frame_count += 1 | Assignment / annotation | Updates self.frame_count from 1. | Evaluated in DebugImageSaverNode.image_callback; state changes may affect later calls. | self.frame_count |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | if self.frame_count % self.save_every_n_frames != 0: | Conditional | Checks self.frame_count % self.save_every_n_frames != 0. | Only the matching branch executes in DebugImageSaverNode.image_callback. | Branch body |
| 72 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 75 | cv_image = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates cv_image from self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8'). | Evaluated in DebugImageSaverNode.image_callback; state changes may affect later calls. | cv_image |
| 76 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 77 | desired_encoding="bgr8" | Statement / continuation | Contributes desired_encoding="bgr8" to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | stamp_sec = msg.header.stamp.sec | Assignment / annotation | Updates stamp_sec from msg.header.stamp.sec. | Evaluated in DebugImageSaverNode.image_callback; state changes may affect later calls. | stamp_sec |
| 81 | stamp_nanosec = msg.header.stamp.nanosec | Assignment / annotation | Updates stamp_nanosec from msg.header.stamp.nanosec. | Evaluated in DebugImageSaverNode.image_callback; state changes may affect later calls. | stamp_nanosec |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | filename = ( | Assignment / annotation | Updates filename from f'{self.filename_prefix}_{self.saved_count:04d}_{stamp_sec}_{stamp_nanosec}.jpg'. | Evaluated in DebugImageSaverNode.image_callback; state changes may affect later calls. | filename |
| 84 | f"{self.filename_prefix}_" | Statement / continuation | Contributes f"{self.filename_prefix}_" to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 85 | f"{self.saved_count:04d}_" | Statement / continuation | Contributes f"{self.saved_count:04d}_" to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 86 | f"{stamp_sec}_{stamp_nanosec}.jpg" | Statement / continuation | Contributes f"{stamp_sec}_{stamp_nanosec}.jpg" to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 87 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | output_path = self.output_dir / filename | Assignment / annotation | Updates output_path from self.output_dir / filename. | Evaluated in DebugImageSaverNode.image_callback; state changes may affect later calls. | output_path |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | ok = cv2.imwrite(str(output_path), cv_image) | Assignment / annotation | Updates ok from cv2.imwrite(str(output_path), cv_image). | Evaluated in DebugImageSaverNode.image_callback; state changes may affect later calls. | ok |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | if not ok: | Conditional | Checks not ok. | Only the matching branch executes in DebugImageSaverNode.image_callback. | Branch body |
| 94 | raise RuntimeError(f"cv2.imwrite failed: {output_path}") | Exception | Raises RuntimeError(f'cv2.imwrite failed: {output_path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | self.saved_count += 1 | Assignment / annotation | Updates self.saved_count from 1. | Evaluated in DebugImageSaverNode.image_callback; state changes may affect later calls. | self.saved_count |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | self.get_logger().info(f"Saved image: {output_path}") | Function or method call | Applies self.get_logger().info to f'Saved image: {output_path}'. | Runs when DebugImageSaverNode.image_callback reaches the expression. | self.get_logger().info |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | if self.saved_count &gt;= self.max_images: | Conditional | Checks self.saved_count &gt;= self.max_images. | Only the matching branch executes in DebugImageSaverNode.image_callback. | Branch body |
| 101 | self.get_logger().info("Max image count reached. Shutting down.") | Function or method call | Applies self.get_logger().info to 'Max image count reached. Shutting down.'. | Runs when DebugImageSaverNode.image_callback reaches the expression. | self.get_logger().info |
| 102 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when DebugImageSaverNode.image_callback reaches the expression. | rclpy.shutdown |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in DebugImageSaverNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 105 | self.get_logger().error(f"Failed to save debug image: {error}") | Function or method call | Applies self.get_logger().error to f'Failed to save debug image: {error}'. | Runs when DebugImageSaverNode.image_callback reaches the expression. | self.get_logger().error |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 109 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | node = DebugImageSaverNode() | Assignment / annotation | Updates node from DebugImageSaverNode(). | Evaluated in main; state changes may affect later calls. | node |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 114 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 115 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 116 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 118 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 119 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 120 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 124 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-3a0d821d99c92f"></a>

#### 10.45 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 355 lines.
- Role extended camera node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py](part_002.md#f-9aa517a900a300).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py](part_002.md#f-f57f23ecd4f5de).
- Definitions ExtendedCameraNode L13, main L326, __init__ L19, configure_source L80, load_image L87, resize_image L107, load_sequence L147, generate_sequence_frame L188, sequence_frame_index L202, open_video L206, generate_video_frame L268, generate_image L302, destroy_node L318.

**Original source with line numbers**

```python
    1  from pathlib import Path
    2  import math
    3  import time
    4  
    5  import cv2
    6  import numpy as np
    7  import rclpy
    8  from rclpy.qos import qos_profile_sensor_data
    9  
   10  from .fake_camera_node import FakeCameraNode
   11  
   12  
   13  class ExtendedCameraNode(FakeCameraNode):
   14  
   15      IMAGE_EXTENSIONS = {
   16          ".jpg", ".jpeg", ".png", ".bmp", ".webp"
   17      }
   18  
   19      def __init__(self, *, qos=qos_profile_sensor_data):
   20          super().__init__(qos=qos)
   21          self.configure_source()
   22  
   23          self.static_image = None
   24          self.sequence_images = []
   25          self.sequence_paths = []
   26          self.sequence_index = -1
   27  
   28          self.video = None
   29          self.video_fps = 0.0
   30          self.video_frame_count = 0
   31          self.video_index = -1
   32          self.video_image = None
   33  
   34          if self.width <= 0 or self.height <= 0:
   35              raise ValueError("Invalid image dimensions")
   36  
   37          if (
   38              not math.isfinite(self.sequence_interval)
   39              or self.sequence_interval <= 0
   40          ):
   41              raise ValueError("Invalid sequence interval")
   42  
   43          if self.mode == "synthetic":
   44  
   45              if (self.width, self.height) != (640, 480):
   46                  raise ValueError(
   47                      "Synthetic mode requires 640x480"
   48                  )
   49  
   50          elif self.mode == "image":
   51  
   52              self.static_image = self.load_image(
   53                  Path(self.source).expanduser()
   54              )
   55  
   56          elif self.mode == "sequence":
   57  
   58              self.load_sequence()
   59  
   60          elif self.mode == "video":
   61  
   62              self.open_video()
   63  
   64          else:
   65  
   66              raise ValueError(
   67                  f"Unsupported camera mode: {self.mode}"
   68              )
   69  
   70          self.start_time = time.monotonic()
   71  
   72          self.get_logger().info(
   73              f"Camera mode: {self.mode}"
   74          )
   75  
   76          self.get_logger().info(
   77              f"Target FPS: {self.fps}"
   78          )
   79  
   80      def configure_source(self):
   81          self.mode = self.declare_parameter("mode", "synthetic").value
   82          self.source = self.declare_parameter("source", "").value
   83          self.width = self.declare_parameter("width", 640).value
   84          self.height = self.declare_parameter("height", 480).value
   85          self.sequence_interval = self.declare_parameter("sequence_interval", 3.0).value
   86  
   87      def load_image(self, path):
   88  
   89          if not path.is_file():
   90              raise FileNotFoundError(
   91                  f"Image not found: {path}"
   92              )
   93  
   94          image = cv2.imread(str(path))
   95  
   96          if image is None:
   97              raise ValueError(
   98                  f"Cannot decode image: {path}"
   99              )
  100  
  101          self.get_logger().info(
  102              f"Loaded image: {path.name}"
  103          )
  104  
  105          return self.resize_image(image)
  106  
  107      def resize_image(self, image):
  108  
  109          original_h, original_w = image.shape[:2]
  110  
  111          scale = min(
  112              self.width / original_w,
  113              self.height / original_h
  114          )
  115  
  116          new_w = max(1, int(original_w * scale))
  117          new_h = max(1, int(original_h * scale))
  118  
  119          interpolation = (
  120              cv2.INTER_AREA
  121              if scale < 1.0
  122              else cv2.INTER_LINEAR
  123          )
  124  
  125          resized = cv2.resize(
  126              image,
  127              (new_w, new_h),
  128              interpolation=interpolation
  129          )
  130  
  131          canvas = np.full(
  132              (self.height, self.width, 3),
  133              114,
  134              dtype=np.uint8
  135          )
  136  
  137          x = (self.width - new_w) // 2
  138          y = (self.height - new_h) // 2
  139  
  140          canvas[
  141              y:y + new_h,
  142              x:x + new_w
  143          ] = resized
  144  
  145          return canvas
  146  
  147      def load_sequence(self):
  148  
  149          directory = Path(self.source).expanduser()
  150  
  151          if not directory.is_dir():
  152              raise NotADirectoryError(
  153                  f"Invalid image directory: {directory}"
  154              )
  155  
  156          paths = sorted(
  157              path for path in directory.iterdir()
  158              if path.is_file()
  159              and path.suffix.lower() in self.IMAGE_EXTENSIONS
  160          )
  161  
  162          for path in paths:
  163  
  164              try:
  165  
  166                  image = self.load_image(path)
  167  
  168                  self.sequence_images.append(image)
  169                  self.sequence_paths.append(path)
  170  
  171              except (ValueError, OSError) as error:
  172  
  173                  self.get_logger().warning(str(error))
  174  
  175          if not self.sequence_images:
  176              raise RuntimeError(
  177                  "No valid images in sequence directory"
  178              )
  179  
  180          self.get_logger().info(
  181              f"Sequence images: {len(self.sequence_images)}"
  182          )
  183  
  184          self.get_logger().info(
  185              f"Seconds per image: {self.sequence_interval}"
  186          )
  187  
  188      def generate_sequence_frame(self):
  189          index = self.sequence_frame_index()
  190  
  191          if index != self.sequence_index:
  192  
  193              self.sequence_index = index
  194  
  195              self.get_logger().info(
  196                  f"Sequence image: "
  197                  f"{self.sequence_paths[index].name}"
  198              )
  199  
  200          return self.sequence_images[index].copy()
  201  
  202      def sequence_frame_index(self):
  203          elapsed = time.monotonic() - self.start_time
  204          return int(elapsed / self.sequence_interval) % len(self.sequence_images)
  205  
  206      def open_video(self):
  207  
  208          path = Path(self.source).expanduser()
  209  
  210          if not path.is_file():
  211              raise FileNotFoundError(
  212                  f"Video not found: {path}"
  213              )
  214  
  215          self.video = cv2.VideoCapture(str(path))
  216  
  217          try:
  218  
  219              if not self.video.isOpened():
  220                  raise RuntimeError(
  221                      f"Cannot open video: {path}"
  222                  )
  223  
  224              self.video_fps = self.video.get(
  225                  cv2.CAP_PROP_FPS
  226              )
  227  
  228              frame_count = self.video.get(
  229                  cv2.CAP_PROP_FRAME_COUNT
  230              )
  231  
  232              if (
  233                  not math.isfinite(self.video_fps)
  234                  or self.video_fps <= 0
  235                  or not math.isfinite(frame_count)
  236                  or frame_count < 1
  237              ):
  238                  raise RuntimeError(
  239                      "Invalid video metadata"
  240                  )
  241  
  242              self.video_frame_count = int(frame_count)
  243  
  244              success, frame = self.video.read()
  245  
  246              if not success:
  247                  raise RuntimeError(
  248                      "Cannot decode first video frame"
  249                  )
  250  
  251              self.video_image = self.resize_image(frame)
  252              self.video_index = 0
  253  
  254          except Exception:
  255  
  256              self.video.release()
  257              self.video = None
  258              raise
  259  
  260          self.get_logger().info(
  261              f"Video FPS: {self.video_fps:.2f}"
  262          )
  263  
  264          self.get_logger().info(
  265              f"Video frames: {self.video_frame_count}"
  266          )
  267  
  268      def generate_video_frame(self):
  269  
  270          elapsed = time.monotonic() - self.start_time
  271  
  272          target_index = (
  273              int(elapsed * self.video_fps)
  274              % self.video_frame_count
  275          )
  276  
  277          if target_index == self.video_index:
  278              return self.video_image.copy()
  279  
  280          if target_index != self.video_index + 1:
  281  
  282              if not self.video.set(
  283                  cv2.CAP_PROP_POS_FRAMES,
  284                  target_index
  285              ):
  286                  raise RuntimeError(
  287                      "Video seeking failed"
  288                  )
  289  
  290          success, frame = self.video.read()
  291  
  292          if not success:
  293              raise RuntimeError(
  294                  f"Cannot decode video frame {target_index}"
  295              )
  296  
  297          self.video_index = target_index
  298          self.video_image = self.resize_image(frame)
  299  
  300          return self.video_image.copy()
  301  
  302      def generate_image(self):
  303  
  304          if self.mode == "synthetic":
  305              return super().generate_image()
  306  
  307          if self.mode == "image":
  308              return self.static_image.copy()
  309  
  310          if self.mode == "sequence":
  311              return self.generate_sequence_frame()
  312  
  313          if self.mode == "video":
  314              return self.generate_video_frame()
  315  
  316          raise RuntimeError("Invalid camera mode")
  317  
  318      def destroy_node(self):
  319  
  320          if self.video is not None:
  321              self.video.release()
  322  
  323          return super().destroy_node()
  324  
  325  
  326  def main(args=None, *, node_type=ExtendedCameraNode):
  327  
  328      rclpy.init(args=args)
  329  
  330      node = None
  331  
  332      try:
  333  
  334          node = node_type()
  335          rclpy.spin(node)
  336  
  337      except KeyboardInterrupt:
  338  
  339          pass
  340  
  341      except rclpy.executors.ExternalShutdownException:
  342  
  343          pass
  344  
  345      finally:
  346  
  347          if node is not None:
  348              node.destroy_node()
  349  
  350          if rclpy.ok():
  351              rclpy.shutdown()
  352  
  353  
  354  if __name__ == "__main__":
  355      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from .fake_camera_node import FakeCameraNode | Python import | from .fake_camera_node import FakeCameraNode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class ExtendedCameraNode(FakeCameraNode): | Class definition | Binds ExtendedCameraNode with bases FakeCameraNode. | Class body is evaluated when the definition is reached. | ExtendedCameraNode |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | IMAGE_EXTENSIONS = { | Assignment / annotation | Updates IMAGE_EXTENSIONS from {'.jpg', '.jpeg', '.png', '.bmp', '.webp'}. | Evaluated in ExtendedCameraNode; state changes may affect later calls. | IMAGE_EXTENSIONS |
| 16 | ".jpg", ".jpeg", ".png", ".bmp", ".webp" | Statement / continuation | Contributes ".jpg", ".jpeg", ".png", ".bmp", ".webp" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode; effects depend on adjacent lines. | Enclosing construct |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def __init__(self, *, qos=qos_profile_sensor_data): | Function definition | Binds __init__ with arguments self, *, qos=qos_profile_sensor_data . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 20 | super().__init__(qos=qos) | Function or method call | Applies super().__init__ to the configured arguments. | Runs when ExtendedCameraNode.__init__ reaches the expression. | super().__init__ |
| 21 | self.configure_source() | Function or method call | Applies self.configure_source to the configured arguments. | Runs when ExtendedCameraNode.__init__ reaches the expression. | self.configure_source |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | self.static_image = None | Assignment / annotation | Updates self.static_image from None. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.static_image |
| 24 | self.sequence_images = [] | Assignment / annotation | Updates self.sequence_images from []. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.sequence_images |
| 25 | self.sequence_paths = [] | Assignment / annotation | Updates self.sequence_paths from []. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.sequence_paths |
| 26 | self.sequence_index = -1 | Assignment / annotation | Updates self.sequence_index from -1. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.sequence_index |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | self.video = None | Assignment / annotation | Updates self.video from None. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.video |
| 29 | self.video_fps = 0.0 | Assignment / annotation | Updates self.video_fps from 0.0. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.video_fps |
| 30 | self.video_frame_count = 0 | Assignment / annotation | Updates self.video_frame_count from 0. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.video_frame_count |
| 31 | self.video_index = -1 | Assignment / annotation | Updates self.video_index from -1. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.video_index |
| 32 | self.video_image = None | Assignment / annotation | Updates self.video_image from None. | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.video_image |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | if self.width &lt;= 0 or self.height &lt;= 0: | Conditional | Checks self.width &lt;= 0 or self.height &lt;= 0. | Only the matching branch executes in ExtendedCameraNode.__init__. | Branch body |
| 35 | raise ValueError("Invalid image dimensions") | Exception | Raises ValueError('Invalid image dimensions'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | if ( | Conditional | Checks not math.isfinite(self.sequence_interval) or self.sequence_interval &lt;= 0. | Only the matching branch executes in ExtendedCameraNode.__init__. | Branch body |
| 38 | not math.isfinite(self.sequence_interval) | Function or method call | Applies math.isfinite to self.sequence_interval. | Runs when ExtendedCameraNode.__init__ reaches the expression. | math.isfinite |
| 39 | or self.sequence_interval &lt;= 0 | Statement / continuation | Contributes or self.sequence_interval &lt;= 0 to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 40 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 41 | raise ValueError("Invalid sequence interval") | Exception | Raises ValueError('Invalid sequence interval'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | if self.mode == "synthetic": | Conditional | Checks self.mode == 'synthetic'. | Only the matching branch executes in ExtendedCameraNode.__init__. | Branch body |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | if (self.width, self.height) != (640, 480): | Conditional | Checks (self.width, self.height) != (640, 480). | Only the matching branch executes in ExtendedCameraNode.__init__. | Branch body |
| 46 | raise ValueError( | Exception | Raises ValueError('Synthetic mode requires 640x480'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 47 | "Synthetic mode requires 640x480" | Statement / continuation | Contributes "Synthetic mode requires 640x480" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 48 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | elif self.mode == "image": | Conditional | Checks self.mode == 'image'. | Only the matching branch executes in ExtendedCameraNode.__init__. | Branch body |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | self.static_image = self.load_image( | Assignment / annotation | Updates self.static_image from self.load_image(Path(self.source).expanduser()). | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.static_image |
| 53 | Path(self.source).expanduser() | Function or method call | Applies Path(self.source).expanduser to the configured arguments. | Runs when ExtendedCameraNode.__init__ reaches the expression. | Path(self.source).expanduser |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | elif self.mode == "sequence": | Conditional | Checks self.mode == 'sequence'. | Only the matching branch executes in ExtendedCameraNode.__init__. | Branch body |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | self.load_sequence() | Function or method call | Applies self.load_sequence to the configured arguments. | Runs when ExtendedCameraNode.__init__ reaches the expression. | self.load_sequence |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | elif self.mode == "video": | Conditional | Checks self.mode == 'video'. | Only the matching branch executes in ExtendedCameraNode.__init__. | Branch body |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | self.open_video() | Function or method call | Applies self.open_video to the configured arguments. | Runs when ExtendedCameraNode.__init__ reaches the expression. | self.open_video |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | raise ValueError( | Exception | Raises ValueError(f'Unsupported camera mode: {self.mode}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 67 | f"Unsupported camera mode: {self.mode}" | Statement / continuation | Contributes f"Unsupported camera mode: {self.mode}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 68 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | self.start_time = time.monotonic() | Assignment / annotation | Updates self.start_time from time.monotonic(). | Evaluated in ExtendedCameraNode.__init__; state changes may affect later calls. | self.start_time |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Camera mode: {self.mode}'. | Runs when ExtendedCameraNode.__init__ reaches the expression. | self.get_logger().info |
| 73 | f"Camera mode: {self.mode}" | Statement / continuation | Contributes f"Camera mode: {self.mode}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 74 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Target FPS: {self.fps}'. | Runs when ExtendedCameraNode.__init__ reaches the expression. | self.get_logger().info |
| 77 | f"Target FPS: {self.fps}" | Statement / continuation | Contributes f"Target FPS: {self.fps}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def configure_source(self): | Function definition | Binds configure_source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | configure_source |
| 81 | self.mode = self.declare_parameter("mode", "synthetic").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'mode', 'synthetic'. Runs in ExtendedCameraNode.configure_source. | self.declare_parameter |
| 82 | self.source = self.declare_parameter("source", "").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'source', ''. Runs in ExtendedCameraNode.configure_source. | self.declare_parameter |
| 83 | self.width = self.declare_parameter("width", 640).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'width', 640. Runs in ExtendedCameraNode.configure_source. | self.declare_parameter |
| 84 | self.height = self.declare_parameter("height", 480).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'height', 480. Runs in ExtendedCameraNode.configure_source. | self.declare_parameter |
| 85 | self.sequence_interval = self.declare_parameter("sequence_interval", 3.0).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'sequence_interval', 3.0. Runs in ExtendedCameraNode.configure_source. | self.declare_parameter |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | def load_image(self, path): | Function definition | Binds load_image with arguments self, path . | Defines the callable during module or class initialization; body runs on invocation. | load_image |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | if not path.is_file(): | Conditional | Checks not path.is_file(). | Only the matching branch executes in ExtendedCameraNode.load_image. | Branch body |
| 90 | raise FileNotFoundError( | Exception | Raises FileNotFoundError(f'Image not found: {path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 91 | f"Image not found: {path}" | Statement / continuation | Contributes f"Image not found: {path}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.load_image; effects depend on adjacent lines. | Enclosing construct |
| 92 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | image = cv2.imread(str(path)) | Assignment / annotation | Updates image from cv2.imread(str(path)). | Evaluated in ExtendedCameraNode.load_image; state changes may affect later calls. | image |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | if image is None: | Conditional | Checks image is None. | Only the matching branch executes in ExtendedCameraNode.load_image. | Branch body |
| 97 | raise ValueError( | Exception | Raises ValueError(f'Cannot decode image: {path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 98 | f"Cannot decode image: {path}" | Statement / continuation | Contributes f"Cannot decode image: {path}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.load_image; effects depend on adjacent lines. | Enclosing construct |
| 99 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Loaded image: {path.name}'. | Runs when ExtendedCameraNode.load_image reaches the expression. | self.get_logger().info |
| 102 | f"Loaded image: {path.name}" | Statement / continuation | Contributes f"Loaded image: {path.name}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.load_image; effects depend on adjacent lines. | Enclosing construct |
| 103 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | return self.resize_image(image) | Return | Exits with self.resize_image(image). | Control and any result return to the caller. | Caller |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | def resize_image(self, image): | Function definition | Binds resize_image with arguments self, image . | Defines the callable during module or class initialization; body runs on invocation. | resize_image |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | original_h, original_w = image.shape[:2] | Assignment / annotation | Updates (original_h, original_w) from image.shape[:2]. | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | (original_h, original_w) |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | scale = min( | Assignment / annotation | Updates scale from min(self.width / original_w, self.height / original_h). | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | scale |
| 112 | self.width / original_w, | Statement / continuation | Contributes self.width / original_w, to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 113 | self.height / original_h | Statement / continuation | Contributes self.height / original_h to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | new_w = max(1, int(original_w * scale)) | Assignment / annotation | Updates new_w from max(1, int(original_w * scale)). | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | new_w |
| 117 | new_h = max(1, int(original_h * scale)) | Assignment / annotation | Updates new_h from max(1, int(original_h * scale)). | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | new_h |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | interpolation = ( | Assignment / annotation | Updates interpolation from cv2.INTER_AREA if scale &lt; 1.0 else cv2.INTER_LINEAR. | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | interpolation |
| 120 | cv2.INTER_AREA | Statement / continuation | Contributes cv2.INTER_AREA to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 121 | if scale &lt; 1.0 | Statement / continuation | Contributes if scale &lt; 1.0 to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 122 | else cv2.INTER_LINEAR | Statement / continuation | Contributes else cv2.INTER_LINEAR to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 123 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | resized = cv2.resize( | Assignment / annotation | Updates resized from cv2.resize(image, (new_w, new_h), interpolation=interpolation). | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | resized |
| 126 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 127 | (new_w, new_h), | Statement / continuation | Contributes (new_w, new_h), to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 128 | interpolation=interpolation | Statement / continuation | Contributes interpolation=interpolation to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 129 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | canvas = np.full( | Assignment / annotation | Updates canvas from np.full((self.height, self.width, 3), 114, dtype=np.uint8). | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | canvas |
| 132 | (self.height, self.width, 3), | Statement / continuation | Contributes (self.height, self.width, 3), to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 133 | 114, | Statement / continuation | Contributes 114, to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 134 | dtype=np.uint8 | Statement / continuation | Contributes dtype=np.uint8 to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 135 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | x = (self.width - new_w) // 2 | Assignment / annotation | Updates x from (self.width - new_w) // 2. | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | x |
| 138 | y = (self.height - new_h) // 2 | Assignment / annotation | Updates y from (self.height - new_h) // 2. | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | y |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | canvas[ | Assignment / annotation | Updates canvas[y:y + new_h, x:x + new_w] from resized. | Evaluated in ExtendedCameraNode.resize_image; state changes may affect later calls. | canvas[y:y + new_h, x:x + new_w] |
| 141 | y:y + new_h, | Statement / continuation | Contributes y:y + new_h, to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 142 | x:x + new_w | Statement / continuation | Contributes x:x + new_w to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 143 | ] = resized | Statement / continuation | Contributes ] = resized to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.resize_image; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | return canvas | Return | Exits with canvas. | Control and any result return to the caller. | Caller |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | def load_sequence(self): | Function definition | Binds load_sequence with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | load_sequence |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | directory = Path(self.source).expanduser() | Assignment / annotation | Updates directory from Path(self.source).expanduser(). | Evaluated in ExtendedCameraNode.load_sequence; state changes may affect later calls. | directory |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | if not directory.is_dir(): | Conditional | Checks not directory.is_dir(). | Only the matching branch executes in ExtendedCameraNode.load_sequence. | Branch body |
| 152 | raise NotADirectoryError( | Exception | Raises NotADirectoryError(f'Invalid image directory: {directory}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 153 | f"Invalid image directory: {directory}" | Statement / continuation | Contributes f"Invalid image directory: {directory}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.load_sequence; effects depend on adjacent lines. | Enclosing construct |
| 154 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | paths = sorted( | Assignment / annotation | Updates paths from sorted((path for path in directory.iterdir() if path.is_file() and path.suffix.lower() in self.IMAGE_EXTENSIONS)). | Evaluated in ExtendedCameraNode.load_sequence; state changes may affect later calls. | paths |
| 157 | path for path in directory.iterdir() | Function or method call | Applies directory.iterdir to the configured arguments. | Runs when ExtendedCameraNode.load_sequence reaches the expression. | directory.iterdir |
| 158 | if path.is_file() | Function or method call | Applies path.is_file to the configured arguments. | Runs when ExtendedCameraNode.load_sequence reaches the expression. | path.is_file |
| 159 | and path.suffix.lower() in self.IMAGE_EXTENSIONS | Function or method call | Applies path.suffix.lower to the configured arguments. | Runs when ExtendedCameraNode.load_sequence reaches the expression. | path.suffix.lower |
| 160 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | for path in paths: | Iteration | Binds path for members of paths. | Repeats the enclosed operations in ExtendedCameraNode.load_sequence. | Loop body |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.load_sequence; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | image = self.load_image(path) | Assignment / annotation | Updates image from self.load_image(path). | Evaluated in ExtendedCameraNode.load_sequence; state changes may affect later calls. | image |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | self.sequence_images.append(image) | Function or method call | Applies self.sequence_images.append to image. | Runs when ExtendedCameraNode.load_sequence reaches the expression. | self.sequence_images.append |
| 169 | self.sequence_paths.append(path) | Function or method call | Applies self.sequence_paths.append to path. | Runs when ExtendedCameraNode.load_sequence reaches the expression. | self.sequence_paths.append |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | except (ValueError, OSError) as error: | Statement / continuation | Contributes except (ValueError, OSError) as error: to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.load_sequence; effects depend on adjacent lines. | Enclosing construct |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | self.get_logger().warning(str(error)) | Function or method call | Applies self.get_logger().warning to str(error). | Runs when ExtendedCameraNode.load_sequence reaches the expression. | self.get_logger().warning |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | if not self.sequence_images: | Conditional | Checks not self.sequence_images. | Only the matching branch executes in ExtendedCameraNode.load_sequence. | Branch body |
| 176 | raise RuntimeError( | Exception | Raises RuntimeError('No valid images in sequence directory'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 177 | "No valid images in sequence directory" | Statement / continuation | Contributes "No valid images in sequence directory" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.load_sequence; effects depend on adjacent lines. | Enclosing construct |
| 178 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Sequence images: {len(self.sequence_images)}'. | Runs when ExtendedCameraNode.load_sequence reaches the expression. | self.get_logger().info |
| 181 | f"Sequence images: {len(self.sequence_images)}" | Function or method call | Applies len to self.sequence_images. | Runs when ExtendedCameraNode.load_sequence reaches the expression. | len |
| 182 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Seconds per image: {self.sequence_interval}'. | Runs when ExtendedCameraNode.load_sequence reaches the expression. | self.get_logger().info |
| 185 | f"Seconds per image: {self.sequence_interval}" | Statement / continuation | Contributes f"Seconds per image: {self.sequence_interval}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.load_sequence; effects depend on adjacent lines. | Enclosing construct |
| 186 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | def generate_sequence_frame(self): | Function definition | Binds generate_sequence_frame with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | generate_sequence_frame |
| 189 | index = self.sequence_frame_index() | Assignment / annotation | Updates index from self.sequence_frame_index(). | Evaluated in ExtendedCameraNode.generate_sequence_frame; state changes may affect later calls. | index |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | if index != self.sequence_index: | Conditional | Checks index != self.sequence_index. | Only the matching branch executes in ExtendedCameraNode.generate_sequence_frame. | Branch body |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | self.sequence_index = index | Assignment / annotation | Updates self.sequence_index from index. | Evaluated in ExtendedCameraNode.generate_sequence_frame; state changes may affect later calls. | self.sequence_index |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Sequence image: {self.sequence_paths[index].name}'. | Runs when ExtendedCameraNode.generate_sequence_frame reaches the expression. | self.get_logger().info |
| 196 | f"Sequence image: " | Statement / continuation | Contributes f"Sequence image: " to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.generate_sequence_frame; effects depend on adjacent lines. | Enclosing construct |
| 197 | f"{self.sequence_paths[index].name}" | Statement / continuation | Contributes f"{self.sequence_paths[index].name}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.generate_sequence_frame; effects depend on adjacent lines. | Enclosing construct |
| 198 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | return self.sequence_images[index].copy() | Return | Exits with self.sequence_images[index].copy(). | Control and any result return to the caller. | Caller |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | def sequence_frame_index(self): | Function definition | Binds sequence_frame_index with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sequence_frame_index |
| 203 | elapsed = time.monotonic() - self.start_time | Assignment / annotation | Updates elapsed from time.monotonic() - self.start_time. | Evaluated in ExtendedCameraNode.sequence_frame_index; state changes may affect later calls. | elapsed |
| 204 | return int(elapsed / self.sequence_interval) % len(self.sequence_images) | Return | Exits with int(elapsed / self.sequence_interval) % len(self.sequence_images). | Control and any result return to the caller. | Caller |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | def open_video(self): | Function definition | Binds open_video with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | open_video |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | path = Path(self.source).expanduser() | Assignment / annotation | Updates path from Path(self.source).expanduser(). | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | path |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | if not path.is_file(): | Conditional | Checks not path.is_file(). | Only the matching branch executes in ExtendedCameraNode.open_video. | Branch body |
| 211 | raise FileNotFoundError( | Exception | Raises FileNotFoundError(f'Video not found: {path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 212 | f"Video not found: {path}" | Statement / continuation | Contributes f"Video not found: {path}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 213 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | self.video = cv2.VideoCapture(str(path)) | Assignment / annotation | Updates self.video from cv2.VideoCapture(str(path)). | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | self.video |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | if not self.video.isOpened(): | Conditional | Checks not self.video.isOpened(). | Only the matching branch executes in ExtendedCameraNode.open_video. | Branch body |
| 220 | raise RuntimeError( | Exception | Raises RuntimeError(f'Cannot open video: {path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 221 | f"Cannot open video: {path}" | Statement / continuation | Contributes f"Cannot open video: {path}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 222 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | self.video_fps = self.video.get( | Assignment / annotation | Updates self.video_fps from self.video.get(cv2.CAP_PROP_FPS). | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | self.video_fps |
| 225 | cv2.CAP_PROP_FPS | Statement / continuation | Contributes cv2.CAP_PROP_FPS to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 226 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | frame_count = self.video.get( | Assignment / annotation | Updates frame_count from self.video.get(cv2.CAP_PROP_FRAME_COUNT). | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | frame_count |
| 229 | cv2.CAP_PROP_FRAME_COUNT | Statement / continuation | Contributes cv2.CAP_PROP_FRAME_COUNT to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 230 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | if ( | Conditional | Checks not math.isfinite(self.video_fps) or self.video_fps &lt;= 0 or (not math.isfinite(frame_count)) or (frame_count &lt; 1). | Only the matching branch executes in ExtendedCameraNode.open_video. | Branch body |
| 233 | not math.isfinite(self.video_fps) | Function or method call | Applies math.isfinite to self.video_fps. | Runs when ExtendedCameraNode.open_video reaches the expression. | math.isfinite |
| 234 | or self.video_fps &lt;= 0 | Statement / continuation | Contributes or self.video_fps &lt;= 0 to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 235 | or not math.isfinite(frame_count) | Function or method call | Applies math.isfinite to frame_count. | Runs when ExtendedCameraNode.open_video reaches the expression. | math.isfinite |
| 236 | or frame_count &lt; 1 | Statement / continuation | Contributes or frame_count &lt; 1 to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 237 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 238 | raise RuntimeError( | Exception | Raises RuntimeError('Invalid video metadata'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 239 | "Invalid video metadata" | Statement / continuation | Contributes "Invalid video metadata" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 240 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | self.video_frame_count = int(frame_count) | Assignment / annotation | Updates self.video_frame_count from int(frame_count). | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | self.video_frame_count |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | success, frame = self.video.read() | Assignment / annotation | Updates (success, frame) from self.video.read(). | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | (success, frame) |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | if not success: | Conditional | Checks not success. | Only the matching branch executes in ExtendedCameraNode.open_video. | Branch body |
| 247 | raise RuntimeError( | Exception | Raises RuntimeError('Cannot decode first video frame'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 248 | "Cannot decode first video frame" | Statement / continuation | Contributes "Cannot decode first video frame" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 249 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | self.video_image = self.resize_image(frame) | Assignment / annotation | Updates self.video_image from self.resize_image(frame). | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | self.video_image |
| 252 | self.video_index = 0 | Assignment / annotation | Updates self.video_index from 0. | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | self.video_index |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | except Exception: | Statement / continuation | Contributes except Exception: to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | self.video.release() | Function or method call | Applies self.video.release to the configured arguments. | Runs when ExtendedCameraNode.open_video reaches the expression. | self.video.release |
| 257 | self.video = None | Assignment / annotation | Updates self.video from None. | Evaluated in ExtendedCameraNode.open_video; state changes may affect later calls. | self.video |
| 258 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Video FPS: {self.video_fps:.2f}'. | Runs when ExtendedCameraNode.open_video reaches the expression. | self.get_logger().info |
| 261 | f"Video FPS: {self.video_fps:.2f}" | Statement / continuation | Contributes f"Video FPS: {self.video_fps:.2f}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 262 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Video frames: {self.video_frame_count}'. | Runs when ExtendedCameraNode.open_video reaches the expression. | self.get_logger().info |
| 265 | f"Video frames: {self.video_frame_count}" | Statement / continuation | Contributes f"Video frames: {self.video_frame_count}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.open_video; effects depend on adjacent lines. | Enclosing construct |
| 266 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | def generate_video_frame(self): | Function definition | Binds generate_video_frame with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | generate_video_frame |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | elapsed = time.monotonic() - self.start_time | Assignment / annotation | Updates elapsed from time.monotonic() - self.start_time. | Evaluated in ExtendedCameraNode.generate_video_frame; state changes may affect later calls. | elapsed |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | target_index = ( | Assignment / annotation | Updates target_index from int(elapsed * self.video_fps) % self.video_frame_count. | Evaluated in ExtendedCameraNode.generate_video_frame; state changes may affect later calls. | target_index |
| 273 | int(elapsed * self.video_fps) | Function or method call | Applies int to elapsed * self.video_fps. | Runs when ExtendedCameraNode.generate_video_frame reaches the expression. | int |
| 274 | % self.video_frame_count | Statement / continuation | Contributes % self.video_frame_count to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.generate_video_frame; effects depend on adjacent lines. | Enclosing construct |
| 275 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | if target_index == self.video_index: | Conditional | Checks target_index == self.video_index. | Only the matching branch executes in ExtendedCameraNode.generate_video_frame. | Branch body |
| 278 | return self.video_image.copy() | Return | Exits with self.video_image.copy(). | Control and any result return to the caller. | Caller |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | if target_index != self.video_index + 1: | Conditional | Checks target_index != self.video_index + 1. | Only the matching branch executes in ExtendedCameraNode.generate_video_frame. | Branch body |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | if not self.video.set( | Conditional | Checks not self.video.set(cv2.CAP_PROP_POS_FRAMES, target_index). | Only the matching branch executes in ExtendedCameraNode.generate_video_frame. | Branch body |
| 283 | cv2.CAP_PROP_POS_FRAMES, | Statement / continuation | Contributes cv2.CAP_PROP_POS_FRAMES, to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.generate_video_frame; effects depend on adjacent lines. | Enclosing construct |
| 284 | target_index | Statement / continuation | Contributes target_index to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.generate_video_frame; effects depend on adjacent lines. | Enclosing construct |
| 285 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.generate_video_frame; effects depend on adjacent lines. | Enclosing construct |
| 286 | raise RuntimeError( | Exception | Raises RuntimeError('Video seeking failed'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 287 | "Video seeking failed" | Statement / continuation | Contributes "Video seeking failed" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.generate_video_frame; effects depend on adjacent lines. | Enclosing construct |
| 288 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | success, frame = self.video.read() | Assignment / annotation | Updates (success, frame) from self.video.read(). | Evaluated in ExtendedCameraNode.generate_video_frame; state changes may affect later calls. | (success, frame) |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | if not success: | Conditional | Checks not success. | Only the matching branch executes in ExtendedCameraNode.generate_video_frame. | Branch body |
| 293 | raise RuntimeError( | Exception | Raises RuntimeError(f'Cannot decode video frame {target_index}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 294 | f"Cannot decode video frame {target_index}" | Statement / continuation | Contributes f"Cannot decode video frame {target_index}" to the surrounding expression, declaration or configuration. | Interpreted in ExtendedCameraNode.generate_video_frame; effects depend on adjacent lines. | Enclosing construct |
| 295 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | self.video_index = target_index | Assignment / annotation | Updates self.video_index from target_index. | Evaluated in ExtendedCameraNode.generate_video_frame; state changes may affect later calls. | self.video_index |
| 298 | self.video_image = self.resize_image(frame) | Assignment / annotation | Updates self.video_image from self.resize_image(frame). | Evaluated in ExtendedCameraNode.generate_video_frame; state changes may affect later calls. | self.video_image |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | return self.video_image.copy() | Return | Exits with self.video_image.copy(). | Control and any result return to the caller. | Caller |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | def generate_image(self): | Function definition | Binds generate_image with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | generate_image |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | if self.mode == "synthetic": | Conditional | Checks self.mode == 'synthetic'. | Only the matching branch executes in ExtendedCameraNode.generate_image. | Branch body |
| 305 | return super().generate_image() | Return | Exits with super().generate_image(). | Control and any result return to the caller. | Caller |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | if self.mode == "image": | Conditional | Checks self.mode == 'image'. | Only the matching branch executes in ExtendedCameraNode.generate_image. | Branch body |
| 308 | return self.static_image.copy() | Return | Exits with self.static_image.copy(). | Control and any result return to the caller. | Caller |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | if self.mode == "sequence": | Conditional | Checks self.mode == 'sequence'. | Only the matching branch executes in ExtendedCameraNode.generate_image. | Branch body |
| 311 | return self.generate_sequence_frame() | Return | Exits with self.generate_sequence_frame(). | Control and any result return to the caller. | Caller |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | if self.mode == "video": | Conditional | Checks self.mode == 'video'. | Only the matching branch executes in ExtendedCameraNode.generate_image. | Branch body |
| 314 | return self.generate_video_frame() | Return | Exits with self.generate_video_frame(). | Control and any result return to the caller. | Caller |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | raise RuntimeError("Invalid camera mode") | Exception | Raises RuntimeError('Invalid camera mode'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | def destroy_node(self): | Function definition | Binds destroy_node with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | destroy_node |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | if self.video is not None: | Conditional | Checks self.video is not None. | Only the matching branch executes in ExtendedCameraNode.destroy_node. | Branch body |
| 321 | self.video.release() | Function or method call | Applies self.video.release to the configured arguments. | Runs when ExtendedCameraNode.destroy_node reaches the expression. | self.video.release |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | return super().destroy_node() | Return | Exits with super().destroy_node(). | Control and any result return to the caller. | Caller |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | def main(args=None, *, node_type=ExtendedCameraNode): | Function definition | Binds main with arguments args=None, *, node_type=ExtendedCameraNode . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | node = None | Assignment / annotation | Updates node from None. | Evaluated in main; state changes may affect later calls. | node |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | node = node_type() | Assignment / annotation | Updates node from node_type(). | Evaluated in main; state changes may affect later calls. | node |
| 335 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 338 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 339 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | except rclpy.executors.ExternalShutdownException: | Statement / continuation | Contributes except rclpy.executors.ExternalShutdownException: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | if node is not None: | Conditional | Checks node is not None. | Only the matching branch executes in main. | Branch body |
| 348 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 351 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 355 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-d42295372390a3"></a>

#### 10.46 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_detector_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 783 lines.
- Role face detector node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions FaceDetectorNode L17, main L756, __init__ L19, _initialize_detector L224, _image_callback L277, _convert_faces L375, _publish_detections L516, _publish_debug_image L612, _log_runtime_status L730.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import json
    4  import time
    5  from typing import Any, Dict, List
    6  
    7  import cv2
    8  import numpy as np
    9  import rclpy
   10  
   11  from cv_bridge import CvBridge
   12  from rclpy.node import Node
   13  from sensor_msgs.msg import Image
   14  from std_msgs.msg import String
   15  
   16  
   17  class FaceDetectorNode(Node):
   18  
   19      def __init__(self):
   20          super().__init__('face_detector_node')
   21  
   22          # ------------------------------------------------------------
   23          # Parameters
   24          # ------------------------------------------------------------
   25  
   26          self.declare_parameter(
   27              'camera_topic',
   28              '/camera/color/image_raw'
   29          )
   30  
   31          self.declare_parameter(
   32              'faces_topic',
   33              '/humanoid/perception/faces'
   34          )
   35  
   36          self.declare_parameter(
   37              'debug_image_topic',
   38              '/humanoid/perception/face_detection/image'
   39          )
   40  
   41          self.declare_parameter(
   42              'model_root',
   43              ''
   44          )
   45  
   46          self.declare_parameter(
   47              'model_name',
   48              'buffalo_l'
   49          )
   50  
   51          self.declare_parameter(
   52              'det_size',
   53              640
   54          )
   55  
   56          self.declare_parameter(
   57              'detection_threshold',
   58              0.50
   59          )
   60  
   61          self.declare_parameter(
   62              'publish_debug_image',
   63              True
   64          )
   65  
   66          self.declare_parameter(
   67              'process_every_n_frames',
   68              1
   69          )
   70  
   71          # ------------------------------------------------------------
   72          # Read parameters
   73          # ------------------------------------------------------------
   74  
   75          self.camera_topic = (
   76              self.get_parameter('camera_topic')
   77              .get_parameter_value()
   78              .string_value
   79          )
   80  
   81          self.faces_topic = (
   82              self.get_parameter('faces_topic')
   83              .get_parameter_value()
   84              .string_value
   85          )
   86  
   87          self.debug_image_topic = (
   88              self.get_parameter('debug_image_topic')
   89              .get_parameter_value()
   90              .string_value
   91          )
   92  
   93          self.model_root = (
   94              self.get_parameter('model_root')
   95              .get_parameter_value()
   96              .string_value
   97          )
   98  
   99          self.model_name = (
  100              self.get_parameter('model_name')
  101              .get_parameter_value()
  102              .string_value
  103          )
  104  
  105          self.det_size = (
  106              self.get_parameter('det_size')
  107              .get_parameter_value()
  108              .integer_value
  109          )
  110  
  111          self.detection_threshold = (
  112              self.get_parameter('detection_threshold')
  113              .get_parameter_value()
  114              .double_value
  115          )
  116  
  117          self.publish_debug_image = (
  118              self.get_parameter('publish_debug_image')
  119              .get_parameter_value()
  120              .bool_value
  121          )
  122  
  123          self.process_every_n_frames = max(
  124              1,
  125              self.get_parameter('process_every_n_frames')
  126              .get_parameter_value()
  127              .integer_value
  128          )
  129  
  130          # ------------------------------------------------------------
  131          # Runtime state
  132          # ------------------------------------------------------------
  133  
  134          self.bridge = CvBridge()
  135  
  136          self.frame_count = 0
  137          self.processed_frame_count = 0
  138  
  139          self.last_log_time = time.monotonic()
  140  
  141          self.face_app = None
  142  
  143          # ------------------------------------------------------------
  144          # Initialize detector
  145          # ------------------------------------------------------------
  146  
  147          self._initialize_detector()
  148  
  149          # ------------------------------------------------------------
  150          # Publishers
  151          # ------------------------------------------------------------
  152  
  153          self.faces_publisher = self.create_publisher(
  154              String,
  155              self.faces_topic,
  156              10
  157          )
  158  
  159          self.debug_image_publisher = self.create_publisher(
  160              Image,
  161              self.debug_image_topic,
  162              10
  163          )
  164  
  165          # ------------------------------------------------------------
  166          # Subscriber
  167          # ------------------------------------------------------------
  168  
  169          self.image_subscription = self.create_subscription(
  170              Image,
  171              self.camera_topic,
  172              self._image_callback,
  173              10
  174          )
  175  
  176          self.get_logger().info(
  177              '============================================================'
  178          )
  179  
  180          self.get_logger().info(
  181              'HUMANOID FACE DETECTOR NODE STARTED'
  182          )
  183  
  184          self.get_logger().info(
  185              f'camera_topic={self.camera_topic}'
  186          )
  187  
  188          self.get_logger().info(
  189              f'faces_topic={self.faces_topic}'
  190          )
  191  
  192          self.get_logger().info(
  193              f'debug_image_topic={self.debug_image_topic}'
  194          )
  195  
  196          self.get_logger().info(
  197              f'model_name={self.model_name}'
  198          )
  199  
  200          self.get_logger().info(
  201              f'model_root={self.model_root or "DEFAULT"}'
  202          )
  203  
  204          self.get_logger().info(
  205              f'det_size={self.det_size}'
  206          )
  207  
  208          self.get_logger().info(
  209              f'detection_threshold={self.detection_threshold}'
  210          )
  211  
  212          self.get_logger().info(
  213              f'process_every_n_frames={self.process_every_n_frames}'
  214          )
  215  
  216          self.get_logger().info(
  217              '============================================================'
  218          )
  219  
  220      # ================================================================
  221      # Detector initialization
  222      # ================================================================
  223  
  224      def _initialize_detector(self):
  225  
  226          try:
  227              import insightface
  228              from insightface.app import FaceAnalysis
  229  
  230              self.get_logger().info(
  231                  'InsightFace import PASS'
  232              )
  233  
  234              kwargs = {
  235                  'name': self.model_name,
  236                  'providers': [
  237                      'CPUExecutionProvider'
  238                  ],
  239              }
  240  
  241              if self.model_root:
  242                  kwargs['root'] = self.model_root
  243  
  244              self.get_logger().info(
  245                  'Creating InsightFace FaceAnalysis...'
  246              )
  247  
  248              self.face_app = FaceAnalysis(
  249                  **kwargs
  250              )
  251  
  252              self.face_app.prepare(
  253                  ctx_id=-1,
  254                  det_size=(
  255                      self.det_size,
  256                      self.det_size,
  257                  )
  258              )
  259  
  260              self.get_logger().info(
  261                  'SCRFD detector initialization PASS'
  262              )
  263  
  264          except Exception as exc:
  265  
  266              self.get_logger().error(
  267                  'SCRFD detector initialization FAIL: '
  268                  f'{type(exc).__name__}: {exc}'
  269              )
  270  
  271              self.face_app = None
  272  
  273      # ================================================================
  274      # Image callback
  275      # ================================================================
  276  
  277      def _image_callback(
  278          self,
  279          msg: Image
  280      ):
  281  
  282          self.frame_count += 1
  283  
  284          if (
  285              self.frame_count
  286              % self.process_every_n_frames
  287              != 0
  288          ):
  289              return
  290  
  291          if self.face_app is None:
  292  
  293              self.get_logger().error(
  294                  'Detector is unavailable.'
  295              )
  296  
  297              return
  298  
  299          try:
  300  
  301              frame = self.bridge.imgmsg_to_cv2(
  302                  msg,
  303                  desired_encoding='bgr8'
  304              )
  305  
  306          except Exception as exc:
  307  
  308              self.get_logger().error(
  309                  'cv_bridge conversion failed: '
  310                  f'{type(exc).__name__}: {exc}'
  311              )
  312  
  313              return
  314  
  315          if frame is None:
  316  
  317              self.get_logger().warning(
  318                  'Received empty image frame.'
  319              )
  320  
  321              return
  322  
  323          start_time = time.perf_counter()
  324  
  325          try:
  326  
  327              detected_faces = self.face_app.get(
  328                  frame
  329              )
  330  
  331          except Exception as exc:
  332  
  333              self.get_logger().error(
  334                  'Face detection inference failed: '
  335                  f'{type(exc).__name__}: {exc}'
  336              )
  337  
  338              return
  339  
  340          inference_ms = (
  341              time.perf_counter() - start_time
  342          ) * 1000.0
  343  
  344          self.processed_frame_count += 1
  345  
  346          detections = self._convert_faces(
  347              detected_faces,
  348              frame.shape
  349          )
  350  
  351          self._publish_detections(
  352              msg,
  353              detections,
  354              inference_ms,
  355              frame.shape
  356          )
  357  
  358          if self.publish_debug_image:
  359  
  360              self._publish_debug_image(
  361                  msg,
  362                  frame,
  363                  detections
  364              )
  365  
  366          self._log_runtime_status(
  367              detections,
  368              inference_ms
  369          )
  370  
  371      # ================================================================
  372      # Convert InsightFace output
  373      # ================================================================
  374  
  375      def _convert_faces(
  376          self,
  377          faces,
  378          frame_shape
  379      ) -> List[Dict[str, Any]]:
  380  
  381          frame_height = int(
  382              frame_shape[0]
  383          )
  384  
  385          frame_width = int(
  386              frame_shape[1]
  387          )
  388  
  389          output = []
  390  
  391          for face_index, face in enumerate(
  392              faces
  393          ):
  394  
  395              score = float(
  396                  getattr(
  397                      face,
  398                      'det_score',
  399                      0.0
  400                  )
  401              )
  402  
  403              if (
  404                  score
  405                  < self.detection_threshold
  406              ):
  407                  continue
  408  
  409              bbox = np.asarray(
  410                  face.bbox,
  411                  dtype=np.float32
  412              )
  413  
  414              if bbox.size != 4:
  415                  continue
  416  
  417              x1 = float(
  418                  np.clip(
  419                      bbox[0],
  420                      0,
  421                      frame_width - 1
  422                  )
  423              )
  424  
  425              y1 = float(
  426                  np.clip(
  427                      bbox[1],
  428                      0,
  429                      frame_height - 1
  430                  )
  431              )
  432  
  433              x2 = float(
  434                  np.clip(
  435                      bbox[2],
  436                      0,
  437                      frame_width - 1
  438                  )
  439              )
  440  
  441              y2 = float(
  442                  np.clip(
  443                      bbox[3],
  444                      0,
  445                      frame_height - 1
  446                  )
  447              )
  448  
  449              landmarks = []
  450  
  451              kps = getattr(
  452                  face,
  453                  'kps',
  454                  None
  455              )
  456  
  457              if kps is not None:
  458  
  459                  for point in kps:
  460  
  461                      landmarks.append({
  462                          'x': float(point[0]),
  463                          'y': float(point[1]),
  464                      })
  465  
  466              detection = {
  467  
  468                  'detection_index':
  469                      len(output),
  470  
  471                  'bbox': {
  472                      'x1': x1,
  473                      'y1': y1,
  474                      'x2': x2,
  475                      'y2': y2,
  476  
  477                      'width':
  478                          max(
  479                              0.0,
  480                              x2 - x1
  481                          ),
  482  
  483                      'height':
  484                          max(
  485                              0.0,
  486                              y2 - y1
  487                          ),
  488                  },
  489  
  490                  'center': {
  491                      'x':
  492                          (x1 + x2)
  493                          / 2.0,
  494  
  495                      'y':
  496                          (y1 + y2)
  497                          / 2.0,
  498                  },
  499  
  500                  'score': score,
  501  
  502                  'landmarks':
  503                      landmarks,
  504              }
  505  
  506              output.append(
  507                  detection
  508              )
  509  
  510          return output
  511  
  512      # ================================================================
  513      # Publish detection JSON
  514      # ================================================================
  515  
  516      def _publish_detections(
  517          self,
  518          image_msg,
  519          detections,
  520          inference_ms,
  521          frame_shape
  522      ):
  523  
  524          payload = {
  525  
  526              'schema': 1,
  527  
  528              'source': {
  529                  'node':
  530                      self.get_name(),
  531  
  532                  'camera_topic':
  533                      self.camera_topic,
  534              },
  535  
  536              'header': {
  537                  'stamp': {
  538                      'sec':
  539                          int(
  540                              image_msg
  541                              .header
  542                              .stamp
  543                              .sec
  544                          ),
  545  
  546                      'nanosec':
  547                          int(
  548                              image_msg
  549                              .header
  550                              .stamp
  551                              .nanosec
  552                          ),
  553                  },
  554  
  555                  'frame_id':
  556                      image_msg
  557                      .header
  558                      .frame_id,
  559              },
  560  
  561              'image': {
  562                  'width':
  563                      int(
  564                          frame_shape[1]
  565                      ),
  566  
  567                  'height':
  568                      int(
  569                          frame_shape[0]
  570                      ),
  571              },
  572  
  573              'detector': {
  574                  'model_name':
  575                      self.model_name,
  576  
  577                  'det_size':
  578                      self.det_size,
  579  
  580                  'threshold':
  581                      self.detection_threshold,
  582  
  583                  'inference_ms':
  584                      round(
  585                          inference_ms,
  586                          3
  587                      ),
  588              },
  589  
  590              'face_count':
  591                  len(detections),
  592  
  593              'faces':
  594                  detections,
  595          }
  596  
  597          msg = String()
  598  
  599          msg.data = json.dumps(
  600              payload,
  601              separators=(',', ':')
  602          )
  603  
  604          self.faces_publisher.publish(
  605              msg
  606          )
  607  
  608      # ================================================================
  609      # Debug image
  610      # ================================================================
  611  
  612      def _publish_debug_image(
  613          self,
  614          source_msg,
  615          frame,
  616          detections
  617      ):
  618  
  619          debug_frame = frame.copy()
  620  
  621          for detection in detections:
  622  
  623              bbox = detection['bbox']
  624  
  625              x1 = int(
  626                  round(
  627                      bbox['x1']
  628                  )
  629              )
  630  
  631              y1 = int(
  632                  round(
  633                      bbox['y1']
  634                  )
  635              )
  636  
  637              x2 = int(
  638                  round(
  639                      bbox['x2']
  640                  )
  641              )
  642  
  643              y2 = int(
  644                  round(
  645                      bbox['y2']
  646                  )
  647              )
  648  
  649              score = detection[
  650                  'score'
  651              ]
  652  
  653              cv2.rectangle(
  654                  debug_frame,
  655                  (x1, y1),
  656                  (x2, y2),
  657                  (0, 255, 0),
  658                  2
  659              )
  660  
  661              cv2.putText(
  662                  debug_frame,
  663                  f'face {score:.2f}',
  664                  (
  665                      x1,
  666                      max(
  667                          20,
  668                          y1 - 10
  669                      )
  670                  ),
  671                  cv2.FONT_HERSHEY_SIMPLEX,
  672                  0.6,
  673                  (0, 255, 0),
  674                  2,
  675                  cv2.LINE_AA
  676              )
  677  
  678              for point in detection[
  679                  'landmarks'
  680              ]:
  681  
  682                  px = int(
  683                      round(
  684                          point['x']
  685                      )
  686                  )
  687  
  688                  py = int(
  689                      round(
  690                          point['y']
  691                      )
  692                  )
  693  
  694                  cv2.circle(
  695                      debug_frame,
  696                      (px, py),
  697                      3,
  698                      (0, 0, 255),
  699                      -1
  700                  )
  701  
  702          try:
  703  
  704              output_msg = (
  705                  self.bridge.cv2_to_imgmsg(
  706                      debug_frame,
  707                      encoding='bgr8'
  708                  )
  709              )
  710  
  711              output_msg.header = (
  712                  source_msg.header
  713              )
  714  
  715              self.debug_image_publisher.publish(
  716                  output_msg
  717              )
  718  
  719          except Exception as exc:
  720  
  721              self.get_logger().warning(
  722                  'Debug image publication failed: '
  723                  f'{type(exc).__name__}: {exc}'
  724              )
  725  
  726      # ================================================================
  727      # Runtime diagnostics
  728      # ================================================================
  729  
  730      def _log_runtime_status(
  731          self,
  732          detections,
  733          inference_ms
  734      ):
  735  
  736          now = time.monotonic()
  737  
  738          if (
  739              now
  740              - self.last_log_time
  741              < 5.0
  742          ):
  743              return
  744  
  745          self.last_log_time = now
  746  
  747          self.get_logger().info(
  748              'Face detector running: '
  749              f'frames={self.frame_count}, '
  750              f'processed={self.processed_frame_count}, '
  751              f'faces={len(detections)}, '
  752              f'inference={inference_ms:.1f} ms'
  753          )
  754  
  755  
  756  def main(args=None):
  757  
  758      rclpy.init(
  759          args=args
  760      )
  761  
  762      node = FaceDetectorNode()
  763  
  764      try:
  765  
  766          rclpy.spin(
  767              node
  768          )
  769  
  770      except KeyboardInterrupt:
  771  
  772          pass
  773  
  774      finally:
  775  
  776          node.destroy_node()
  777  
  778          if rclpy.ok():
  779              rclpy.shutdown()
  780  
  781  
  782  if __name__ == '__main__':
  783      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from typing import Any, Dict, List | Python import | from typing import Any, Dict, List | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | class FaceDetectorNode(Node): | Class definition | Binds FaceDetectorNode with bases Node. | Class body is evaluated when the definition is reached. | FaceDetectorNode |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 20 | super().__init__('face_detector_node') | Function or method call | Applies super().__init__ to 'face_detector_node'. | Runs when FaceDetectorNode.__init__ reaches the expression. | super().__init__ |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | # Parameters | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'camera_topic', '/camera/color/image_raw'. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 27 | 'camera_topic', | Statement / continuation | Contributes 'camera_topic', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 28 | '/camera/color/image_raw' | Statement / continuation | Contributes '/camera/color/image_raw' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'faces_topic', '/humanoid/perception/faces'. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 32 | 'faces_topic', | Statement / continuation | Contributes 'faces_topic', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 33 | '/humanoid/perception/faces' | Statement / continuation | Contributes '/humanoid/perception/faces' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 34 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'debug_image_topic', '/humanoid/perception/face_detection/image'. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 37 | 'debug_image_topic', | Statement / continuation | Contributes 'debug_image_topic', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 38 | '/humanoid/perception/face_detection/image' | Statement / continuation | Contributes '/humanoid/perception/face_detection/image' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 39 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'model_root', ''. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 42 | 'model_root', | Statement / continuation | Contributes 'model_root', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 43 | '' | Statement / continuation | Contributes '' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 44 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'model_name', 'buffalo_l'. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 47 | 'model_name', | Statement / continuation | Contributes 'model_name', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 48 | 'buffalo_l' | Statement / continuation | Contributes 'buffalo_l' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 49 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'det_size', 640. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 52 | 'det_size', | Statement / continuation | Contributes 'det_size', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 53 | 640 | Statement / continuation | Contributes 640 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'detection_threshold', 0.5. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 57 | 'detection_threshold', | Statement / continuation | Contributes 'detection_threshold', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 58 | 0.50 | Statement / continuation | Contributes 0.50 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 59 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'publish_debug_image', True. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 62 | 'publish_debug_image', | Statement / continuation | Contributes 'publish_debug_image', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 63 | True | Statement / continuation | Contributes True to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 64 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'process_every_n_frames', 1. Runs in FaceDetectorNode.__init__. | self.declare_parameter |
| 67 | 'process_every_n_frames', | Statement / continuation | Contributes 'process_every_n_frames', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 68 | 1 | Statement / continuation | Contributes 1 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | # Read parameters | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | self.camera_topic = ( | Assignment / annotation | Updates self.camera_topic from self.get_parameter('camera_topic').get_parameter_value().string_value. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.camera_topic |
| 76 | self.get_parameter('camera_topic') | ROS parameter lookup | Reads the current configured value. | 'camera_topic'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 77 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 78 | .string_value | Statement / continuation | Contributes .string_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 79 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | self.faces_topic = ( | Assignment / annotation | Updates self.faces_topic from self.get_parameter('faces_topic').get_parameter_value().string_value. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.faces_topic |
| 82 | self.get_parameter('faces_topic') | ROS parameter lookup | Reads the current configured value. | 'faces_topic'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 83 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 84 | .string_value | Statement / continuation | Contributes .string_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | self.debug_image_topic = ( | Assignment / annotation | Updates self.debug_image_topic from self.get_parameter('debug_image_topic').get_parameter_value().string_value. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.debug_image_topic |
| 88 | self.get_parameter('debug_image_topic') | ROS parameter lookup | Reads the current configured value. | 'debug_image_topic'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 89 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 90 | .string_value | Statement / continuation | Contributes .string_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 91 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | self.model_root = ( | Assignment / annotation | Updates self.model_root from self.get_parameter('model_root').get_parameter_value().string_value. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.model_root |
| 94 | self.get_parameter('model_root') | ROS parameter lookup | Reads the current configured value. | 'model_root'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 95 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 96 | .string_value | Statement / continuation | Contributes .string_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 97 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | self.model_name = ( | Assignment / annotation | Updates self.model_name from self.get_parameter('model_name').get_parameter_value().string_value. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.model_name |
| 100 | self.get_parameter('model_name') | ROS parameter lookup | Reads the current configured value. | 'model_name'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 101 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 102 | .string_value | Statement / continuation | Contributes .string_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 103 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | self.det_size = ( | Assignment / annotation | Updates self.det_size from self.get_parameter('det_size').get_parameter_value().integer_value. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.det_size |
| 106 | self.get_parameter('det_size') | ROS parameter lookup | Reads the current configured value. | 'det_size'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 107 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 108 | .integer_value | Statement / continuation | Contributes .integer_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 109 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | self.detection_threshold = ( | Assignment / annotation | Updates self.detection_threshold from self.get_parameter('detection_threshold').get_parameter_value().double_value. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.detection_threshold |
| 112 | self.get_parameter('detection_threshold') | ROS parameter lookup | Reads the current configured value. | 'detection_threshold'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 113 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 114 | .double_value | Statement / continuation | Contributes .double_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 115 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | self.publish_debug_image = ( | Assignment / annotation | Updates self.publish_debug_image from self.get_parameter('publish_debug_image').get_parameter_value().bool_value. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.publish_debug_image |
| 118 | self.get_parameter('publish_debug_image') | ROS parameter lookup | Reads the current configured value. | 'publish_debug_image'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 119 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 120 | .bool_value | Statement / continuation | Contributes .bool_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 121 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | self.process_every_n_frames = max( | Assignment / annotation | Updates self.process_every_n_frames from max(1, self.get_parameter('process_every_n_frames').get_parameter_value().integer_value). | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.process_every_n_frames |
| 124 | 1, | Statement / continuation | Contributes 1, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 125 | self.get_parameter('process_every_n_frames') | ROS parameter lookup | Reads the current configured value. | 'process_every_n_frames'. Runs in FaceDetectorNode.__init__. | self.get_parameter |
| 126 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 127 | .integer_value | Statement / continuation | Contributes .integer_value to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 128 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 | # Runtime state | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.bridge |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | self.frame_count = 0 | Assignment / annotation | Updates self.frame_count from 0. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.frame_count |
| 137 | self.processed_frame_count = 0 | Assignment / annotation | Updates self.processed_frame_count from 0. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.processed_frame_count |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | self.last_log_time = time.monotonic() | Assignment / annotation | Updates self.last_log_time from time.monotonic(). | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.last_log_time |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | self.face_app = None | Assignment / annotation | Updates self.face_app from None. | Evaluated in FaceDetectorNode.__init__; state changes may affect later calls. | self.face_app |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | # Initialize detector | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 145 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | self._initialize_detector() | Function or method call | Applies self._initialize_detector to the configured arguments. | Runs when FaceDetectorNode.__init__ reaches the expression. | self._initialize_detector |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 150 | # Publishers | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | self.faces_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, self.faces_topic, 10. Runs in FaceDetectorNode.__init__. | self.create_publisher |
| 154 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 155 | self.faces_topic, | Statement / continuation | Contributes self.faces_topic, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 156 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 157 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | self.debug_image_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, self.debug_image_topic, 10. Runs in FaceDetectorNode.__init__. | self.create_publisher |
| 160 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 161 | self.debug_image_topic, | Statement / continuation | Contributes self.debug_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 162 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 163 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | # Subscriber | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 167 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | self.image_subscription = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.camera_topic, self._image_callback, 10. Runs in FaceDetectorNode.__init__. | self.create_subscription |
| 170 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 171 | self.camera_topic, | Statement / continuation | Contributes self.camera_topic, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 172 | self._image_callback, | Statement / continuation | Contributes self._image_callback, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 173 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 174 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to '============================================================'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 177 | '============================================================' | Statement / continuation | Contributes '============================================================' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 178 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'HUMANOID FACE DETECTOR NODE STARTED'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 181 | 'HUMANOID FACE DETECTOR NODE STARTED' | Statement / continuation | Contributes 'HUMANOID FACE DETECTOR NODE STARTED' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 182 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'camera_topic={self.camera_topic}'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 185 | f'camera_topic={self.camera_topic}' | Statement / continuation | Contributes f'camera_topic={self.camera_topic}' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 186 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'faces_topic={self.faces_topic}'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 189 | f'faces_topic={self.faces_topic}' | Statement / continuation | Contributes f'faces_topic={self.faces_topic}' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 190 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'debug_image_topic={self.debug_image_topic}'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 193 | f'debug_image_topic={self.debug_image_topic}' | Statement / continuation | Contributes f'debug_image_topic={self.debug_image_topic}' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 194 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'model_name={self.model_name}'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 197 | f'model_name={self.model_name}' | Statement / continuation | Contributes f'model_name={self.model_name}' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 198 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'model_root={self.model_root or 'DEFAULT'}'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 201 | f'model_root={self.model_root or "DEFAULT"}' | Statement / continuation | Contributes f'model_root={self.model_root or "DEFAULT"}' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 202 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'det_size={self.det_size}'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 205 | f'det_size={self.det_size}' | Statement / continuation | Contributes f'det_size={self.det_size}' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 206 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'detection_threshold={self.detection_threshold}'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 209 | f'detection_threshold={self.detection_threshold}' | Statement / continuation | Contributes f'detection_threshold={self.detection_threshold}' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 210 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'process_every_n_frames={self.process_every_n_frames}'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 213 | f'process_every_n_frames={self.process_every_n_frames}' | Statement / continuation | Contributes f'process_every_n_frames={self.process_every_n_frames}' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 214 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to '============================================================'. | Runs when FaceDetectorNode.__init__ reaches the expression. | self.get_logger().info |
| 217 | '============================================================' | Statement / continuation | Contributes '============================================================' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 218 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 221 | # Detector initialization | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 222 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | def _initialize_detector(self): | Function definition | Binds _initialize_detector with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _initialize_detector |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 227 | import insightface | Python import | import insightface | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 228 | from insightface.app import FaceAnalysis | Python import | from insightface.app import FaceAnalysis | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'InsightFace import PASS'. | Runs when FaceDetectorNode._initialize_detector reaches the expression. | self.get_logger().info |
| 231 | 'InsightFace import PASS' | Statement / continuation | Contributes 'InsightFace import PASS' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 232 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | kwargs = { | Assignment / annotation | Updates kwargs from {'name': self.model_name, 'providers': ['CPUExecutionProvider']}. | Evaluated in FaceDetectorNode._initialize_detector; state changes may affect later calls. | kwargs |
| 235 | 'name': self.model_name, | Statement / continuation | Contributes 'name': self.model_name, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 236 | 'providers': [ | Statement / continuation | Contributes 'providers': [ to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 237 | 'CPUExecutionProvider' | Statement / continuation | Contributes 'CPUExecutionProvider' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 238 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | if self.model_root: | Conditional | Checks self.model_root. | Only the matching branch executes in FaceDetectorNode._initialize_detector. | Branch body |
| 242 | kwargs['root'] = self.model_root | Assignment / annotation | Updates kwargs['root'] from self.model_root. | Evaluated in FaceDetectorNode._initialize_detector; state changes may affect later calls. | kwargs['root'] |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Creating InsightFace FaceAnalysis...'. | Runs when FaceDetectorNode._initialize_detector reaches the expression. | self.get_logger().info |
| 245 | 'Creating InsightFace FaceAnalysis...' | Statement / continuation | Contributes 'Creating InsightFace FaceAnalysis...' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 246 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | self.face_app = FaceAnalysis( | Assignment / annotation | Updates self.face_app from FaceAnalysis(**kwargs). | Evaluated in FaceDetectorNode._initialize_detector; state changes may affect later calls. | self.face_app |
| 249 | **kwargs | Statement / continuation | Contributes **kwargs to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 250 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | self.face_app.prepare( | Function or method call | Applies self.face_app.prepare to the configured arguments. | Runs when FaceDetectorNode._initialize_detector reaches the expression. | self.face_app.prepare |
| 253 | ctx_id=-1, | Statement / continuation | Contributes ctx_id=-1, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 254 | det_size=( | Statement / continuation | Contributes det_size=( to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 255 | self.det_size, | Statement / continuation | Contributes self.det_size, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 256 | self.det_size, | Statement / continuation | Contributes self.det_size, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 257 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'SCRFD detector initialization PASS'. | Runs when FaceDetectorNode._initialize_detector reaches the expression. | self.get_logger().info |
| 261 | 'SCRFD detector initialization PASS' | Statement / continuation | Contributes 'SCRFD detector initialization PASS' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 262 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'SCRFD detector initialization FAIL: {type(exc).__name__}: {exc}'. | Runs when FaceDetectorNode._initialize_detector reaches the expression. | self.get_logger().error |
| 267 | 'SCRFD detector initialization FAIL: ' | Statement / continuation | Contributes 'SCRFD detector initialization FAIL: ' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._initialize_detector; effects depend on adjacent lines. | Enclosing construct |
| 268 | f'{type(exc).__name__}: {exc}' | Function or method call | Applies type to exc. | Runs when FaceDetectorNode._initialize_detector reaches the expression. | type |
| 269 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | self.face_app = None | Assignment / annotation | Updates self.face_app from None. | Evaluated in FaceDetectorNode._initialize_detector; state changes may affect later calls. | self.face_app |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 274 | # Image callback | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 275 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | def _image_callback( | Function definition | Binds _image_callback with arguments self, msg: Image . | Defines the callable during module or class initialization; body runs on invocation. | _image_callback |
| 278 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 279 | msg: Image | Statement / continuation | Contributes msg: Image to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 280 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | self.frame_count += 1 | Assignment / annotation | Updates self.frame_count from 1. | Evaluated in FaceDetectorNode._image_callback; state changes may affect later calls. | self.frame_count |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | if ( | Conditional | Checks self.frame_count % self.process_every_n_frames != 0. | Only the matching branch executes in FaceDetectorNode._image_callback. | Branch body |
| 285 | self.frame_count | Statement / continuation | Contributes self.frame_count to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 286 | % self.process_every_n_frames | Statement / continuation | Contributes % self.process_every_n_frames to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 287 | != 0 | Statement / continuation | Contributes != 0 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 288 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 289 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | if self.face_app is None: | Conditional | Checks self.face_app is None. | Only the matching branch executes in FaceDetectorNode._image_callback. | Branch body |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to 'Detector is unavailable.'. | Runs when FaceDetectorNode._image_callback reaches the expression. | self.get_logger().error |
| 294 | 'Detector is unavailable.' | Statement / continuation | Contributes 'Detector is unavailable.' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 295 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | frame = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates frame from self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8'). | Evaluated in FaceDetectorNode._image_callback; state changes may affect later calls. | frame |
| 302 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 303 | desired_encoding='bgr8' | Statement / continuation | Contributes desired_encoding='bgr8' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 304 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'cv_bridge conversion failed: {type(exc).__name__}: {exc}'. | Runs when FaceDetectorNode._image_callback reaches the expression. | self.get_logger().error |
| 309 | 'cv_bridge conversion failed: ' | Statement / continuation | Contributes 'cv_bridge conversion failed: ' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 310 | f'{type(exc).__name__}: {exc}' | Function or method call | Applies type to exc. | Runs when FaceDetectorNode._image_callback reaches the expression. | type |
| 311 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | if frame is None: | Conditional | Checks frame is None. | Only the matching branch executes in FaceDetectorNode._image_callback. | Branch body |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'Received empty image frame.'. | Runs when FaceDetectorNode._image_callback reaches the expression. | self.get_logger().warning |
| 318 | 'Received empty image frame.' | Statement / continuation | Contributes 'Received empty image frame.' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 319 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | start_time = time.perf_counter() | Assignment / annotation | Updates start_time from time.perf_counter(). | Evaluated in FaceDetectorNode._image_callback; state changes may affect later calls. | start_time |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | detected_faces = self.face_app.get( | Assignment / annotation | Updates detected_faces from self.face_app.get(frame). | Evaluated in FaceDetectorNode._image_callback; state changes may affect later calls. | detected_faces |
| 328 | frame | Statement / continuation | Contributes frame to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 329 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'Face detection inference failed: {type(exc).__name__}: {exc}'. | Runs when FaceDetectorNode._image_callback reaches the expression. | self.get_logger().error |
| 334 | 'Face detection inference failed: ' | Statement / continuation | Contributes 'Face detection inference failed: ' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 335 | f'{type(exc).__name__}: {exc}' | Function or method call | Applies type to exc. | Runs when FaceDetectorNode._image_callback reaches the expression. | type |
| 336 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | inference_ms = ( | Assignment / annotation | Updates inference_ms from (time.perf_counter() - start_time) * 1000.0. | Evaluated in FaceDetectorNode._image_callback; state changes may affect later calls. | inference_ms |
| 341 | time.perf_counter() - start_time | Function or method call | Applies time.perf_counter to the configured arguments. | Runs when FaceDetectorNode._image_callback reaches the expression. | time.perf_counter |
| 342 | ) * 1000.0 | Statement / continuation | Contributes ) * 1000.0 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | self.processed_frame_count += 1 | Assignment / annotation | Updates self.processed_frame_count from 1. | Evaluated in FaceDetectorNode._image_callback; state changes may affect later calls. | self.processed_frame_count |
| 345 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 346 | detections = self._convert_faces( | Assignment / annotation | Updates detections from self._convert_faces(detected_faces, frame.shape). | Evaluated in FaceDetectorNode._image_callback; state changes may affect later calls. | detections |
| 347 | detected_faces, | Statement / continuation | Contributes detected_faces, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 348 | frame.shape | Statement / continuation | Contributes frame.shape to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 349 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 | self._publish_detections( | Function or method call | Applies self._publish_detections to msg, detections, inference_ms, frame.shape. | Runs when FaceDetectorNode._image_callback reaches the expression. | self._publish_detections |
| 352 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 353 | detections, | Statement / continuation | Contributes detections, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 354 | inference_ms, | Statement / continuation | Contributes inference_ms, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 355 | frame.shape | Statement / continuation | Contributes frame.shape to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 356 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | if self.publish_debug_image: | Conditional | Checks self.publish_debug_image. | Only the matching branch executes in FaceDetectorNode._image_callback. | Branch body |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 | self._publish_debug_image( | Function or method call | Applies self._publish_debug_image to msg, frame, detections. | Runs when FaceDetectorNode._image_callback reaches the expression. | self._publish_debug_image |
| 361 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 362 | frame, | Statement / continuation | Contributes frame, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 363 | detections | Statement / continuation | Contributes detections to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 364 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | self._log_runtime_status( | Function or method call | Applies self._log_runtime_status to detections, inference_ms. | Runs when FaceDetectorNode._image_callback reaches the expression. | self._log_runtime_status |
| 367 | detections, | Statement / continuation | Contributes detections, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 368 | inference_ms | Statement / continuation | Contributes inference_ms to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._image_callback; effects depend on adjacent lines. | Enclosing construct |
| 369 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 372 | # Convert InsightFace output | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 373 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | def _convert_faces( | Function definition | Binds _convert_faces with arguments self, faces, frame_shape . | Defines the callable during module or class initialization; body runs on invocation. | _convert_faces |
| 376 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 377 | faces, | Statement / continuation | Contributes faces, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 378 | frame_shape | Statement / continuation | Contributes frame_shape to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 379 | ) -&gt; List[Dict[str, Any]]: | Statement / continuation | Contributes ) -&gt; List[Dict[str, Any]]: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 381 | frame_height = int( | Assignment / annotation | Updates frame_height from int(frame_shape[0]). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | frame_height |
| 382 | frame_shape[0] | Statement / continuation | Contributes frame_shape[0] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 383 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | frame_width = int( | Assignment / annotation | Updates frame_width from int(frame_shape[1]). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | frame_width |
| 386 | frame_shape[1] | Statement / continuation | Contributes frame_shape[1] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 387 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 | output = [] | Assignment / annotation | Updates output from []. | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | output |
| 390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 391 | for face_index, face in enumerate( | Iteration | Binds (face_index, face) for members of enumerate(faces). | Repeats the enclosed operations in FaceDetectorNode._convert_faces. | Loop body |
| 392 | faces | Statement / continuation | Contributes faces to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 393 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 | score = float( | Assignment / annotation | Updates score from float(getattr(face, 'det_score', 0.0)). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | score |
| 396 | getattr( | Function or method call | Applies getattr to face, 'det_score', 0.0. | Runs when FaceDetectorNode._convert_faces reaches the expression. | getattr |
| 397 | face, | Statement / continuation | Contributes face, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 398 | 'det_score', | Statement / continuation | Contributes 'det_score', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 399 | 0.0 | Statement / continuation | Contributes 0.0 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 400 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 401 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 | if ( | Conditional | Checks score &lt; self.detection_threshold. | Only the matching branch executes in FaceDetectorNode._convert_faces. | Branch body |
| 404 | score | Statement / continuation | Contributes score to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 405 | &lt; self.detection_threshold | Statement / continuation | Contributes &lt; self.detection_threshold to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 406 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 407 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 | bbox = np.asarray( | Assignment / annotation | Updates bbox from np.asarray(face.bbox, dtype=np.float32). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | bbox |
| 410 | face.bbox, | Statement / continuation | Contributes face.bbox, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 411 | dtype=np.float32 | Statement / continuation | Contributes dtype=np.float32 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 412 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 | if bbox.size != 4: | Conditional | Checks bbox.size != 4. | Only the matching branch executes in FaceDetectorNode._convert_faces. | Branch body |
| 415 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | x1 = float( | Assignment / annotation | Updates x1 from float(np.clip(bbox[0], 0, frame_width - 1)). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | x1 |
| 418 | np.clip( | Function or method call | Applies np.clip to bbox[0], 0, frame_width - 1. | Runs when FaceDetectorNode._convert_faces reaches the expression. | np.clip |
| 419 | bbox[0], | Statement / continuation | Contributes bbox[0], to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 420 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 421 | frame_width - 1 | Statement / continuation | Contributes frame_width - 1 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 422 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 423 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | y1 = float( | Assignment / annotation | Updates y1 from float(np.clip(bbox[1], 0, frame_height - 1)). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | y1 |
| 426 | np.clip( | Function or method call | Applies np.clip to bbox[1], 0, frame_height - 1. | Runs when FaceDetectorNode._convert_faces reaches the expression. | np.clip |
| 427 | bbox[1], | Statement / continuation | Contributes bbox[1], to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 428 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 429 | frame_height - 1 | Statement / continuation | Contributes frame_height - 1 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 430 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 431 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 | x2 = float( | Assignment / annotation | Updates x2 from float(np.clip(bbox[2], 0, frame_width - 1)). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | x2 |
| 434 | np.clip( | Function or method call | Applies np.clip to bbox[2], 0, frame_width - 1. | Runs when FaceDetectorNode._convert_faces reaches the expression. | np.clip |
| 435 | bbox[2], | Statement / continuation | Contributes bbox[2], to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 436 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 437 | frame_width - 1 | Statement / continuation | Contributes frame_width - 1 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 438 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 439 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | y2 = float( | Assignment / annotation | Updates y2 from float(np.clip(bbox[3], 0, frame_height - 1)). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | y2 |
| 442 | np.clip( | Function or method call | Applies np.clip to bbox[3], 0, frame_height - 1. | Runs when FaceDetectorNode._convert_faces reaches the expression. | np.clip |
| 443 | bbox[3], | Statement / continuation | Contributes bbox[3], to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 444 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 445 | frame_height - 1 | Statement / continuation | Contributes frame_height - 1 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 446 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 447 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 448 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 449 | landmarks = [] | Assignment / annotation | Updates landmarks from []. | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | landmarks |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 | kps = getattr( | Assignment / annotation | Updates kps from getattr(face, 'kps', None). | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | kps |
| 452 | face, | Statement / continuation | Contributes face, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 453 | 'kps', | Statement / continuation | Contributes 'kps', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 454 | None | Statement / continuation | Contributes None to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 455 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 456 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 457 | if kps is not None: | Conditional | Checks kps is not None. | Only the matching branch executes in FaceDetectorNode._convert_faces. | Branch body |
| 458 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 459 | for point in kps: | Iteration | Binds point for members of kps. | Repeats the enclosed operations in FaceDetectorNode._convert_faces. | Loop body |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | landmarks.append({ | Function or method call | Applies landmarks.append to {'x': float(point[0]), 'y': float(point[1])}. | Runs when FaceDetectorNode._convert_faces reaches the expression. | landmarks.append |
| 462 | 'x': float(point[0]), | Function or method call | Applies float to point[0]. | Runs when FaceDetectorNode._convert_faces reaches the expression. | float |
| 463 | 'y': float(point[1]), | Function or method call | Applies float to point[1]. | Runs when FaceDetectorNode._convert_faces reaches the expression. | float |
| 464 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 465 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 466 | detection = { | Assignment / annotation | Updates detection from {'detection_index': len(output), 'bbox': {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2, 'width': max(0.0, x2 - x1), 'height': max(0.0, y2 - y1)}, 'center': {'x': (x1…. | Evaluated in FaceDetectorNode._convert_faces; state changes may affect later calls. | detection |
| 467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 468 | 'detection_index': | Statement / continuation | Contributes 'detection_index': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 469 | len(output), | Function or method call | Applies len to output. | Runs when FaceDetectorNode._convert_faces reaches the expression. | len |
| 470 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 471 | 'bbox': { | Statement / continuation | Contributes 'bbox': { to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 472 | 'x1': x1, | Statement / continuation | Contributes 'x1': x1, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 473 | 'y1': y1, | Statement / continuation | Contributes 'y1': y1, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 474 | 'x2': x2, | Statement / continuation | Contributes 'x2': x2, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 475 | 'y2': y2, | Statement / continuation | Contributes 'y2': y2, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 476 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 477 | 'width': | Statement / continuation | Contributes 'width': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 478 | max( | Function or method call | Applies max to 0.0, x2 - x1. | Runs when FaceDetectorNode._convert_faces reaches the expression. | max |
| 479 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 480 | x2 - x1 | Statement / continuation | Contributes x2 - x1 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 481 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 482 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 483 | 'height': | Statement / continuation | Contributes 'height': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 484 | max( | Function or method call | Applies max to 0.0, y2 - y1. | Runs when FaceDetectorNode._convert_faces reaches the expression. | max |
| 485 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 486 | y2 - y1 | Statement / continuation | Contributes y2 - y1 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 487 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 488 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 489 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 490 | 'center': { | Statement / continuation | Contributes 'center': { to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 491 | 'x': | Statement / continuation | Contributes 'x': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 492 | (x1 + x2) | Statement / continuation | Contributes (x1 + x2) to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 493 | / 2.0, | Statement / continuation | Contributes / 2.0, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 494 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 495 | 'y': | Statement / continuation | Contributes 'y': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 496 | (y1 + y2) | Statement / continuation | Contributes (y1 + y2) to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 497 | / 2.0, | Statement / continuation | Contributes / 2.0, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 498 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 499 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 500 | 'score': score, | Statement / continuation | Contributes 'score': score, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 501 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 502 | 'landmarks': | Statement / continuation | Contributes 'landmarks': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 503 | landmarks, | Statement / continuation | Contributes landmarks, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 504 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 505 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 506 | output.append( | Function or method call | Applies output.append to detection. | Runs when FaceDetectorNode._convert_faces reaches the expression. | output.append |
| 507 | detection | Statement / continuation | Contributes detection to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._convert_faces; effects depend on adjacent lines. | Enclosing construct |
| 508 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 509 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 510 | return output | Return | Exits with output. | Control and any result return to the caller. | Caller |
| 511 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 512 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 513 | # Publish detection JSON | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 514 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 515 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 516 | def _publish_detections( | Function definition | Binds _publish_detections with arguments self, image_msg, detections, inference_ms, frame_shape . | Defines the callable during module or class initialization; body runs on invocation. | _publish_detections |
| 517 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 518 | image_msg, | Statement / continuation | Contributes image_msg, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 519 | detections, | Statement / continuation | Contributes detections, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 520 | inference_ms, | Statement / continuation | Contributes inference_ms, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 521 | frame_shape | Statement / continuation | Contributes frame_shape to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 522 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 523 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 524 | payload = { | Assignment / annotation | Updates payload from {'schema': 1, 'source': {'node': self.get_name(), 'camera_topic': self.camera_topic}, 'header': {'stamp': {'sec': int(image_msg.header.stamp.sec), 'nanosec': i…. | Evaluated in FaceDetectorNode._publish_detections; state changes may affect later calls. | payload |
| 525 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 526 | 'schema': 1, | Statement / continuation | Contributes 'schema': 1, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 527 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 528 | 'source': { | Statement / continuation | Contributes 'source': { to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 529 | 'node': | Statement / continuation | Contributes 'node': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 530 | self.get_name(), | Function or method call | Applies self.get_name to the configured arguments. | Runs when FaceDetectorNode._publish_detections reaches the expression. | self.get_name |
| 531 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 532 | 'camera_topic': | Statement / continuation | Contributes 'camera_topic': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 533 | self.camera_topic, | Statement / continuation | Contributes self.camera_topic, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 534 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 535 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 536 | 'header': { | Statement / continuation | Contributes 'header': { to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 537 | 'stamp': { | Statement / continuation | Contributes 'stamp': { to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 538 | 'sec': | Statement / continuation | Contributes 'sec': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 539 | int( | Function or method call | Applies int to image_msg.header.stamp.sec. | Runs when FaceDetectorNode._publish_detections reaches the expression. | int |
| 540 | image_msg | Statement / continuation | Contributes image_msg to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 541 | .header | Statement / continuation | Contributes .header to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 542 | .stamp | Statement / continuation | Contributes .stamp to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 543 | .sec | Statement / continuation | Contributes .sec to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 544 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 545 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 546 | 'nanosec': | Statement / continuation | Contributes 'nanosec': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 547 | int( | Function or method call | Applies int to image_msg.header.stamp.nanosec. | Runs when FaceDetectorNode._publish_detections reaches the expression. | int |
| 548 | image_msg | Statement / continuation | Contributes image_msg to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 549 | .header | Statement / continuation | Contributes .header to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 550 | .stamp | Statement / continuation | Contributes .stamp to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 551 | .nanosec | Statement / continuation | Contributes .nanosec to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 552 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 553 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 554 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 555 | 'frame_id': | Statement / continuation | Contributes 'frame_id': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 556 | image_msg | Statement / continuation | Contributes image_msg to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 557 | .header | Statement / continuation | Contributes .header to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 558 | .frame_id, | Statement / continuation | Contributes .frame_id, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 559 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 560 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 561 | 'image': { | Statement / continuation | Contributes 'image': { to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 562 | 'width': | Statement / continuation | Contributes 'width': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 563 | int( | Function or method call | Applies int to frame_shape[1]. | Runs when FaceDetectorNode._publish_detections reaches the expression. | int |
| 564 | frame_shape[1] | Statement / continuation | Contributes frame_shape[1] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 565 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 566 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 567 | 'height': | Statement / continuation | Contributes 'height': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 568 | int( | Function or method call | Applies int to frame_shape[0]. | Runs when FaceDetectorNode._publish_detections reaches the expression. | int |
| 569 | frame_shape[0] | Statement / continuation | Contributes frame_shape[0] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 570 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 571 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 572 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 573 | 'detector': { | Statement / continuation | Contributes 'detector': { to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 574 | 'model_name': | Statement / continuation | Contributes 'model_name': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 575 | self.model_name, | Statement / continuation | Contributes self.model_name, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 576 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 577 | 'det_size': | Statement / continuation | Contributes 'det_size': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 578 | self.det_size, | Statement / continuation | Contributes self.det_size, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 579 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 580 | 'threshold': | Statement / continuation | Contributes 'threshold': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 581 | self.detection_threshold, | Statement / continuation | Contributes self.detection_threshold, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 582 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 583 | 'inference_ms': | Statement / continuation | Contributes 'inference_ms': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 584 | round( | Function or method call | Applies round to inference_ms, 3. | Runs when FaceDetectorNode._publish_detections reaches the expression. | round |
| 585 | inference_ms, | Statement / continuation | Contributes inference_ms, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 586 | 3 | Statement / continuation | Contributes 3 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 587 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 588 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 589 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 590 | 'face_count': | Statement / continuation | Contributes 'face_count': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 591 | len(detections), | Function or method call | Applies len to detections. | Runs when FaceDetectorNode._publish_detections reaches the expression. | len |
| 592 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 593 | 'faces': | Statement / continuation | Contributes 'faces': to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 594 | detections, | Statement / continuation | Contributes detections, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 595 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 596 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 597 | msg = String() | Assignment / annotation | Updates msg from String(). | Evaluated in FaceDetectorNode._publish_detections; state changes may affect later calls. | msg |
| 598 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 599 | msg.data = json.dumps( | Assignment / annotation | Updates msg.data from json.dumps(payload, separators=(',', ':')). | Evaluated in FaceDetectorNode._publish_detections; state changes may affect later calls. | msg.data |
| 600 | payload, | Statement / continuation | Contributes payload, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 601 | separators=(',', ':') | Statement / continuation | Contributes separators=(',', ':') to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 602 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 603 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 604 | self.faces_publisher.publish( | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | msg. Runs in FaceDetectorNode._publish_detections. | self.faces_publisher.publish |
| 605 | msg | Statement / continuation | Contributes msg to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_detections; effects depend on adjacent lines. | Enclosing construct |
| 606 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 607 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 608 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 609 | # Debug image | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 610 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 611 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 612 | def _publish_debug_image( | Function definition | Binds _publish_debug_image with arguments self, source_msg, frame, detections . | Defines the callable during module or class initialization; body runs on invocation. | _publish_debug_image |
| 613 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 614 | source_msg, | Statement / continuation | Contributes source_msg, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 615 | frame, | Statement / continuation | Contributes frame, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 616 | detections | Statement / continuation | Contributes detections to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 617 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 618 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 619 | debug_frame = frame.copy() | Assignment / annotation | Updates debug_frame from frame.copy(). | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | debug_frame |
| 620 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 621 | for detection in detections: | Iteration | Binds detection for members of detections. | Repeats the enclosed operations in FaceDetectorNode._publish_debug_image. | Loop body |
| 622 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 623 | bbox = detection['bbox'] | Assignment / annotation | Updates bbox from detection['bbox']. | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | bbox |
| 624 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 625 | x1 = int( | Assignment / annotation | Updates x1 from int(round(bbox['x1'])). | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | x1 |
| 626 | round( | Function or method call | Applies round to bbox['x1']. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | round |
| 627 | bbox['x1'] | Statement / continuation | Contributes bbox['x1'] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 628 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 629 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 630 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 631 | y1 = int( | Assignment / annotation | Updates y1 from int(round(bbox['y1'])). | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | y1 |
| 632 | round( | Function or method call | Applies round to bbox['y1']. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | round |
| 633 | bbox['y1'] | Statement / continuation | Contributes bbox['y1'] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 634 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 635 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 636 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 637 | x2 = int( | Assignment / annotation | Updates x2 from int(round(bbox['x2'])). | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | x2 |
| 638 | round( | Function or method call | Applies round to bbox['x2']. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | round |
| 639 | bbox['x2'] | Statement / continuation | Contributes bbox['x2'] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 640 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 641 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 642 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 643 | y2 = int( | Assignment / annotation | Updates y2 from int(round(bbox['y2'])). | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | y2 |
| 644 | round( | Function or method call | Applies round to bbox['y2']. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | round |
| 645 | bbox['y2'] | Statement / continuation | Contributes bbox['y2'] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 646 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 647 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 648 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 649 | score = detection[ | Assignment / annotation | Updates score from detection['score']. | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | score |
| 650 | 'score' | Statement / continuation | Contributes 'score' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 651 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 652 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 653 | cv2.rectangle( | Function or method call | Applies cv2.rectangle to debug_frame, (x1, y1), (x2, y2), (0, 255, 0), 2. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | cv2.rectangle |
| 654 | debug_frame, | Statement / continuation | Contributes debug_frame, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 655 | (x1, y1), | Statement / continuation | Contributes (x1, y1), to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 656 | (x2, y2), | Statement / continuation | Contributes (x2, y2), to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 657 | (0, 255, 0), | Statement / continuation | Contributes (0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 658 | 2 | Statement / continuation | Contributes 2 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 659 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 660 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 661 | cv2.putText( | Function or method call | Applies cv2.putText to debug_frame, f'face {score:.2f}', (x1, max(20, y1 - 10)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2, cv2.LINE_AA. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | cv2.putText |
| 662 | debug_frame, | Statement / continuation | Contributes debug_frame, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 663 | f'face {score:.2f}', | Statement / continuation | Contributes f'face {score:.2f}', to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 664 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 665 | x1, | Statement / continuation | Contributes x1, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 666 | max( | Function or method call | Applies max to 20, y1 - 10. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | max |
| 667 | 20, | Statement / continuation | Contributes 20, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 668 | y1 - 10 | Statement / continuation | Contributes y1 - 10 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 669 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 670 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 671 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 672 | 0.6, | Statement / continuation | Contributes 0.6, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 673 | (0, 255, 0), | Statement / continuation | Contributes (0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 674 | 2, | Statement / continuation | Contributes 2, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 675 | cv2.LINE_AA | Statement / continuation | Contributes cv2.LINE_AA to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 676 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 677 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 678 | for point in detection[ | Iteration | Binds point for members of detection['landmarks']. | Repeats the enclosed operations in FaceDetectorNode._publish_debug_image. | Loop body |
| 679 | 'landmarks' | Statement / continuation | Contributes 'landmarks' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 680 | ]: | Statement / continuation | Contributes ]: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 681 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 682 | px = int( | Assignment / annotation | Updates px from int(round(point['x'])). | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | px |
| 683 | round( | Function or method call | Applies round to point['x']. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | round |
| 684 | point['x'] | Statement / continuation | Contributes point['x'] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 685 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 686 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 687 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 688 | py = int( | Assignment / annotation | Updates py from int(round(point['y'])). | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | py |
| 689 | round( | Function or method call | Applies round to point['y']. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | round |
| 690 | point['y'] | Statement / continuation | Contributes point['y'] to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 691 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 692 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 693 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 694 | cv2.circle( | Function or method call | Applies cv2.circle to debug_frame, (px, py), 3, (0, 0, 255), -1. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | cv2.circle |
| 695 | debug_frame, | Statement / continuation | Contributes debug_frame, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 696 | (px, py), | Statement / continuation | Contributes (px, py), to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 697 | 3, | Statement / continuation | Contributes 3, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 698 | (0, 0, 255), | Statement / continuation | Contributes (0, 0, 255), to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 699 | -1 | Statement / continuation | Contributes -1 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 700 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 701 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 702 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 703 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 704 | output_msg = ( | Assignment / annotation | Updates output_msg from self.bridge.cv2_to_imgmsg(debug_frame, encoding='bgr8'). | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | output_msg |
| 705 | self.bridge.cv2_to_imgmsg( | Function or method call | Applies self.bridge.cv2_to_imgmsg to debug_frame. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | self.bridge.cv2_to_imgmsg |
| 706 | debug_frame, | Statement / continuation | Contributes debug_frame, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 707 | encoding='bgr8' | Statement / continuation | Contributes encoding='bgr8' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 708 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 709 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 710 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 711 | output_msg.header = ( | Assignment / annotation | Updates output_msg.header from source_msg.header. | Evaluated in FaceDetectorNode._publish_debug_image; state changes may affect later calls. | output_msg.header |
| 712 | source_msg.header | Statement / continuation | Contributes source_msg.header to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 713 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 714 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 715 | self.debug_image_publisher.publish( | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | output_msg. Runs in FaceDetectorNode._publish_debug_image. | self.debug_image_publisher.publish |
| 716 | output_msg | Statement / continuation | Contributes output_msg to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 717 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 718 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 719 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 720 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 721 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to f'Debug image publication failed: {type(exc).__name__}: {exc}'. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | self.get_logger().warning |
| 722 | 'Debug image publication failed: ' | Statement / continuation | Contributes 'Debug image publication failed: ' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._publish_debug_image; effects depend on adjacent lines. | Enclosing construct |
| 723 | f'{type(exc).__name__}: {exc}' | Function or method call | Applies type to exc. | Runs when FaceDetectorNode._publish_debug_image reaches the expression. | type |
| 724 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 725 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 726 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 727 | # Runtime diagnostics | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 728 | # ================================================================ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 729 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 730 | def _log_runtime_status( | Function definition | Binds _log_runtime_status with arguments self, detections, inference_ms . | Defines the callable during module or class initialization; body runs on invocation. | _log_runtime_status |
| 731 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 732 | detections, | Statement / continuation | Contributes detections, to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 733 | inference_ms | Statement / continuation | Contributes inference_ms to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 734 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 735 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 736 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in FaceDetectorNode._log_runtime_status; state changes may affect later calls. | now |
| 737 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 738 | if ( | Conditional | Checks now - self.last_log_time &lt; 5.0. | Only the matching branch executes in FaceDetectorNode._log_runtime_status. | Branch body |
| 739 | now | Statement / continuation | Contributes now to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 740 | - self.last_log_time | Statement / continuation | Contributes - self.last_log_time to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 741 | &lt; 5.0 | Statement / continuation | Contributes &lt; 5.0 to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 742 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 743 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 744 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 745 | self.last_log_time = now | Assignment / annotation | Updates self.last_log_time from now. | Evaluated in FaceDetectorNode._log_runtime_status; state changes may affect later calls. | self.last_log_time |
| 746 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 747 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Face detector running: frames={self.frame_count}, processed={self.processed_frame_count}, faces={len(detections)}, inference={inference_ms:.1f…. | Runs when FaceDetectorNode._log_runtime_status reaches the expression. | self.get_logger().info |
| 748 | 'Face detector running: ' | Statement / continuation | Contributes 'Face detector running: ' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 749 | f'frames={self.frame_count}, ' | Statement / continuation | Contributes f'frames={self.frame_count}, ' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 750 | f'processed={self.processed_frame_count}, ' | Statement / continuation | Contributes f'processed={self.processed_frame_count}, ' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 751 | f'faces={len(detections)}, ' | Function or method call | Applies len to detections. | Runs when FaceDetectorNode._log_runtime_status reaches the expression. | len |
| 752 | f'inference={inference_ms:.1f} ms' | Statement / continuation | Contributes f'inference={inference_ms:.1f} ms' to the surrounding expression, declaration or configuration. | Interpreted in FaceDetectorNode._log_runtime_status; effects depend on adjacent lines. | Enclosing construct |
| 753 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 754 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 755 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 756 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 757 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 758 | rclpy.init( | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 759 | args=args | Statement / continuation | Contributes args=args to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 760 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 761 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 762 | node = FaceDetectorNode() | Assignment / annotation | Updates node from FaceDetectorNode(). | Evaluated in main; state changes may affect later calls. | node |
| 763 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 764 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 765 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 766 | rclpy.spin( | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 767 | node | Statement / continuation | Contributes node to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 768 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 769 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 770 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 771 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 772 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 773 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 774 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 775 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 776 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 777 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 778 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 779 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 780 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 781 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 782 | if __name__ == '__main__': | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 783 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-e94ffeca8bd952"></a>

#### 10.47 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_enrollment.py

- Package and format booster_t2_perception · python · mode depends on caller. 149 lines.
- Role Collect reference photos for unknown faces and save named galleries..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_playback.py](#f-e4ef0057df0fb7), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py](#f-83f981f440238c).
- Definitions reference_files L15, FaceSample L24, PendingFace L32, FaceEnrollment L39, __init__ L49, observe L55, crop L96, snapshot L105, validate_name L112, rename L127, save L134.

**Original source with line numbers**

```python
    1  """Collect reference photos for unknown faces and save named galleries."""
    2  
    3  from dataclasses import dataclass, field
    4  from pathlib import Path
    5  from tempfile import TemporaryDirectory
    6  import time
    7  
    8  import cv2
    9  import numpy as np
   10  
   11  
   12  IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png'}
   13  
   14  
   15  def reference_files(folder):
   16      """List the image files that can be used as references for one person."""
   17      return [
   18          path for path in sorted(folder.iterdir())
   19          if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
   20      ]
   21  
   22  
   23  @dataclass
   24  class FaceSample:
   25      """One reference image and the corresponding recognition embedding."""
   26  
   27      photo: np.ndarray
   28      embedding: np.ndarray
   29  
   30  
   31  @dataclass
   32  class PendingFace:
   33      """A group of recent samples awaiting a name."""
   34  
   35      samples: list[FaceSample] = field(default_factory=list)
   36      last_sample: float = 0.0
   37  
   38  
   39  class FaceEnrollment:
   40      """Keep a bounded set of unknown identities for the playback operator."""
   41  
   42      MAX_PEOPLE = 24
   43      MAX_SAMPLES = 5
   44      MIN_FACE_PIXELS = 48
   45      MIN_DETECTION_SCORE = 0.80
   46      SAMPLE_INTERVAL = 0.60
   47      DUPLICATE_SIMILARITY = 0.98
   48  
   49      def __init__(self, gallery, threshold):
   50          self.gallery = gallery
   51          self.threshold = max(threshold, 0.60)
   52          self.pending: dict[int, PendingFace] = {}
   53          self.next_id = 1
   54  
   55      def observe(self, frame, box, embedding, score, used_ids):
   56          """Associate one unknown detection and capture occasional distinct samples."""
   57          x1, y1, x2, y2 = box
   58          width, height = x2 - x1, y2 - y1
   59          if embedding is None or min(width, height) < self.MIN_FACE_PIXELS:
   60              return None
   61  
   62          best_id, best = None, -1.0
   63          for person_id, person in self.pending.items():
   64              if person_id in used_ids:
   65                  continue
   66              if person.samples[0].embedding @ embedding < self.threshold:
   67                  continue
   68              score_for_person = max(sample.embedding @ embedding for sample in person.samples)
   69              if score_for_person > best:
   70                  best_id, best = person_id, score_for_person
   71  
   72          matched = best_id is not None and best >= self.threshold
   73          if score < self.MIN_DETECTION_SCORE:
   74              return best_id if matched else None
   75  
   76          now = time.monotonic()
   77          if matched:
   78              person = self.pending[best_id]
   79              if (
   80                  now - person.last_sample >= self.SAMPLE_INTERVAL
   81                  and len(person.samples) < self.MAX_SAMPLES
   82                  and best < self.DUPLICATE_SIMILARITY
   83              ):
   84                  person.samples.append(self.crop(frame, box, embedding))
   85                  person.last_sample = now
   86              return best_id
   87  
   88          if len(self.pending) >= self.MAX_PEOPLE:
   89              return None
   90          person_id = self.next_id
   91          self.next_id += 1
   92          self.pending[person_id] = PendingFace([self.crop(frame, box, embedding)], now)
   93          return person_id
   94  
   95      @staticmethod
   96      def crop(frame, box, embedding):
   97          """Keep enough surrounding pixels for YuNet to redetect a saved reference."""
   98          x1, y1, x2, y2 = box
   99          pad = 0.25 * max(x2 - x1, y2 - y1)
  100          height, width = frame.shape[:2]
  101          x1, y1 = max(0, int(x1 - pad)), max(0, int(y1 - pad))
  102          x2, y2 = min(width, int(np.ceil(x2 + pad))), min(height, int(np.ceil(y2 + pad)))
  103          return FaceSample(frame[y1:y2, x1:x2].copy(), embedding.copy())
  104  
  105      def snapshot(self):
  106          """Return immutable photo sets for rendering on the Tk thread."""
  107          return {
  108              person_id: tuple(sample.photo for sample in person.samples)
  109              for person_id, person in self.pending.items()
  110          }
  111  
  112      def validate_name(self, name, current_name=None):
  113          """Normalize a name and reject a collision with another gallery entry."""
  114          name = name.strip()
  115          if (
  116              not name or len(name) > 80 or name.startswith('.')
  117              or '/' in name or '\\' in name or not name.isprintable()
  118          ):
  119              raise ValueError('Enter a visible name up to 80 characters, without path separators.')
  120          if any(
  121              entry.name != current_name and entry.name.casefold() == name.casefold()
  122              for entry in self.gallery.iterdir()
  123          ):
  124              raise ValueError('That gallery name already exists. Enter a distinct name.')
  125          return name
  126  
  127      def rename(self, current_name, name):
  128          """Rename the reference folder and preserve all enrolled photos."""
  129          name = self.validate_name(name, current_name)
  130          if name != current_name:
  131              (self.gallery / current_name).rename(self.gallery / name)
  132          return name
  133  
  134      def save(self, person_id, name):
  135          """Save a selected group as a new gallery identity."""
  136          name = self.validate_name(name)
  137          person = self.pending.get(person_id)
  138          if person is None:
  139              raise ValueError('Select an unknown person with captured photos.')
  140  
  141          with TemporaryDirectory(prefix='.enrollment-', dir=self.gallery) as temporary:
  142              folder = Path(temporary) / 'photos'
  143              folder.mkdir()
  144              for i, sample in enumerate(person.samples, start=1):
  145                  if not cv2.imwrite(str(folder / f'sample_{i:02}.png'), sample.photo):
  146                      raise OSError('OpenCV could not save a reference photo.')
  147              folder.rename(self.gallery / name)
  148          del self.pending[person_id]
  149          return name, np.stack([sample.embedding for sample in person.samples])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Collect reference photos for unknown faces and save named galleries.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from dataclasses import dataclass, field | Python import | from dataclasses import dataclass, field | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from tempfile import TemporaryDirectory | Python import | from tempfile import TemporaryDirectory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png'} | Assignment / annotation | Updates IMAGE_EXTENSIONS from {'.jpg', '.jpeg', '.png'}. | Evaluated in module / file scope; state changes may affect later calls. | IMAGE_EXTENSIONS |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | def reference_files(folder): | Function definition | Binds reference_files with arguments folder . | Defines the callable during module or class initialization; body runs on invocation. | reference_files |
| 16 | """List the image files that can be used as references for one person.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 17 | return [ | Return | Exits with [path for path in sorted(folder.iterdir()) if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS]. | Control and any result return to the caller. | Caller |
| 18 | path for path in sorted(folder.iterdir()) | Function or method call | Applies sorted to folder.iterdir(). | Runs when reference_files reaches the expression. | sorted |
| 19 | if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS | Function or method call | Applies path.is_file to the configured arguments. | Runs when reference_files reaches the expression. | path.is_file |
| 20 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | class FaceSample: | Class definition | Binds FaceSample with bases object. | Class body is evaluated when the definition is reached. | FaceSample |
| 25 | """One reference image and the corresponding recognition embedding.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | photo: np.ndarray | Assignment / annotation | Updates photo from (annotation only). | Evaluated in FaceSample; state changes may affect later calls. | photo |
| 28 | embedding: np.ndarray | Assignment / annotation | Updates embedding from (annotation only). | Evaluated in FaceSample; state changes may affect later calls. | embedding |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | @dataclass | Statement / continuation | Contributes @dataclass to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | class PendingFace: | Class definition | Binds PendingFace with bases object. | Class body is evaluated when the definition is reached. | PendingFace |
| 33 | """A group of recent samples awaiting a name.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | samples: list[FaceSample] = field(default_factory=list) | Assignment / annotation | Updates samples from field(default_factory=list). | Evaluated in PendingFace; state changes may affect later calls. | samples |
| 36 | last_sample: float = 0.0 | Assignment / annotation | Updates last_sample from 0.0. | Evaluated in PendingFace; state changes may affect later calls. | last_sample |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | class FaceEnrollment: | Class definition | Binds FaceEnrollment with bases object. | Class body is evaluated when the definition is reached. | FaceEnrollment |
| 40 | """Keep a bounded set of unknown identities for the playback operator.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | MAX_PEOPLE = 24 | Assignment / annotation | Updates MAX_PEOPLE from 24. | Evaluated in FaceEnrollment; state changes may affect later calls. | MAX_PEOPLE |
| 43 | MAX_SAMPLES = 5 | Assignment / annotation | Updates MAX_SAMPLES from 5. | Evaluated in FaceEnrollment; state changes may affect later calls. | MAX_SAMPLES |
| 44 | MIN_FACE_PIXELS = 48 | Assignment / annotation | Updates MIN_FACE_PIXELS from 48. | Evaluated in FaceEnrollment; state changes may affect later calls. | MIN_FACE_PIXELS |
| 45 | MIN_DETECTION_SCORE = 0.80 | Assignment / annotation | Updates MIN_DETECTION_SCORE from 0.8. | Evaluated in FaceEnrollment; state changes may affect later calls. | MIN_DETECTION_SCORE |
| 46 | SAMPLE_INTERVAL = 0.60 | Assignment / annotation | Updates SAMPLE_INTERVAL from 0.6. | Evaluated in FaceEnrollment; state changes may affect later calls. | SAMPLE_INTERVAL |
| 47 | DUPLICATE_SIMILARITY = 0.98 | Assignment / annotation | Updates DUPLICATE_SIMILARITY from 0.98. | Evaluated in FaceEnrollment; state changes may affect later calls. | DUPLICATE_SIMILARITY |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | def __init__(self, gallery, threshold): | Function definition | Binds __init__ with arguments self, gallery, threshold . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 50 | self.gallery = gallery | Assignment / annotation | Updates self.gallery from gallery. | Evaluated in FaceEnrollment.__init__; state changes may affect later calls. | self.gallery |
| 51 | self.threshold = max(threshold, 0.60) | Assignment / annotation | Updates self.threshold from max(threshold, 0.6). | Evaluated in FaceEnrollment.__init__; state changes may affect later calls. | self.threshold |
| 52 | self.pending: dict[int, PendingFace] = {} | Assignment / annotation | Updates self.pending from {}. | Evaluated in FaceEnrollment.__init__; state changes may affect later calls. | self.pending |
| 53 | self.next_id = 1 | Assignment / annotation | Updates self.next_id from 1. | Evaluated in FaceEnrollment.__init__; state changes may affect later calls. | self.next_id |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | def observe(self, frame, box, embedding, score, used_ids): | Function definition | Binds observe with arguments self, frame, box, embedding, score, used_ids . | Defines the callable during module or class initialization; body runs on invocation. | observe |
| 56 | """Associate one unknown detection and capture occasional distinct samples.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 57 | x1, y1, x2, y2 = box | Assignment / annotation | Updates (x1, y1, x2, y2) from box. | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | (x1, y1, x2, y2) |
| 58 | width, height = x2 - x1, y2 - y1 | Assignment / annotation | Updates (width, height) from (x2 - x1, y2 - y1). | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | (width, height) |
| 59 | if embedding is None or min(width, height) &lt; self.MIN_FACE_PIXELS: | Conditional | Checks embedding is None or min(width, height) &lt; self.MIN_FACE_PIXELS. | Only the matching branch executes in FaceEnrollment.observe. | Branch body |
| 60 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | best_id, best = None, -1.0 | Assignment / annotation | Updates (best_id, best) from (None, -1.0). | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | (best_id, best) |
| 63 | for person_id, person in self.pending.items(): | Iteration | Binds (person_id, person) for members of self.pending.items(). | Repeats the enclosed operations in FaceEnrollment.observe. | Loop body |
| 64 | if person_id in used_ids: | Conditional | Checks person_id in used_ids. | Only the matching branch executes in FaceEnrollment.observe. | Branch body |
| 65 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment.observe; effects depend on adjacent lines. | Enclosing construct |
| 66 | if person.samples[0].embedding @ embedding &lt; self.threshold: | Conditional | Checks person.samples[0].embedding @ embedding &lt; self.threshold. | Only the matching branch executes in FaceEnrollment.observe. | Branch body |
| 67 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment.observe; effects depend on adjacent lines. | Enclosing construct |
| 68 | score_for_person = max(sample.embedding @ embedding for sample in person.samples) | Assignment / annotation | Updates score_for_person from max((sample.embedding @ embedding for sample in person.samples)). | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | score_for_person |
| 69 | if score_for_person &gt; best: | Conditional | Checks score_for_person &gt; best. | Only the matching branch executes in FaceEnrollment.observe. | Branch body |
| 70 | best_id, best = person_id, score_for_person | Assignment / annotation | Updates (best_id, best) from (person_id, score_for_person). | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | (best_id, best) |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | matched = best_id is not None and best &gt;= self.threshold | Assignment / annotation | Updates matched from best_id is not None and best &gt;= self.threshold. | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | matched |
| 73 | if score &lt; self.MIN_DETECTION_SCORE: | Conditional | Checks score &lt; self.MIN_DETECTION_SCORE. | Only the matching branch executes in FaceEnrollment.observe. | Branch body |
| 74 | return best_id if matched else None | Return | Exits with best_id if matched else None. | Control and any result return to the caller. | Caller |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | now |
| 77 | if matched: | Conditional | Checks matched. | Only the matching branch executes in FaceEnrollment.observe. | Branch body |
| 78 | person = self.pending[best_id] | Assignment / annotation | Updates person from self.pending[best_id]. | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | person |
| 79 | if ( | Conditional | Checks now - person.last_sample &gt;= self.SAMPLE_INTERVAL and len(person.samples) &lt; self.MAX_SAMPLES and (best &lt; self.DUPLICATE_SIMILARITY). | Only the matching branch executes in FaceEnrollment.observe. | Branch body |
| 80 | now - person.last_sample &gt;= self.SAMPLE_INTERVAL | Statement / continuation | Contributes now - person.last_sample &gt;= self.SAMPLE_INTERVAL to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment.observe; effects depend on adjacent lines. | Enclosing construct |
| 81 | and len(person.samples) &lt; self.MAX_SAMPLES | Function or method call | Applies len to person.samples. | Runs when FaceEnrollment.observe reaches the expression. | len |
| 82 | and best &lt; self.DUPLICATE_SIMILARITY | Statement / continuation | Contributes and best &lt; self.DUPLICATE_SIMILARITY to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment.observe; effects depend on adjacent lines. | Enclosing construct |
| 83 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment.observe; effects depend on adjacent lines. | Enclosing construct |
| 84 | person.samples.append(self.crop(frame, box, embedding)) | Function or method call | Applies person.samples.append to self.crop(frame, box, embedding). | Runs when FaceEnrollment.observe reaches the expression. | person.samples.append |
| 85 | person.last_sample = now | Assignment / annotation | Updates person.last_sample from now. | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | person.last_sample |
| 86 | return best_id | Return | Exits with best_id. | Control and any result return to the caller. | Caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | if len(self.pending) &gt;= self.MAX_PEOPLE: | Conditional | Checks len(self.pending) &gt;= self.MAX_PEOPLE. | Only the matching branch executes in FaceEnrollment.observe. | Branch body |
| 89 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 90 | person_id = self.next_id | Assignment / annotation | Updates person_id from self.next_id. | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | person_id |
| 91 | self.next_id += 1 | Assignment / annotation | Updates self.next_id from 1. | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | self.next_id |
| 92 | self.pending[person_id] = PendingFace([self.crop(frame, box, embedding)], now) | Assignment / annotation | Updates self.pending[person_id] from PendingFace([self.crop(frame, box, embedding)], now). | Evaluated in FaceEnrollment.observe; state changes may affect later calls. | self.pending[person_id] |
| 93 | return person_id | Return | Exits with person_id. | Control and any result return to the caller. | Caller |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment; effects depend on adjacent lines. | Enclosing construct |
| 96 | def crop(frame, box, embedding): | Function definition | Binds crop with arguments frame, box, embedding . | Defines the callable during module or class initialization; body runs on invocation. | crop |
| 97 | """Keep enough surrounding pixels for YuNet to redetect a saved reference.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 98 | x1, y1, x2, y2 = box | Assignment / annotation | Updates (x1, y1, x2, y2) from box. | Evaluated in FaceEnrollment.crop; state changes may affect later calls. | (x1, y1, x2, y2) |
| 99 | pad = 0.25 * max(x2 - x1, y2 - y1) | Assignment / annotation | Updates pad from 0.25 * max(x2 - x1, y2 - y1). | Evaluated in FaceEnrollment.crop; state changes may affect later calls. | pad |
| 100 | height, width = frame.shape[:2] | Assignment / annotation | Updates (height, width) from frame.shape[:2]. | Evaluated in FaceEnrollment.crop; state changes may affect later calls. | (height, width) |
| 101 | x1, y1 = max(0, int(x1 - pad)), max(0, int(y1 - pad)) | Assignment / annotation | Updates (x1, y1) from (max(0, int(x1 - pad)), max(0, int(y1 - pad))). | Evaluated in FaceEnrollment.crop; state changes may affect later calls. | (x1, y1) |
| 102 | x2, y2 = min(width, int(np.ceil(x2 + pad))), min(height, int(np.ceil(y2 + pad))) | Assignment / annotation | Updates (x2, y2) from (min(width, int(np.ceil(x2 + pad))), min(height, int(np.ceil(y2 + pad)))). | Evaluated in FaceEnrollment.crop; state changes may affect later calls. | (x2, y2) |
| 103 | return FaceSample(frame[y1:y2, x1:x2].copy(), embedding.copy()) | Return | Exits with FaceSample(frame[y1:y2, x1:x2].copy(), embedding.copy()). | Control and any result return to the caller. | Caller |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def snapshot(self): | Function definition | Binds snapshot with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | snapshot |
| 106 | """Return immutable photo sets for rendering on the Tk thread.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 107 | return { | Return | Exits with {person_id: tuple((sample.photo for sample in person.samples)) for person_id, person in self.pending.items()}. | Control and any result return to the caller. | Caller |
| 108 | person_id: tuple(sample.photo for sample in person.samples) | Function or method call | Applies tuple to (sample.photo for sample in person.samples). | Runs when FaceEnrollment.snapshot reaches the expression. | tuple |
| 109 | for person_id, person in self.pending.items() | Function or method call | Applies self.pending.items to the configured arguments. | Runs when FaceEnrollment.snapshot reaches the expression. | self.pending.items |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | def validate_name(self, name, current_name=None): | Function definition | Binds validate_name with arguments self, name, current_name=None . | Defines the callable during module or class initialization; body runs on invocation. | validate_name |
| 113 | """Normalize a name and reject a collision with another gallery entry.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 114 | name = name.strip() | Assignment / annotation | Updates name from name.strip(). | Evaluated in FaceEnrollment.validate_name; state changes may affect later calls. | name |
| 115 | if ( | Conditional | Checks not name or len(name) &gt; 80 or name.startswith('.') or ('/' in name) or ('\\\\' in name) or (not name.isprintable()). | Only the matching branch executes in FaceEnrollment.validate_name. | Branch body |
| 116 | not name or len(name) &gt; 80 or name.startswith('.') | Function or method call | Applies name.startswith to '.'. | Runs when FaceEnrollment.validate_name reaches the expression. | name.startswith |
| 117 | or '/' in name or '\\\\' in name or not name.isprintable() | Function or method call | Applies name.isprintable to the configured arguments. | Runs when FaceEnrollment.validate_name reaches the expression. | name.isprintable |
| 118 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment.validate_name; effects depend on adjacent lines. | Enclosing construct |
| 119 | raise ValueError('Enter a visible name up to 80 characters, without path separators.') | Exception | Raises ValueError('Enter a visible name up to 80 characters, without path separators.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 120 | if any( | Conditional | Checks any((entry.name != current_name and entry.name.casefold() == name.casefold() for entry in self.gallery.iterdir())). | Only the matching branch executes in FaceEnrollment.validate_name. | Branch body |
| 121 | entry.name != current_name and entry.name.casefold() == name.casefold() | Function or method call | Applies entry.name.casefold to the configured arguments. | Runs when FaceEnrollment.validate_name reaches the expression. | entry.name.casefold |
| 122 | for entry in self.gallery.iterdir() | Function or method call | Applies self.gallery.iterdir to the configured arguments. | Runs when FaceEnrollment.validate_name reaches the expression. | self.gallery.iterdir |
| 123 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment.validate_name; effects depend on adjacent lines. | Enclosing construct |
| 124 | raise ValueError('That gallery name already exists. Enter a distinct name.') | Exception | Raises ValueError('That gallery name already exists. Enter a distinct name.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 125 | return name | Return | Exits with name. | Control and any result return to the caller. | Caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | def rename(self, current_name, name): | Function definition | Binds rename with arguments self, current_name, name . | Defines the callable during module or class initialization; body runs on invocation. | rename |
| 128 | """Rename the reference folder and preserve all enrolled photos.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 129 | name = self.validate_name(name, current_name) | Assignment / annotation | Updates name from self.validate_name(name, current_name). | Evaluated in FaceEnrollment.rename; state changes may affect later calls. | name |
| 130 | if name != current_name: | Conditional | Checks name != current_name. | Only the matching branch executes in FaceEnrollment.rename. | Branch body |
| 131 | (self.gallery / current_name).rename(self.gallery / name) | Function or method call | Applies (self.gallery / current_name).rename to self.gallery / name. | Runs when FaceEnrollment.rename reaches the expression. | (self.gallery / current_name).rename |
| 132 | return name | Return | Exits with name. | Control and any result return to the caller. | Caller |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | def save(self, person_id, name): | Function definition | Binds save with arguments self, person_id, name . | Defines the callable during module or class initialization; body runs on invocation. | save |
| 135 | """Save a selected group as a new gallery identity.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 136 | name = self.validate_name(name) | Assignment / annotation | Updates name from self.validate_name(name). | Evaluated in FaceEnrollment.save; state changes may affect later calls. | name |
| 137 | person = self.pending.get(person_id) | Assignment / annotation | Updates person from self.pending.get(person_id). | Evaluated in FaceEnrollment.save; state changes may affect later calls. | person |
| 138 | if person is None: | Conditional | Checks person is None. | Only the matching branch executes in FaceEnrollment.save. | Branch body |
| 139 | raise ValueError('Select an unknown person with captured photos.') | Exception | Raises ValueError('Select an unknown person with captured photos.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | with TemporaryDirectory(prefix='.enrollment-', dir=self.gallery) as temporary: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 142 | folder = Path(temporary) / 'photos' | Assignment / annotation | Updates folder from Path(temporary) / 'photos'. | Evaluated in FaceEnrollment.save; state changes may affect later calls. | folder |
| 143 | folder.mkdir() | Function or method call | Applies folder.mkdir to the configured arguments. | Runs when FaceEnrollment.save reaches the expression. | folder.mkdir |
| 144 | for i, sample in enumerate(person.samples, start=1): | Iteration | Binds (i, sample) for members of enumerate(person.samples, start=1). | Repeats the enclosed operations in FaceEnrollment.save. | Loop body |
| 145 | if not cv2.imwrite(str(folder / f'sample_{i:02}.png'), sample.photo): | Conditional | Checks not cv2.imwrite(str(folder / f'sample_{i:02}.png'), sample.photo). | Only the matching branch executes in FaceEnrollment.save. | Branch body |
| 146 | raise OSError('OpenCV could not save a reference photo.') | Exception | Raises OSError('OpenCV could not save a reference photo.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 147 | folder.rename(self.gallery / name) | Function or method call | Applies folder.rename to self.gallery / name. | Runs when FaceEnrollment.save reaches the expression. | folder.rename |
| 148 | del self.pending[person_id] | Statement / continuation | Contributes del self.pending[person_id] to the surrounding expression, declaration or configuration. | Interpreted in FaceEnrollment.save; effects depend on adjacent lines. | Enclosing construct |
| 149 | return name, np.stack([sample.embedding for sample in person.samples]) | Return | Exits with (name, np.stack([sample.embedding for sample in person.samples])). | Control and any result return to the caller. | Caller |

<a id="f-88eafc05521960"></a>

#### 10.48 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_environment_probe.py

- Package and format booster_t2_perception · python · mode depends on caller. 81 lines.
- Role face environment probe — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions check_module L7, main L30.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import platform
    4  import sys
    5  
    6  
    7  def check_module(label, module_name):
    8      try:
    9          module = __import__(module_name)
   10          version = getattr(module, "__version__", "UNKNOWN")
   11          path = getattr(module, "__file__", "UNKNOWN")
   12  
   13          print(
   14              f"[PASS] {label:<20} "
   15              f"version={version} "
   16              f"path={path}"
   17          )
   18  
   19          return True
   20  
   21      except Exception as exc:
   22          print(
   23              f"[FAIL] {label:<20} "
   24              f"{type(exc).__name__}: {exc}"
   25          )
   26  
   27          return False
   28  
   29  
   30  def main():
   31      print()
   32      print("=" * 72)
   33      print("HUMANOID FACIAL RECOGNITION ENVIRONMENT PROBE")
   34      print("=" * 72)
   35  
   36      print(f"Python:       {sys.version.split()[0]}")
   37      print(f"Executable:   {sys.executable}")
   38      print(f"Architecture: {platform.machine()}")
   39      print()
   40  
   41      checks = []
   42  
   43      checks.append(check_module("NumPy", "numpy"))
   44      checks.append(check_module("OpenCV", "cv2"))
   45      checks.append(check_module("rclpy", "rclpy"))
   46      checks.append(check_module("sensor_msgs", "sensor_msgs"))
   47      checks.append(check_module("cv_bridge", "cv_bridge"))
   48      checks.append(check_module("ONNX Runtime", "onnxruntime"))
   49      checks.append(check_module("InsightFace", "insightface"))
   50  
   51      print()
   52  
   53      try:
   54          import onnxruntime as ort
   55  
   56          print("ONNX Runtime providers:")
   57  
   58          for provider in ort.get_available_providers():
   59              print(f"  - {provider}")
   60  
   61      except Exception:
   62          pass
   63  
   64      print()
   65      print("=" * 72)
   66  
   67      passed = sum(checks)
   68      total = len(checks)
   69  
   70      print(f"RESULT: {passed}/{total} dependencies available")
   71  
   72      if passed == total:
   73          print("SECTION 03 ENVIRONMENT: PASS")
   74      else:
   75          print("SECTION 03 ENVIRONMENT: NOT READY")
   76  
   77      print("=" * 72)
   78  
   79  
   80  if __name__ == "__main__":
   81      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import platform | Python import | import platform | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | def check_module(label, module_name): | Function definition | Binds check_module with arguments label, module_name . | Defines the callable during module or class initialization; body runs on invocation. | check_module |
| 8 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in check_module; effects depend on adjacent lines. | Enclosing construct |
| 9 | module = __import__(module_name) | Assignment / annotation | Updates module from __import__(module_name). | Evaluated in check_module; state changes may affect later calls. | module |
| 10 | version = getattr(module, "__version__", "UNKNOWN") | Assignment / annotation | Updates version from getattr(module, '__version__', 'UNKNOWN'). | Evaluated in check_module; state changes may affect later calls. | version |
| 11 | path = getattr(module, "__file__", "UNKNOWN") | Assignment / annotation | Updates path from getattr(module, '__file__', 'UNKNOWN'). | Evaluated in check_module; state changes may affect later calls. | path |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | print( | Function or method call | Applies print to f'[PASS] {label:&lt;20} version={version} path={path}'. | Runs when check_module reaches the expression. | print |
| 14 | f"[PASS] {label:&lt;20} " | Statement / continuation | Contributes f"[PASS] {label:&lt;20} " to the surrounding expression, declaration or configuration. | Interpreted in check_module; effects depend on adjacent lines. | Enclosing construct |
| 15 | f"version={version} " | Statement / continuation | Contributes f"version={version} " to the surrounding expression, declaration or configuration. | Interpreted in check_module; effects depend on adjacent lines. | Enclosing construct |
| 16 | f"path={path}" | Statement / continuation | Contributes f"path={path}" to the surrounding expression, declaration or configuration. | Interpreted in check_module; effects depend on adjacent lines. | Enclosing construct |
| 17 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in check_module; effects depend on adjacent lines. | Enclosing construct |
| 22 | print( | Function or method call | Applies print to f'[FAIL] {label:&lt;20} {type(exc).__name__}: {exc}'. | Runs when check_module reaches the expression. | print |
| 23 | f"[FAIL] {label:&lt;20} " | Statement / continuation | Contributes f"[FAIL] {label:&lt;20} " to the surrounding expression, declaration or configuration. | Interpreted in check_module; effects depend on adjacent lines. | Enclosing construct |
| 24 | f"{type(exc).__name__}: {exc}" | Function or method call | Applies type to exc. | Runs when check_module reaches the expression. | type |
| 25 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 31 | print() | Function or method call | Applies print to the configured arguments. | Runs when main reaches the expression. | print |
| 32 | print("=" * 72) | Function or method call | Applies print to '=' * 72. | Runs when main reaches the expression. | print |
| 33 | print("HUMANOID FACIAL RECOGNITION ENVIRONMENT PROBE") | Function or method call | Applies print to 'HUMANOID FACIAL RECOGNITION ENVIRONMENT PROBE'. | Runs when main reaches the expression. | print |
| 34 | print("=" * 72) | Function or method call | Applies print to '=' * 72. | Runs when main reaches the expression. | print |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | print(f"Python:       {sys.version.split()[0]}") | Function or method call | Applies print to f'Python: {sys.version.split()[0]}'. | Runs when main reaches the expression. | print |
| 37 | print(f"Executable:   {sys.executable}") | Function or method call | Applies print to f'Executable: {sys.executable}'. | Runs when main reaches the expression. | print |
| 38 | print(f"Architecture: {platform.machine()}") | Function or method call | Applies print to f'Architecture: {platform.machine()}'. | Runs when main reaches the expression. | print |
| 39 | print() | Function or method call | Applies print to the configured arguments. | Runs when main reaches the expression. | print |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | checks = [] | Assignment / annotation | Updates checks from []. | Evaluated in main; state changes may affect later calls. | checks |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | checks.append(check_module("NumPy", "numpy")) | Function or method call | Applies checks.append to check_module('NumPy', 'numpy'). | Runs when main reaches the expression. | checks.append |
| 44 | checks.append(check_module("OpenCV", "cv2")) | Function or method call | Applies checks.append to check_module('OpenCV', 'cv2'). | Runs when main reaches the expression. | checks.append |
| 45 | checks.append(check_module("rclpy", "rclpy")) | Function or method call | Applies checks.append to check_module('rclpy', 'rclpy'). | Runs when main reaches the expression. | checks.append |
| 46 | checks.append(check_module("sensor_msgs", "sensor_msgs")) | Function or method call | Applies checks.append to check_module('sensor_msgs', 'sensor_msgs'). | Runs when main reaches the expression. | checks.append |
| 47 | checks.append(check_module("cv_bridge", "cv_bridge")) | Function or method call | Applies checks.append to check_module('cv_bridge', 'cv_bridge'). | Runs when main reaches the expression. | checks.append |
| 48 | checks.append(check_module("ONNX Runtime", "onnxruntime")) | Function or method call | Applies checks.append to check_module('ONNX Runtime', 'onnxruntime'). | Runs when main reaches the expression. | checks.append |
| 49 | checks.append(check_module("InsightFace", "insightface")) | Function or method call | Applies checks.append to check_module('InsightFace', 'insightface'). | Runs when main reaches the expression. | checks.append |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | print() | Function or method call | Applies print to the configured arguments. | Runs when main reaches the expression. | print |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 54 | import onnxruntime as ort | Python import | import onnxruntime as ort | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | print("ONNX Runtime providers:") | Function or method call | Applies print to 'ONNX Runtime providers:'. | Runs when main reaches the expression. | print |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | for provider in ort.get_available_providers(): | Iteration | Binds provider for members of ort.get_available_providers(). | Repeats the enclosed operations in main. | Loop body |
| 59 | print(f"  - {provider}") | Function or method call | Applies print to f' - {provider}'. | Runs when main reaches the expression. | print |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | except Exception: | Statement / continuation | Contributes except Exception: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 62 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | print() | Function or method call | Applies print to the configured arguments. | Runs when main reaches the expression. | print |
| 65 | print("=" * 72) | Function or method call | Applies print to '=' * 72. | Runs when main reaches the expression. | print |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | passed = sum(checks) | Assignment / annotation | Updates passed from sum(checks). | Evaluated in main; state changes may affect later calls. | passed |
| 68 | total = len(checks) | Assignment / annotation | Updates total from len(checks). | Evaluated in main; state changes may affect later calls. | total |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | print(f"RESULT: {passed}/{total} dependencies available") | Function or method call | Applies print to f'RESULT: {passed}/{total} dependencies available'. | Runs when main reaches the expression. | print |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | if passed == total: | Conditional | Checks passed == total. | Only the matching branch executes in main. | Branch body |
| 73 | print("SECTION 03 ENVIRONMENT: PASS") | Function or method call | Applies print to 'SECTION 03 ENVIRONMENT: PASS'. | Runs when main reaches the expression. | print |
| 74 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 75 | print("SECTION 03 ENVIRONMENT: NOT READY") | Function or method call | Applies print to 'SECTION 03 ENVIRONMENT: NOT READY'. | Runs when main reaches the expression. | print |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | print("=" * 72) | Function or method call | Applies print to '=' * 72. | Runs when main reaches the expression. | print |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 81 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-e4ef0057df0fb7"></a>

#### 10.49 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_playback.py

- Package and format booster_t2_perception · python · mode depends on caller. 457 lines.
- Role Desktop camera playback with a local face enrollment operator panel..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_enrollment.py](#f-e94ffeca8bd952).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py](#f-83f981f440238c).
- Definitions PlaybackWindow L17, run_playback L358, __init__ L20, selection L135, select_person L140, update_buttons L150, request L162, show_selection L173, add_thumbnail L201, update_people L211, update_frame L241, draw L246, draw_badge L291, update_status L343, run_ros L375, update L420, candidate L310, obscured_area L315.

**Original source with line numbers**

```python
    1  """Desktop camera playback with a local face enrollment operator panel."""
    2  
    3  from collections import Counter, deque
    4  from queue import Empty, Queue
    5  from threading import Event, Lock, Thread
    6  import time
    7  import tkinter as tk
    8  from tkinter import ttk
    9  
   10  import cv2
   11  from PIL import Image as PillowImage, ImageTk
   12  from rclpy.executors import ExternalShutdownException, SingleThreadedExecutor
   13  
   14  from .face_enrollment import reference_files
   15  
   16  
   17  class PlaybackWindow:
   18      """Draw camera detections and let the operator label a selected unknown face."""
   19  
   20      def __init__(self, root, camera_topic, commands, gallery, expression_available=False):
   21          self.root = root
   22          self.commands = commands
   23          self.camera_topic = camera_topic
   24          self.gallery = gallery
   25          self.groups = {}
   26          self.saved_people = {}
   27          self.rows = {}
   28          self.current_selection = None
   29          self.frame = None
   30          self.photo = None
   31          self.previews = []
   32          self.last_frame_at = None
   33          self.rate = 0.0
   34          self.identity_counts = (0, 0)
   35          self.waiting = False
   36  
   37          root.title('Booster T2 · Face recognition')
   38          root.geometry('1180x690')
   39          root.minsize(820, 500)
   40          root.columnconfigure(0, weight=3)
   41          root.columnconfigure(1, weight=2)
   42          root.rowconfigure(0, weight=1)
   43          style = ttk.Style(root)
   44          style.theme_use('clam')
   45          style.configure('TLabelframe.Label', font=('TkDefaultFont', 11, 'bold'))
   46          style.configure('Treeview', rowheight=28)
   47  
   48          camera = ttk.LabelFrame(root, text='Camera playback', padding=8)
   49          camera.grid(row=0, column=0, sticky='nsew', padx=(12, 6), pady=(12, 6))
   50          camera.columnconfigure(0, weight=1)
   51          camera.rowconfigure(1, weight=1)
   52          self.show_expression = tk.BooleanVar(value=False)
   53          self.expression_button = ttk.Checkbutton(
   54              camera, text='Expression', variable=self.show_expression, command=self.draw,
   55          )
   56          self.expression_button.grid(row=0, column=1, sticky='e', pady=(0, 6))
   57          if not expression_available:
   58              self.expression_button.state(['disabled'])
   59              ttk.Label(camera, text='Expression model unavailable').grid(
   60                  row=0, column=0, sticky='w', pady=(0, 6),
   61              )
   62          self.canvas = tk.Canvas(camera, background='#111923', highlightthickness=0)
   63          self.canvas.grid(row=1, column=0, columnspan=2, sticky='nsew')
   64          self.canvas.bind('<Configure>', lambda _event: self.draw())
   65          self.canvas.create_text(
   66              24, 24, anchor='nw', text='Waiting for camera frames', fill='#e2e8f0',
   67          )
   68  
   69          status = ttk.LabelFrame(root, text='Camera status', padding=10)
   70          status.grid(row=1, column=0, sticky='ew', padx=(12, 6), pady=(6, 12))
   71          ttk.Label(status, text=camera_topic).grid(row=0, column=0, sticky='w')
   72          self.status_text = tk.StringVar(value='Waiting for camera frames')
   73          ttk.Label(status, textvariable=self.status_text).grid(
   74              row=1, column=0, sticky='w', pady=(5, 0),
   75          )
   76  
   77          people = ttk.LabelFrame(root, text='Name people', padding=12)
   78          people.grid(row=0, rowspan=2, column=1, sticky='nsew', padx=(6, 12), pady=12)
   79          people.columnconfigure(0, weight=1)
   80          people.columnconfigure(1, weight=1)
   81          people.rowconfigure(1, weight=1)
   82          ttk.Label(people, text='People').grid(row=0, column=0, columnspan=2, sticky='w')
   83          self.list = ttk.Treeview(
   84              people, columns=('person', 'photos'), show='headings', selectmode='browse', height=6,
   85          )
   86          self.list.heading('person', text='Person')
   87          self.list.heading('photos', text='Photos')
   88          self.list.column('person', width=200, minwidth=85)
   89          self.list.column('photos', width=80, minwidth=50, anchor='center')
   90          self.list.grid(row=1, column=0, columnspan=2, sticky='nsew', pady=(5, 10))
   91          scrollbar = ttk.Scrollbar(people, orient='vertical', command=self.list.yview)
   92          scrollbar.grid(row=1, column=2, sticky='ns', pady=(5, 10))
   93          self.list.configure(yscrollcommand=scrollbar.set)
   94          self.list.bind('<<TreeviewSelect>>', self.select_person)
   95  
   96          reference_panel = ttk.LabelFrame(people, text='Reference photos', padding=8)
   97          reference_panel.grid(row=2, column=0, columnspan=3, sticky='ew', pady=(0, 12))
   98          reference_panel.columnconfigure(0, weight=1)
   99          self.photo_canvas = tk.Canvas(
  100              reference_panel, width=300, height=170, highlightthickness=0,
  101              background=style.lookup('TFrame', 'background'),
  102          )
  103          self.photo_canvas.grid(row=0, column=0, sticky='ew')
  104          photo_scroll = ttk.Scrollbar(
  105              reference_panel, orient='vertical', command=self.photo_canvas.yview,
  106          )
  107          photo_scroll.grid(row=0, column=1, sticky='ns')
  108          self.photo_canvas.configure(yscrollcommand=photo_scroll.set)
  109          self.photos = ttk.Frame(self.photo_canvas)
  110          self.photo_canvas.create_window((0, 0), window=self.photos, anchor='nw')
  111          self.photos.bind(
  112              '<Configure>',
  113              lambda _event: self.photo_canvas.configure(scrollregion=self.photo_canvas.bbox('all')),
  114          )
  115          self.name = tk.StringVar()
  116          self.name.trace_add('write', lambda *_args: self.update_buttons())
  117          ttk.Label(people, text='Person’s name').grid(row=3, column=0, columnspan=2, sticky='w')
  118          self.name_entry = ttk.Entry(people, textvariable=self.name)
  119          self.name_entry.grid(row=4, column=0, columnspan=2, sticky='ew', pady=(5, 8))
  120          self.name_entry.bind('<Return>', lambda _event: self.request('save'))
  121          self.save_button = ttk.Button(
  122              people, text='Save name', command=lambda: self.request('save'),
  123          )
  124          self.save_button.grid(row=5, column=0, sticky='ew', padx=(0, 4))
  125          self.discard_button = ttk.Button(
  126              people, text='Discard', command=lambda: self.request('discard'),
  127          )
  128          self.discard_button.grid(row=5, column=1, sticky='ew', padx=(4, 0))
  129          self.feedback = tk.StringVar(value='Select a person to view photos or change their name.')
  130          ttk.Label(people, textvariable=self.feedback, wraplength=320, justify='left').grid(
  131              row=6, column=0, columnspan=2, sticky='w', pady=(10, 0),
  132          )
  133          self.show_selection()
  134  
  135      def selection(self):
  136          """Return the selected kind and person identifier, if any."""
  137          selected = self.list.selection()
  138          return self.rows.get(selected[0]) if selected else None
  139  
  140      def select_person(self, _event=None):
  141          """Prefill an enrolled person's name, preserving edits during frame updates."""
  142          selection = self.selection()
  143          if selection == self.current_selection:
  144              return
  145          self.current_selection = selection
  146          known = selection is not None and selection[0] == 'saved'
  147          self.name.set(selection[1] if known else '')
  148          self.show_selection()
  149  
  150      def update_buttons(self):
  151          """Offer enrollment for unknowns and renaming for saved people."""
  152          selection = self.selection()
  153          can_act = selection is not None and not self.waiting
  154          known = selection is not None and selection[0] == 'saved'
  155          entered = self.name.get().strip()
  156          can_save = can_act and entered and (not known or entered != selection[1])
  157          self.save_button.configure(
  158              text='Rename' if known else 'Save name', state='normal' if can_save else 'disabled',
  159          )
  160          self.discard_button.configure(state='normal' if can_act and not known else 'disabled')
  161  
  162      def request(self, operation):
  163          """Send the selected operator action to the ROS worker."""
  164          selected = self.selection()
  165          button = self.save_button if operation == 'save' else self.discard_button
  166          if selected is None or str(button['state']) == 'disabled':
  167              return
  168          kind, person = selected
  169          self.waiting = True
  170          self.commands.put(('rename' if kind == 'saved' else operation, person, self.name.get()))
  171          self.update_buttons()
  172  
  173      def show_selection(self):
  174          """Populate the photo explorer for the selected person."""
  175          for widget in self.photos.winfo_children():
  176              widget.destroy()
  177          self.previews.clear()
  178          selected = self.selection()
  179          message = 'Select a person to see their photos.'
  180          if selected and selected[0] == 'saved':
  181              message = 'No saved reference photos could be opened.'
  182              try:
  183                  paths = reference_files(self.gallery / selected[1])
  184              except OSError:
  185                  paths = []
  186              for path in paths:
  187                  try:
  188                      with PillowImage.open(path) as image:
  189                          self.add_thumbnail(image)
  190                  except (OSError, ValueError, PillowImage.DecompressionBombError):
  191                      continue
  192          elif selected:
  193              message = 'Captured photos appear here.'
  194              for photo in self.groups.get(selected[1], ()):
  195                  self.add_thumbnail(PillowImage.fromarray(cv2.cvtColor(photo, cv2.COLOR_BGR2RGB)))
  196          if not self.previews:
  197              ttk.Label(self.photos, text=message, wraplength=260).grid(row=0, column=0)
  198          self.photo_canvas.yview_moveto(0)
  199          self.update_buttons()
  200  
  201      def add_thumbnail(self, image):
  202          """Add a scaled thumbnail and keep it alive while its widget is displayed."""
  203          image.thumbnail((88, 75))
  204          picture = ImageTk.PhotoImage(image)
  205          index = len(self.previews)
  206          self.previews.append(picture)
  207          ttk.Label(self.photos, image=picture).grid(
  208              row=index // 3, column=index % 3, padx=4, pady=4,
  209          )
  210  
  211      def update_people(self, groups, saved_people):
  212          """Refresh both saved identities and unknown groups without losing edits."""
  213          selected = self.selection()
  214          unknown_id = selected[1] if selected and selected[0] == 'unknown' else None
  215          old = self.groups.get(unknown_id, ())
  216          self.groups = groups
  217          self.saved_people = saved_people
  218          rows = {}
  219          for name, count in sorted(saved_people.items(), key=lambda item: item[0].casefold()):
  220              rows[f'saved:{name}'] = (('saved', name), (name, count))
  221          for person_id, photos in groups.items():
  222              rows[f'unknown:{person_id}'] = (
  223                  ('unknown', person_id), (f'Unknown {person_id}', len(photos)),
  224              )
  225          self.rows = {key: person for key, (person, _) in rows.items()}
  226          for row in self.list.get_children():
  227              if row not in rows:
  228                  self.list.delete(row)
  229          for position, (key, (_, values)) in enumerate(rows.items()):
  230              if self.list.exists(key):
  231                  self.list.item(key, values=values)
  232                  if self.list.index(key) != position:
  233                      self.list.move(key, '', position)
  234              else:
  235                  self.list.insert('', position, iid=key, values=values)
  236          if self.selection() != self.current_selection:
  237              self.select_person()
  238          elif len(old) != len(groups.get(unknown_id, ())):
  239              self.show_selection()
  240  
  241      def update_frame(self, frame, arrived, fps):
  242          """Keep the latest frame and draw its bounding boxes."""
  243          self.frame, self.last_frame_at, self.rate = frame, arrived, fps
  244          self.draw()
  245  
  246      def draw(self):
  247          """Render a letterboxed camera frame and position labels on its face boxes."""
  248          if self.frame is None:
  249              return
  250          image, detections = self.frame
  251          height, width = image.shape[:2]
  252          canvas_width = max(1, self.canvas.winfo_width())
  253          canvas_height = max(1, self.canvas.winfo_height())
  254          scale = min(canvas_width / width, canvas_height / height)
  255          resized = cv2.resize(image, (max(1, round(width * scale)), max(1, round(height * scale))))
  256          x_offset = (canvas_width - resized.shape[1]) / 2
  257          y_offset = (canvas_height - resized.shape[0]) / 2
  258          display_image = PillowImage.fromarray(cv2.cvtColor(resized, cv2.COLOR_BGR2RGB))
  259          self.photo = ImageTk.PhotoImage(display_image)
  260          self.canvas.delete('all')
  261          self.canvas.create_image(x_offset, y_offset, anchor='nw', image=self.photo)
  262          overlays = []
  263          show_expression = self.show_expression.get()
  264          for face in detections:
  265              box = face['bbox']
  266              x1, x2 = (x_offset + box[key] * scale for key in ('x1', 'x2'))
  267              y1, y2 = (y_offset + box[key] * scale for key in ('y1', 'y2'))
  268              name, person_id = face['name'], face.get('unknown_id')
  269              if name is None:
  270                  label = f'Unknown {person_id}' if person_id else 'Unknown'
  271                  text = f"{label}  ·  Face {face['score']:.2f}"
  272                  color = '#ffd166'
  273              else:
  274                  text = f"{name}  ·  Match {face['similarity']:.2f}"
  275                  color = '#75e4a5'
  276              if show_expression:
  277                  expression = face.get('expression')
  278                  text = (f"{expression['label'].capitalize()}  ·  {expression['score']:.1f}/100"
  279                          if expression else 'Expression unavailable')
  280              bounds = (x1, y1, x2, y2)
  281              self.canvas.create_rectangle(*bounds, outline=color, width=2, tags='face_box')
  282              overlays.append((bounds, text, color))
  283  
  284          # Draw badges after all boxes so a second face's outline cannot cross a name.
  285          faces = [bounds for bounds, _, _ in overlays]
  286          badges = []
  287          for bounds, text, color in overlays:
  288              badges.append(self.draw_badge(bounds, text, color, faces, badges))
  289          self.canvas.tag_raise('face_badge')
  290  
  291      def draw_badge(self, bounds, text, color, faces, badges):
  292          """Place a name beside its detection while avoiding other names and faces."""
  293          margin, gap = 4, 5
  294          width, height = self.canvas.winfo_width(), self.canvas.winfo_height()
  295          caption = self.canvas.create_text(
  296              0, 0, anchor='nw', text=text, fill='#111923',
  297              font=('TkDefaultFont', 11, 'bold'), width=max(1, width - 4 * margin),
  298              tags='face_caption',
  299          )
  300          left, top, right, bottom = self.canvas.bbox(caption)
  301          badge_width, badge_height = right - left + 8, bottom - top + 4
  302          x1, y1, x2, y2 = bounds
  303          nearby = [
  304              (x1, y1 - gap - badge_height), (x1, y2 + gap),
  305              (x1 - gap - badge_width, y1), (x2 + gap, y1),
  306          ]
  307          for _, other_top, _, other_bottom in badges:
  308              nearby.extend(((x1, other_top - badge_height - gap), (x1, other_bottom + gap)))
  309  
  310          def candidate(x, y):
  311              x = max(margin, min(x, width - badge_width - margin))
  312              y = max(margin, min(y, height - badge_height - margin))
  313              return x, y, x + badge_width, y + badge_height
  314  
  315          def obscured_area(label, others):
  316              x, y, right, bottom = label
  317              return sum(
  318                  max(0, min(right, other_right) - max(x, other_left))
  319                  * max(0, min(bottom, other_bottom) - max(y, other_top))
  320                  for other_left, other_top, other_right, other_bottom in others
  321              )
  322  
  323          badge = min(
  324              (candidate(x, y) for x, y in nearby),
  325              key=lambda label: (obscured_area(label, badges), obscured_area(label, faces)),
  326          )
  327          x, y, right, bottom = badge
  328          box_x, box_y = (x1 + x2) / 2, (y1 + y2) / 2
  329          anchor_x = min(max(box_x, x), right)
  330          anchor_y = min(max(box_y, y), bottom)
  331          self.canvas.create_line(
  332              anchor_x, anchor_y, min(max(anchor_x, x1), x2), min(max(anchor_y, y1), y2),
  333              fill=color, width=2,
  334          )
  335          self.canvas.move(caption, x + 4 - left, y + 2 - top)
  336          background = self.canvas.create_rectangle(
  337              *badge, fill=color, outline='', tags='face_badge',
  338          )
  339          self.canvas.tag_lower(background, caption)
  340          self.canvas.addtag_withtag('face_badge', caption)
  341          return badge
  342  
  343      def update_status(self):
  344          """Show feed freshness and counts even during camera outages."""
  345          if self.frame is None:
  346              return
  347          image, faces = self.frame
  348          stale = time.monotonic() - self.last_frame_at > 2.0
  349          feed = 'Camera stalled' if stale else f'Live · {self.rate:.1f} processed FPS'
  350          height, width = image.shape[:2]
  351          identities, samples = self.identity_counts
  352          self.status_text.set(
  353              f'{feed} · {width} × {height}\n'
  354              f'{len(faces)} faces · {identities} enrolled people · {samples} saved photos',
  355          )
  356  
  357  
  358  def run_playback(node):
  359      """Run Tk on the main thread and serialize ROS and gallery writes on a worker."""
  360      try:
  361          root = tk.Tk()
  362      except tk.TclError as error:
  363          raise RuntimeError(f'Could not open the camera playback window: {error}') from error
  364  
  365      commands, notices = Queue(), Queue()
  366      window = PlaybackWindow(
  367          root, node.camera_topic, commands, node.enrollment.gallery, node.expression is not None,
  368      )
  369      quit_requested, lock = Event(), Lock()
  370      latest = None
  371      group_state = (node.enrollment.snapshot(), Counter(node.names))
  372      executor = SingleThreadedExecutor(context=node.context)
  373      executor.add_node(node)
  374  
  375      def run_ros():
  376          nonlocal latest, group_state
  377          last_frame = None
  378          frame_times = deque(maxlen=20)
  379          try:
  380              while not quit_requested.is_set() and node.context.ok():
  381                  executor.spin_once(timeout_sec=0.05)
  382                  if not commands.empty():
  383                      operation, selected, name = commands.get_nowait()
  384                      try:
  385                          if operation == 'save':
  386                              name, count = node.enroll(selected, name)
  387                              notices.put(f'Saved {count} reference photo(s) for {name}.')
  388                          elif operation == 'rename':
  389                              name = node.rename_identity(selected, name)
  390                              notices.put(f'Renamed {selected} to {name}.')
  391                          else:
  392                              node.enrollment.pending.pop(selected, None)
  393                              notices.put('Discarded captured photos.')
  394                      except (OSError, ValueError, cv2.error) as error:
  395                          notices.put(str(error))
  396                      with lock:
  397                          group_state = (node.enrollment.snapshot(), Counter(node.names))
  398                  frame = node.preview_frame
  399                  if frame is not None and frame is not last_frame:
  400                      last_frame = frame
  401                      now = time.monotonic()
  402                      frame_times.append(now)
  403                      fps = (len(frame_times) - 1) / max(0.001, now - frame_times[0])
  404                      groups = node.enrollment.snapshot()
  405                      with lock:
  406                          latest = (frame, now, fps)
  407                          previous = group_state[0]
  408                          if groups.keys() != previous.keys() or any(
  409                              len(photos) != len(previous[key]) for key, photos in groups.items()
  410                          ):
  411                              group_state = (groups, group_state[1])
  412          except ExternalShutdownException:
  413              pass
  414          finally:
  415              quit_requested.set()
  416  
  417      displayed = None
  418      displayed_people = None
  419  
  420      def update():
  421          nonlocal displayed, displayed_people
  422          if quit_requested.is_set():
  423              root.quit()
  424              return
  425          with lock:
  426              frame = latest
  427              people = group_state
  428          if frame is not None and frame is not displayed:
  429              window.update_frame(*frame)
  430              displayed = frame
  431          if people is not displayed_people:
  432              groups, saved_people = people
  433              window.identity_counts = (len(saved_people), sum(saved_people.values()))
  434              window.update_people(groups, saved_people)
  435              displayed_people = people
  436          try:
  437              message = notices.get_nowait()
  438          except Empty:
  439              pass
  440          else:
  441              window.waiting = False
  442              window.feedback.set(message)
  443              window.update_buttons()
  444          window.update_status()
  445          root.after(40, update)
  446  
  447      worker = Thread(target=run_ros, name='face-recognition-ros')
  448      worker.start()
  449      root.protocol('WM_DELETE_WINDOW', root.quit)
  450      root.after(0, update)
  451      try:
  452          root.mainloop()
  453      finally:
  454          quit_requested.set()
  455          worker.join()
  456          executor.shutdown()
  457          root.destroy()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Desktop camera playback with a local face enrollment operator panel.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from collections import Counter, deque | Python import | from collections import Counter, deque | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from queue import Empty, Queue | Python import | from queue import Empty, Queue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from threading import Event, Lock, Thread | Python import | from threading import Event, Lock, Thread | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import tkinter as tk | Python import | import tkinter as tk | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from tkinter import ttk | Python import | from tkinter import ttk | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from PIL import Image as PillowImage, ImageTk | Python import | from PIL import Image as PillowImage, ImageTk | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.executors import ExternalShutdownException, SingleThreadedExecutor | Python import | from rclpy.executors import ExternalShutdownException, SingleThreadedExecutor | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from .face_enrollment import reference_files | Python import | from .face_enrollment import reference_files | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | class PlaybackWindow: | Class definition | Binds PlaybackWindow with bases object. | Class body is evaluated when the definition is reached. | PlaybackWindow |
| 18 | """Draw camera detections and let the operator label a selected unknown face.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | def __init__(self, root, camera_topic, commands, gallery, expression_available=False): | Function definition | Binds __init__ with arguments self, root, camera_topic, commands, gallery, expression_available=False . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 21 | self.root = root | Assignment / annotation | Updates self.root from root. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.root |
| 22 | self.commands = commands | Assignment / annotation | Updates self.commands from commands. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.commands |
| 23 | self.camera_topic = camera_topic | Assignment / annotation | Updates self.camera_topic from camera_topic. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.camera_topic |
| 24 | self.gallery = gallery | Assignment / annotation | Updates self.gallery from gallery. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.gallery |
| 25 | self.groups = {} | Assignment / annotation | Updates self.groups from {}. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.groups |
| 26 | self.saved_people = {} | Assignment / annotation | Updates self.saved_people from {}. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.saved_people |
| 27 | self.rows = {} | Assignment / annotation | Updates self.rows from {}. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.rows |
| 28 | self.current_selection = None | Assignment / annotation | Updates self.current_selection from None. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.current_selection |
| 29 | self.frame = None | Assignment / annotation | Updates self.frame from None. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.frame |
| 30 | self.photo = None | Assignment / annotation | Updates self.photo from None. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.photo |
| 31 | self.previews = [] | Assignment / annotation | Updates self.previews from []. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.previews |
| 32 | self.last_frame_at = None | Assignment / annotation | Updates self.last_frame_at from None. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.last_frame_at |
| 33 | self.rate = 0.0 | Assignment / annotation | Updates self.rate from 0.0. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.rate |
| 34 | self.identity_counts = (0, 0) | Assignment / annotation | Updates self.identity_counts from (0, 0). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.identity_counts |
| 35 | self.waiting = False | Assignment / annotation | Updates self.waiting from False. | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.waiting |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | root.title('Booster T2 · Face recognition') | Function or method call | Applies root.title to 'Booster T2 · Face recognition'. | Runs when PlaybackWindow.__init__ reaches the expression. | root.title |
| 38 | root.geometry('1180x690') | Function or method call | Applies root.geometry to '1180x690'. | Runs when PlaybackWindow.__init__ reaches the expression. | root.geometry |
| 39 | root.minsize(820, 500) | Function or method call | Applies root.minsize to 820, 500. | Runs when PlaybackWindow.__init__ reaches the expression. | root.minsize |
| 40 | root.columnconfigure(0, weight=3) | Function or method call | Applies root.columnconfigure to 0. | Runs when PlaybackWindow.__init__ reaches the expression. | root.columnconfigure |
| 41 | root.columnconfigure(1, weight=2) | Function or method call | Applies root.columnconfigure to 1. | Runs when PlaybackWindow.__init__ reaches the expression. | root.columnconfigure |
| 42 | root.rowconfigure(0, weight=1) | Function or method call | Applies root.rowconfigure to 0. | Runs when PlaybackWindow.__init__ reaches the expression. | root.rowconfigure |
| 43 | style = ttk.Style(root) | Assignment / annotation | Updates style from ttk.Style(root). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | style |
| 44 | style.theme_use('clam') | Function or method call | Applies style.theme_use to 'clam'. | Runs when PlaybackWindow.__init__ reaches the expression. | style.theme_use |
| 45 | style.configure('TLabelframe.Label', font=('TkDefaultFont', 11, 'bold')) | Function or method call | Applies style.configure to 'TLabelframe.Label'. | Runs when PlaybackWindow.__init__ reaches the expression. | style.configure |
| 46 | style.configure('Treeview', rowheight=28) | Function or method call | Applies style.configure to 'Treeview'. | Runs when PlaybackWindow.__init__ reaches the expression. | style.configure |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | camera = ttk.LabelFrame(root, text='Camera playback', padding=8) | Assignment / annotation | Updates camera from ttk.LabelFrame(root, text='Camera playback', padding=8). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | camera |
| 49 | camera.grid(row=0, column=0, sticky='nsew', padx=(12, 6), pady=(12, 6)) | Function or method call | Applies camera.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | camera.grid |
| 50 | camera.columnconfigure(0, weight=1) | Function or method call | Applies camera.columnconfigure to 0. | Runs when PlaybackWindow.__init__ reaches the expression. | camera.columnconfigure |
| 51 | camera.rowconfigure(1, weight=1) | Function or method call | Applies camera.rowconfigure to 1. | Runs when PlaybackWindow.__init__ reaches the expression. | camera.rowconfigure |
| 52 | self.show_expression = tk.BooleanVar(value=False) | Assignment / annotation | Updates self.show_expression from tk.BooleanVar(value=False). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.show_expression |
| 53 | self.expression_button = ttk.Checkbutton( | Assignment / annotation | Updates self.expression_button from ttk.Checkbutton(camera, text='Expression', variable=self.show_expression, command=self.draw). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.expression_button |
| 54 | camera, text='Expression', variable=self.show_expression, command=self.draw, | Statement / continuation | Contributes camera, text='Expression', variable=self.show_expression, command=self.draw, to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 55 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | self.expression_button.grid(row=0, column=1, sticky='e', pady=(0, 6)) | Function or method call | Applies self.expression_button.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.expression_button.grid |
| 57 | if not expression_available: | Conditional | Checks not expression_available. | Only the matching branch executes in PlaybackWindow.__init__. | Branch body |
| 58 | self.expression_button.state(['disabled']) | Function or method call | Applies self.expression_button.state to ['disabled']. | Runs when PlaybackWindow.__init__ reaches the expression. | self.expression_button.state |
| 59 | ttk.Label(camera, text='Expression model unavailable').grid( | Function or method call | Applies ttk.Label(camera, text='Expression model unavailable').grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | ttk.Label(camera, text='Expression model unavailable').grid |
| 60 | row=0, column=0, sticky='w', pady=(0, 6), | Statement / continuation | Contributes row=0, column=0, sticky='w', pady=(0, 6), to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 61 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | self.canvas = tk.Canvas(camera, background='#111923', highlightthickness=0) | Assignment / annotation | Updates self.canvas from tk.Canvas(camera, background='#111923', highlightthickness=0). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.canvas |
| 63 | self.canvas.grid(row=1, column=0, columnspan=2, sticky='nsew') | Function or method call | Applies self.canvas.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.canvas.grid |
| 64 | self.canvas.bind('&lt;Configure&gt;', lambda _event: self.draw()) | Function or method call | Applies self.canvas.bind to '&lt;Configure&gt;', lambda _event: self.draw(). | Runs when PlaybackWindow.__init__ reaches the expression. | self.canvas.bind |
| 65 | self.canvas.create_text( | Function or method call | Applies self.canvas.create_text to 24, 24. | Runs when PlaybackWindow.__init__ reaches the expression. | self.canvas.create_text |
| 66 | 24, 24, anchor='nw', text='Waiting for camera frames', fill='#e2e8f0', | Statement / continuation | Contributes 24, 24, anchor='nw', text='Waiting for camera frames', fill='#e2e8f0', to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 67 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | status = ttk.LabelFrame(root, text='Camera status', padding=10) | Assignment / annotation | Updates status from ttk.LabelFrame(root, text='Camera status', padding=10). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | status |
| 70 | status.grid(row=1, column=0, sticky='ew', padx=(12, 6), pady=(6, 12)) | Function or method call | Applies status.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | status.grid |
| 71 | ttk.Label(status, text=camera_topic).grid(row=0, column=0, sticky='w') | Function or method call | Applies ttk.Label(status, text=camera_topic).grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | ttk.Label(status, text=camera_topic).grid |
| 72 | self.status_text = tk.StringVar(value='Waiting for camera frames') | Assignment / annotation | Updates self.status_text from tk.StringVar(value='Waiting for camera frames'). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.status_text |
| 73 | ttk.Label(status, textvariable=self.status_text).grid( | Function or method call | Applies ttk.Label(status, textvariable=self.status_text).grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | ttk.Label(status, textvariable=self.status_text).grid |
| 74 | row=1, column=0, sticky='w', pady=(5, 0), | Statement / continuation | Contributes row=1, column=0, sticky='w', pady=(5, 0), to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 75 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | people = ttk.LabelFrame(root, text='Name people', padding=12) | Assignment / annotation | Updates people from ttk.LabelFrame(root, text='Name people', padding=12). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | people |
| 78 | people.grid(row=0, rowspan=2, column=1, sticky='nsew', padx=(6, 12), pady=12) | Function or method call | Applies people.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | people.grid |
| 79 | people.columnconfigure(0, weight=1) | Function or method call | Applies people.columnconfigure to 0. | Runs when PlaybackWindow.__init__ reaches the expression. | people.columnconfigure |
| 80 | people.columnconfigure(1, weight=1) | Function or method call | Applies people.columnconfigure to 1. | Runs when PlaybackWindow.__init__ reaches the expression. | people.columnconfigure |
| 81 | people.rowconfigure(1, weight=1) | Function or method call | Applies people.rowconfigure to 1. | Runs when PlaybackWindow.__init__ reaches the expression. | people.rowconfigure |
| 82 | ttk.Label(people, text='People').grid(row=0, column=0, columnspan=2, sticky='w') | Function or method call | Applies ttk.Label(people, text='People').grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | ttk.Label(people, text='People').grid |
| 83 | self.list = ttk.Treeview( | Assignment / annotation | Updates self.list from ttk.Treeview(people, columns=('person', 'photos'), show='headings', selectmode='browse', height=6). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.list |
| 84 | people, columns=('person', 'photos'), show='headings', selectmode='browse', height=6, | Statement / continuation | Contributes people, columns=('person', 'photos'), show='headings', selectmode='browse', height=6, to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | self.list.heading('person', text='Person') | Function or method call | Applies self.list.heading to 'person'. | Runs when PlaybackWindow.__init__ reaches the expression. | self.list.heading |
| 87 | self.list.heading('photos', text='Photos') | Function or method call | Applies self.list.heading to 'photos'. | Runs when PlaybackWindow.__init__ reaches the expression. | self.list.heading |
| 88 | self.list.column('person', width=200, minwidth=85) | Function or method call | Applies self.list.column to 'person'. | Runs when PlaybackWindow.__init__ reaches the expression. | self.list.column |
| 89 | self.list.column('photos', width=80, minwidth=50, anchor='center') | Function or method call | Applies self.list.column to 'photos'. | Runs when PlaybackWindow.__init__ reaches the expression. | self.list.column |
| 90 | self.list.grid(row=1, column=0, columnspan=2, sticky='nsew', pady=(5, 10)) | Function or method call | Applies self.list.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.list.grid |
| 91 | scrollbar = ttk.Scrollbar(people, orient='vertical', command=self.list.yview) | Assignment / annotation | Updates scrollbar from ttk.Scrollbar(people, orient='vertical', command=self.list.yview). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | scrollbar |
| 92 | scrollbar.grid(row=1, column=2, sticky='ns', pady=(5, 10)) | Function or method call | Applies scrollbar.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | scrollbar.grid |
| 93 | self.list.configure(yscrollcommand=scrollbar.set) | Function or method call | Applies self.list.configure to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.list.configure |
| 94 | self.list.bind('&lt;&lt;TreeviewSelect&gt;&gt;', self.select_person) | Function or method call | Applies self.list.bind to '&lt;&lt;TreeviewSelect&gt;&gt;', self.select_person. | Runs when PlaybackWindow.__init__ reaches the expression. | self.list.bind |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | reference_panel = ttk.LabelFrame(people, text='Reference photos', padding=8) | Assignment / annotation | Updates reference_panel from ttk.LabelFrame(people, text='Reference photos', padding=8). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | reference_panel |
| 97 | reference_panel.grid(row=2, column=0, columnspan=3, sticky='ew', pady=(0, 12)) | Function or method call | Applies reference_panel.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | reference_panel.grid |
| 98 | reference_panel.columnconfigure(0, weight=1) | Function or method call | Applies reference_panel.columnconfigure to 0. | Runs when PlaybackWindow.__init__ reaches the expression. | reference_panel.columnconfigure |
| 99 | self.photo_canvas = tk.Canvas( | Assignment / annotation | Updates self.photo_canvas from tk.Canvas(reference_panel, width=300, height=170, highlightthickness=0, background=style.lookup('TFrame', 'background')). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.photo_canvas |
| 100 | reference_panel, width=300, height=170, highlightthickness=0, | Statement / continuation | Contributes reference_panel, width=300, height=170, highlightthickness=0, to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 101 | background=style.lookup('TFrame', 'background'), | Function or method call | Applies style.lookup to 'TFrame', 'background'. | Runs when PlaybackWindow.__init__ reaches the expression. | style.lookup |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | self.photo_canvas.grid(row=0, column=0, sticky='ew') | Function or method call | Applies self.photo_canvas.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.photo_canvas.grid |
| 104 | photo_scroll = ttk.Scrollbar( | Assignment / annotation | Updates photo_scroll from ttk.Scrollbar(reference_panel, orient='vertical', command=self.photo_canvas.yview). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | photo_scroll |
| 105 | reference_panel, orient='vertical', command=self.photo_canvas.yview, | Statement / continuation | Contributes reference_panel, orient='vertical', command=self.photo_canvas.yview, to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 106 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | photo_scroll.grid(row=0, column=1, sticky='ns') | Function or method call | Applies photo_scroll.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | photo_scroll.grid |
| 108 | self.photo_canvas.configure(yscrollcommand=photo_scroll.set) | Function or method call | Applies self.photo_canvas.configure to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.photo_canvas.configure |
| 109 | self.photos = ttk.Frame(self.photo_canvas) | Assignment / annotation | Updates self.photos from ttk.Frame(self.photo_canvas). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.photos |
| 110 | self.photo_canvas.create_window((0, 0), window=self.photos, anchor='nw') | Function or method call | Applies self.photo_canvas.create_window to (0, 0). | Runs when PlaybackWindow.__init__ reaches the expression. | self.photo_canvas.create_window |
| 111 | self.photos.bind( | Function or method call | Applies self.photos.bind to '&lt;Configure&gt;', lambda _event: self.photo_canvas.configure(scrollregion=self.photo_canvas.bbox('all')). | Runs when PlaybackWindow.__init__ reaches the expression. | self.photos.bind |
| 112 | '&lt;Configure&gt;', | Statement / continuation | Contributes '&lt;Configure&gt;', to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 113 | lambda _event: self.photo_canvas.configure(scrollregion=self.photo_canvas.bbox('all')), | Function or method call | Applies self.photo_canvas.configure to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.photo_canvas.configure |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | self.name = tk.StringVar() | Assignment / annotation | Updates self.name from tk.StringVar(). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.name |
| 116 | self.name.trace_add('write', lambda *_args: self.update_buttons()) | Function or method call | Applies self.name.trace_add to 'write', lambda *_args: self.update_buttons(). | Runs when PlaybackWindow.__init__ reaches the expression. | self.name.trace_add |
| 117 | ttk.Label(people, text='Person’s name').grid(row=3, column=0, columnspan=2, sticky='w') | Function or method call | Applies ttk.Label(people, text='Person’s name').grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | ttk.Label(people, text='Person’s name').grid |
| 118 | self.name_entry = ttk.Entry(people, textvariable=self.name) | Assignment / annotation | Updates self.name_entry from ttk.Entry(people, textvariable=self.name). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.name_entry |
| 119 | self.name_entry.grid(row=4, column=0, columnspan=2, sticky='ew', pady=(5, 8)) | Function or method call | Applies self.name_entry.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.name_entry.grid |
| 120 | self.name_entry.bind('&lt;Return&gt;', lambda _event: self.request('save')) | Function or method call | Applies self.name_entry.bind to '&lt;Return&gt;', lambda _event: self.request('save'). | Runs when PlaybackWindow.__init__ reaches the expression. | self.name_entry.bind |
| 121 | self.save_button = ttk.Button( | Assignment / annotation | Updates self.save_button from ttk.Button(people, text='Save name', command=lambda: self.request('save')). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.save_button |
| 122 | people, text='Save name', command=lambda: self.request('save'), | Function or method call | Applies self.request to 'save'. | Runs when PlaybackWindow.__init__ reaches the expression. | self.request |
| 123 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | self.save_button.grid(row=5, column=0, sticky='ew', padx=(0, 4)) | Function or method call | Applies self.save_button.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.save_button.grid |
| 125 | self.discard_button = ttk.Button( | Assignment / annotation | Updates self.discard_button from ttk.Button(people, text='Discard', command=lambda: self.request('discard')). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.discard_button |
| 126 | people, text='Discard', command=lambda: self.request('discard'), | Function or method call | Applies self.request to 'discard'. | Runs when PlaybackWindow.__init__ reaches the expression. | self.request |
| 127 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | self.discard_button.grid(row=5, column=1, sticky='ew', padx=(4, 0)) | Function or method call | Applies self.discard_button.grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.discard_button.grid |
| 129 | self.feedback = tk.StringVar(value='Select a person to view photos or change their name.') | Assignment / annotation | Updates self.feedback from tk.StringVar(value='Select a person to view photos or change their name.'). | Evaluated in PlaybackWindow.__init__; state changes may affect later calls. | self.feedback |
| 130 | ttk.Label(people, textvariable=self.feedback, wraplength=320, justify='left').grid( | Function or method call | Applies ttk.Label(people, textvariable=self.feedback, wraplength=320, justify='left').grid to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | ttk.Label(people, textvariable=self.feedback, wraplength=320, justify='left').grid |
| 131 | row=6, column=0, columnspan=2, sticky='w', pady=(10, 0), | Statement / continuation | Contributes row=6, column=0, columnspan=2, sticky='w', pady=(10, 0), to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.__init__; effects depend on adjacent lines. | Enclosing construct |
| 132 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | self.show_selection() | Function or method call | Applies self.show_selection to the configured arguments. | Runs when PlaybackWindow.__init__ reaches the expression. | self.show_selection |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | def selection(self): | Function definition | Binds selection with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | selection |
| 136 | """Return the selected kind and person identifier, if any.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 137 | selected = self.list.selection() | Assignment / annotation | Updates selected from self.list.selection(). | Evaluated in PlaybackWindow.selection; state changes may affect later calls. | selected |
| 138 | return self.rows.get(selected[0]) if selected else None | Return | Exits with self.rows.get(selected[0]) if selected else None. | Control and any result return to the caller. | Caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | def select_person(self, _event=None): | Function definition | Binds select_person with arguments self, _event=None . | Defines the callable during module or class initialization; body runs on invocation. | select_person |
| 141 | """Prefill an enrolled person's name, preserving edits during frame updates.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 142 | selection = self.selection() | Assignment / annotation | Updates selection from self.selection(). | Evaluated in PlaybackWindow.select_person; state changes may affect later calls. | selection |
| 143 | if selection == self.current_selection: | Conditional | Checks selection == self.current_selection. | Only the matching branch executes in PlaybackWindow.select_person. | Branch body |
| 144 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 145 | self.current_selection = selection | Assignment / annotation | Updates self.current_selection from selection. | Evaluated in PlaybackWindow.select_person; state changes may affect later calls. | self.current_selection |
| 146 | known = selection is not None and selection[0] == 'saved' | Assignment / annotation | Updates known from selection is not None and selection[0] == 'saved'. | Evaluated in PlaybackWindow.select_person; state changes may affect later calls. | known |
| 147 | self.name.set(selection[1] if known else '') | Function or method call | Applies self.name.set to selection[1] if known else ''. | Runs when PlaybackWindow.select_person reaches the expression. | self.name.set |
| 148 | self.show_selection() | Function or method call | Applies self.show_selection to the configured arguments. | Runs when PlaybackWindow.select_person reaches the expression. | self.show_selection |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | def update_buttons(self): | Function definition | Binds update_buttons with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | update_buttons |
| 151 | """Offer enrollment for unknowns and renaming for saved people.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 152 | selection = self.selection() | Assignment / annotation | Updates selection from self.selection(). | Evaluated in PlaybackWindow.update_buttons; state changes may affect later calls. | selection |
| 153 | can_act = selection is not None and not self.waiting | Assignment / annotation | Updates can_act from selection is not None and (not self.waiting). | Evaluated in PlaybackWindow.update_buttons; state changes may affect later calls. | can_act |
| 154 | known = selection is not None and selection[0] == 'saved' | Assignment / annotation | Updates known from selection is not None and selection[0] == 'saved'. | Evaluated in PlaybackWindow.update_buttons; state changes may affect later calls. | known |
| 155 | entered = self.name.get().strip() | Assignment / annotation | Updates entered from self.name.get().strip(). | Evaluated in PlaybackWindow.update_buttons; state changes may affect later calls. | entered |
| 156 | can_save = can_act and entered and (not known or entered != selection[1]) | Assignment / annotation | Updates can_save from can_act and entered and (not known or entered != selection[1]). | Evaluated in PlaybackWindow.update_buttons; state changes may affect later calls. | can_save |
| 157 | self.save_button.configure( | Function or method call | Applies self.save_button.configure to the configured arguments. | Runs when PlaybackWindow.update_buttons reaches the expression. | self.save_button.configure |
| 158 | text='Rename' if known else 'Save name', state='normal' if can_save else 'disabled', | Statement / continuation | Contributes text='Rename' if known else 'Save name', state='normal' if can_save else 'disabled', to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.update_buttons; effects depend on adjacent lines. | Enclosing construct |
| 159 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | self.discard_button.configure(state='normal' if can_act and not known else 'disabled') | Function or method call | Applies self.discard_button.configure to the configured arguments. | Runs when PlaybackWindow.update_buttons reaches the expression. | self.discard_button.configure |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | def request(self, operation): | Function definition | Binds request with arguments self, operation . | Defines the callable during module or class initialization; body runs on invocation. | request |
| 163 | """Send the selected operator action to the ROS worker.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 164 | selected = self.selection() | Assignment / annotation | Updates selected from self.selection(). | Evaluated in PlaybackWindow.request; state changes may affect later calls. | selected |
| 165 | button = self.save_button if operation == 'save' else self.discard_button | Assignment / annotation | Updates button from self.save_button if operation == 'save' else self.discard_button. | Evaluated in PlaybackWindow.request; state changes may affect later calls. | button |
| 166 | if selected is None or str(button['state']) == 'disabled': | Conditional | Checks selected is None or str(button['state']) == 'disabled'. | Only the matching branch executes in PlaybackWindow.request. | Branch body |
| 167 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 168 | kind, person = selected | Assignment / annotation | Updates (kind, person) from selected. | Evaluated in PlaybackWindow.request; state changes may affect later calls. | (kind, person) |
| 169 | self.waiting = True | Assignment / annotation | Updates self.waiting from True. | Evaluated in PlaybackWindow.request; state changes may affect later calls. | self.waiting |
| 170 | self.commands.put(('rename' if kind == 'saved' else operation, person, self.name.get())) | Function or method call | Applies self.commands.put to ('rename' if kind == 'saved' else operation, person, self.name.get()). | Runs when PlaybackWindow.request reaches the expression. | self.commands.put |
| 171 | self.update_buttons() | Function or method call | Applies self.update_buttons to the configured arguments. | Runs when PlaybackWindow.request reaches the expression. | self.update_buttons |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | def show_selection(self): | Function definition | Binds show_selection with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | show_selection |
| 174 | """Populate the photo explorer for the selected person.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 175 | for widget in self.photos.winfo_children(): | Iteration | Binds widget for members of self.photos.winfo_children(). | Repeats the enclosed operations in PlaybackWindow.show_selection. | Loop body |
| 176 | widget.destroy() | Function or method call | Applies widget.destroy to the configured arguments. | Runs when PlaybackWindow.show_selection reaches the expression. | widget.destroy |
| 177 | self.previews.clear() | Function or method call | Applies self.previews.clear to the configured arguments. | Runs when PlaybackWindow.show_selection reaches the expression. | self.previews.clear |
| 178 | selected = self.selection() | Assignment / annotation | Updates selected from self.selection(). | Evaluated in PlaybackWindow.show_selection; state changes may affect later calls. | selected |
| 179 | message = 'Select a person to see their photos.' | Assignment / annotation | Updates message from 'Select a person to see their photos.'. | Evaluated in PlaybackWindow.show_selection; state changes may affect later calls. | message |
| 180 | if selected and selected[0] == 'saved': | Conditional | Checks selected and selected[0] == 'saved'. | Only the matching branch executes in PlaybackWindow.show_selection. | Branch body |
| 181 | message = 'No saved reference photos could be opened.' | Assignment / annotation | Updates message from 'No saved reference photos could be opened.'. | Evaluated in PlaybackWindow.show_selection; state changes may affect later calls. | message |
| 182 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.show_selection; effects depend on adjacent lines. | Enclosing construct |
| 183 | paths = reference_files(self.gallery / selected[1]) | Assignment / annotation | Updates paths from reference_files(self.gallery / selected[1]). | Evaluated in PlaybackWindow.show_selection; state changes may affect later calls. | paths |
| 184 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.show_selection; effects depend on adjacent lines. | Enclosing construct |
| 185 | paths = [] | Assignment / annotation | Updates paths from []. | Evaluated in PlaybackWindow.show_selection; state changes may affect later calls. | paths |
| 186 | for path in paths: | Iteration | Binds path for members of paths. | Repeats the enclosed operations in PlaybackWindow.show_selection. | Loop body |
| 187 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.show_selection; effects depend on adjacent lines. | Enclosing construct |
| 188 | with PillowImage.open(path) as image: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 189 | self.add_thumbnail(image) | Function or method call | Applies self.add_thumbnail to image. | Runs when PlaybackWindow.show_selection reaches the expression. | self.add_thumbnail |
| 190 | except (OSError, ValueError, PillowImage.DecompressionBombError): | Statement / continuation | Contributes except (OSError, ValueError, PillowImage.DecompressionBombError): to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.show_selection; effects depend on adjacent lines. | Enclosing construct |
| 191 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.show_selection; effects depend on adjacent lines. | Enclosing construct |
| 192 | elif selected: | Conditional | Checks selected. | Only the matching branch executes in PlaybackWindow.show_selection. | Branch body |
| 193 | message = 'Captured photos appear here.' | Assignment / annotation | Updates message from 'Captured photos appear here.'. | Evaluated in PlaybackWindow.show_selection; state changes may affect later calls. | message |
| 194 | for photo in self.groups.get(selected[1], ()): | Iteration | Binds photo for members of self.groups.get(selected[1], ()). | Repeats the enclosed operations in PlaybackWindow.show_selection. | Loop body |
| 195 | self.add_thumbnail(PillowImage.fromarray(cv2.cvtColor(photo, cv2.COLOR_BGR2RGB))) | Function or method call | Applies self.add_thumbnail to PillowImage.fromarray(cv2.cvtColor(photo, cv2.COLOR_BGR2RGB)). | Runs when PlaybackWindow.show_selection reaches the expression. | self.add_thumbnail |
| 196 | if not self.previews: | Conditional | Checks not self.previews. | Only the matching branch executes in PlaybackWindow.show_selection. | Branch body |
| 197 | ttk.Label(self.photos, text=message, wraplength=260).grid(row=0, column=0) | Function or method call | Applies ttk.Label(self.photos, text=message, wraplength=260).grid to the configured arguments. | Runs when PlaybackWindow.show_selection reaches the expression. | ttk.Label(self.photos, text=message, wraplength=260).grid |
| 198 | self.photo_canvas.yview_moveto(0) | Function or method call | Applies self.photo_canvas.yview_moveto to 0. | Runs when PlaybackWindow.show_selection reaches the expression. | self.photo_canvas.yview_moveto |
| 199 | self.update_buttons() | Function or method call | Applies self.update_buttons to the configured arguments. | Runs when PlaybackWindow.show_selection reaches the expression. | self.update_buttons |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | def add_thumbnail(self, image): | Function definition | Binds add_thumbnail with arguments self, image . | Defines the callable during module or class initialization; body runs on invocation. | add_thumbnail |
| 202 | """Add a scaled thumbnail and keep it alive while its widget is displayed.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 203 | image.thumbnail((88, 75)) | Function or method call | Applies image.thumbnail to (88, 75). | Runs when PlaybackWindow.add_thumbnail reaches the expression. | image.thumbnail |
| 204 | picture = ImageTk.PhotoImage(image) | Assignment / annotation | Updates picture from ImageTk.PhotoImage(image). | Evaluated in PlaybackWindow.add_thumbnail; state changes may affect later calls. | picture |
| 205 | index = len(self.previews) | Assignment / annotation | Updates index from len(self.previews). | Evaluated in PlaybackWindow.add_thumbnail; state changes may affect later calls. | index |
| 206 | self.previews.append(picture) | Function or method call | Applies self.previews.append to picture. | Runs when PlaybackWindow.add_thumbnail reaches the expression. | self.previews.append |
| 207 | ttk.Label(self.photos, image=picture).grid( | Function or method call | Applies ttk.Label(self.photos, image=picture).grid to the configured arguments. | Runs when PlaybackWindow.add_thumbnail reaches the expression. | ttk.Label(self.photos, image=picture).grid |
| 208 | row=index // 3, column=index % 3, padx=4, pady=4, | Statement / continuation | Contributes row=index // 3, column=index % 3, padx=4, pady=4, to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.add_thumbnail; effects depend on adjacent lines. | Enclosing construct |
| 209 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | def update_people(self, groups, saved_people): | Function definition | Binds update_people with arguments self, groups, saved_people . | Defines the callable during module or class initialization; body runs on invocation. | update_people |
| 212 | """Refresh both saved identities and unknown groups without losing edits.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 213 | selected = self.selection() | Assignment / annotation | Updates selected from self.selection(). | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | selected |
| 214 | unknown_id = selected[1] if selected and selected[0] == 'unknown' else None | Assignment / annotation | Updates unknown_id from selected[1] if selected and selected[0] == 'unknown' else None. | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | unknown_id |
| 215 | old = self.groups.get(unknown_id, ()) | Assignment / annotation | Updates old from self.groups.get(unknown_id, ()). | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | old |
| 216 | self.groups = groups | Assignment / annotation | Updates self.groups from groups. | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | self.groups |
| 217 | self.saved_people = saved_people | Assignment / annotation | Updates self.saved_people from saved_people. | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | self.saved_people |
| 218 | rows = {} | Assignment / annotation | Updates rows from {}. | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | rows |
| 219 | for name, count in sorted(saved_people.items(), key=lambda item: item[0].casefold()): | Iteration | Binds (name, count) for members of sorted(saved_people.items(), key=lambda item: item[0].casefold()). | Repeats the enclosed operations in PlaybackWindow.update_people. | Loop body |
| 220 | rows[f'saved:{name}'] = (('saved', name), (name, count)) | Assignment / annotation | Updates rows[f'saved:{name}'] from (('saved', name), (name, count)). | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | rows[f'saved:{name}'] |
| 221 | for person_id, photos in groups.items(): | Iteration | Binds (person_id, photos) for members of groups.items(). | Repeats the enclosed operations in PlaybackWindow.update_people. | Loop body |
| 222 | rows[f'unknown:{person_id}'] = ( | Assignment / annotation | Updates rows[f'unknown:{person_id}'] from (('unknown', person_id), (f'Unknown {person_id}', len(photos))). | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | rows[f'unknown:{person_id}'] |
| 223 | ('unknown', person_id), (f'Unknown {person_id}', len(photos)), | Function or method call | Applies len to photos. | Runs when PlaybackWindow.update_people reaches the expression. | len |
| 224 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | self.rows = {key: person for key, (person, _) in rows.items()} | Assignment / annotation | Updates self.rows from {key: person for key, (person, _) in rows.items()}. | Evaluated in PlaybackWindow.update_people; state changes may affect later calls. | self.rows |
| 226 | for row in self.list.get_children(): | Iteration | Binds row for members of self.list.get_children(). | Repeats the enclosed operations in PlaybackWindow.update_people. | Loop body |
| 227 | if row not in rows: | Conditional | Checks row not in rows. | Only the matching branch executes in PlaybackWindow.update_people. | Branch body |
| 228 | self.list.delete(row) | Function or method call | Applies self.list.delete to row. | Runs when PlaybackWindow.update_people reaches the expression. | self.list.delete |
| 229 | for position, (key, (_, values)) in enumerate(rows.items()): | Iteration | Binds (position, (key, (_, values))) for members of enumerate(rows.items()). | Repeats the enclosed operations in PlaybackWindow.update_people. | Loop body |
| 230 | if self.list.exists(key): | Conditional | Checks self.list.exists(key). | Only the matching branch executes in PlaybackWindow.update_people. | Branch body |
| 231 | self.list.item(key, values=values) | Function or method call | Applies self.list.item to key. | Runs when PlaybackWindow.update_people reaches the expression. | self.list.item |
| 232 | if self.list.index(key) != position: | Conditional | Checks self.list.index(key) != position. | Only the matching branch executes in PlaybackWindow.update_people. | Branch body |
| 233 | self.list.move(key, '', position) | Function or method call | Applies self.list.move to key, '', position. | Runs when PlaybackWindow.update_people reaches the expression. | self.list.move |
| 234 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.update_people; effects depend on adjacent lines. | Enclosing construct |
| 235 | self.list.insert('', position, iid=key, values=values) | Function or method call | Applies self.list.insert to '', position. | Runs when PlaybackWindow.update_people reaches the expression. | self.list.insert |
| 236 | if self.selection() != self.current_selection: | Conditional | Checks self.selection() != self.current_selection. | Only the matching branch executes in PlaybackWindow.update_people. | Branch body |
| 237 | self.select_person() | Function or method call | Applies self.select_person to the configured arguments. | Runs when PlaybackWindow.update_people reaches the expression. | self.select_person |
| 238 | elif len(old) != len(groups.get(unknown_id, ())): | Conditional | Checks len(old) != len(groups.get(unknown_id, ())). | Only the matching branch executes in PlaybackWindow.update_people. | Branch body |
| 239 | self.show_selection() | Function or method call | Applies self.show_selection to the configured arguments. | Runs when PlaybackWindow.update_people reaches the expression. | self.show_selection |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | def update_frame(self, frame, arrived, fps): | Function definition | Binds update_frame with arguments self, frame, arrived, fps . | Defines the callable during module or class initialization; body runs on invocation. | update_frame |
| 242 | """Keep the latest frame and draw its bounding boxes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 243 | self.frame, self.last_frame_at, self.rate = frame, arrived, fps | Assignment / annotation | Updates (self.frame, self.last_frame_at, self.rate) from (frame, arrived, fps). | Evaluated in PlaybackWindow.update_frame; state changes may affect later calls. | (self.frame, self.last_frame_at, self.rate) |
| 244 | self.draw() | Function or method call | Applies self.draw to the configured arguments. | Runs when PlaybackWindow.update_frame reaches the expression. | self.draw |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | def draw(self): | Function definition | Binds draw with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | draw |
| 247 | """Render a letterboxed camera frame and position labels on its face boxes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 248 | if self.frame is None: | Conditional | Checks self.frame is None. | Only the matching branch executes in PlaybackWindow.draw. | Branch body |
| 249 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 250 | image, detections = self.frame | Assignment / annotation | Updates (image, detections) from self.frame. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | (image, detections) |
| 251 | height, width = image.shape[:2] | Assignment / annotation | Updates (height, width) from image.shape[:2]. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | (height, width) |
| 252 | canvas_width = max(1, self.canvas.winfo_width()) | Assignment / annotation | Updates canvas_width from max(1, self.canvas.winfo_width()). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | canvas_width |
| 253 | canvas_height = max(1, self.canvas.winfo_height()) | Assignment / annotation | Updates canvas_height from max(1, self.canvas.winfo_height()). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | canvas_height |
| 254 | scale = min(canvas_width / width, canvas_height / height) | Assignment / annotation | Updates scale from min(canvas_width / width, canvas_height / height). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | scale |
| 255 | resized = cv2.resize(image, (max(1, round(width * scale)), max(1, round(height * scale)))) | Assignment / annotation | Updates resized from cv2.resize(image, (max(1, round(width * scale)), max(1, round(height * scale)))). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | resized |
| 256 | x_offset = (canvas_width - resized.shape[1]) / 2 | Assignment / annotation | Updates x_offset from (canvas_width - resized.shape[1]) / 2. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | x_offset |
| 257 | y_offset = (canvas_height - resized.shape[0]) / 2 | Assignment / annotation | Updates y_offset from (canvas_height - resized.shape[0]) / 2. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | y_offset |
| 258 | display_image = PillowImage.fromarray(cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)) | Assignment / annotation | Updates display_image from PillowImage.fromarray(cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | display_image |
| 259 | self.photo = ImageTk.PhotoImage(display_image) | Assignment / annotation | Updates self.photo from ImageTk.PhotoImage(display_image). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | self.photo |
| 260 | self.canvas.delete('all') | Function or method call | Applies self.canvas.delete to 'all'. | Runs when PlaybackWindow.draw reaches the expression. | self.canvas.delete |
| 261 | self.canvas.create_image(x_offset, y_offset, anchor='nw', image=self.photo) | Function or method call | Applies self.canvas.create_image to x_offset, y_offset. | Runs when PlaybackWindow.draw reaches the expression. | self.canvas.create_image |
| 262 | overlays = [] | Assignment / annotation | Updates overlays from []. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | overlays |
| 263 | show_expression = self.show_expression.get() | Assignment / annotation | Updates show_expression from self.show_expression.get(). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | show_expression |
| 264 | for face in detections: | Iteration | Binds face for members of detections. | Repeats the enclosed operations in PlaybackWindow.draw. | Loop body |
| 265 | box = face['bbox'] | Assignment / annotation | Updates box from face['bbox']. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | box |
| 266 | x1, x2 = (x_offset + box[key] * scale for key in ('x1', 'x2')) | Assignment / annotation | Updates (x1, x2) from (x_offset + box[key] * scale for key in ('x1', 'x2')). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | (x1, x2) |
| 267 | y1, y2 = (y_offset + box[key] * scale for key in ('y1', 'y2')) | Assignment / annotation | Updates (y1, y2) from (y_offset + box[key] * scale for key in ('y1', 'y2')). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | (y1, y2) |
| 268 | name, person_id = face['name'], face.get('unknown_id') | Assignment / annotation | Updates (name, person_id) from (face['name'], face.get('unknown_id')). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | (name, person_id) |
| 269 | if name is None: | Conditional | Checks name is None. | Only the matching branch executes in PlaybackWindow.draw. | Branch body |
| 270 | label = f'Unknown {person_id}' if person_id else 'Unknown' | Assignment / annotation | Updates label from f'Unknown {person_id}' if person_id else 'Unknown'. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | label |
| 271 | text = f"{label}  ·  Face {face['score']:.2f}" | Assignment / annotation | Updates text from f'{label} · Face {face['score']:.2f}'. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | text |
| 272 | color = '#ffd166' | Assignment / annotation | Updates color from '#ffd166'. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | color |
| 273 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw; effects depend on adjacent lines. | Enclosing construct |
| 274 | text = f"{name}  ·  Match {face['similarity']:.2f}" | Assignment / annotation | Updates text from f'{name} · Match {face['similarity']:.2f}'. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | text |
| 275 | color = '#75e4a5' | Assignment / annotation | Updates color from '#75e4a5'. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | color |
| 276 | if show_expression: | Conditional | Checks show_expression. | Only the matching branch executes in PlaybackWindow.draw. | Branch body |
| 277 | expression = face.get('expression') | Assignment / annotation | Updates expression from face.get('expression'). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | expression |
| 278 | text = (f"{expression['label'].capitalize()}  ·  {expression['score']:.1f}/100" | Assignment / annotation | Updates text from f'{expression['label'].capitalize()} · {expression['score']:.1f}/100' if expression else 'Expression unavailable'. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | text |
| 279 | if expression else 'Expression unavailable') | Statement / continuation | Contributes if expression else 'Expression unavailable') to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw; effects depend on adjacent lines. | Enclosing construct |
| 280 | bounds = (x1, y1, x2, y2) | Assignment / annotation | Updates bounds from (x1, y1, x2, y2). | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | bounds |
| 281 | self.canvas.create_rectangle(*bounds, outline=color, width=2, tags='face_box') | Function or method call | Applies self.canvas.create_rectangle to *bounds. | Runs when PlaybackWindow.draw reaches the expression. | self.canvas.create_rectangle |
| 282 | overlays.append((bounds, text, color)) | Function or method call | Applies overlays.append to (bounds, text, color). | Runs when PlaybackWindow.draw reaches the expression. | overlays.append |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | # Draw badges after all boxes so a second face's outline cannot cross a name. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 285 | faces = [bounds for bounds, _, _ in overlays] | Assignment / annotation | Updates faces from [bounds for bounds, _, _ in overlays]. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | faces |
| 286 | badges = [] | Assignment / annotation | Updates badges from []. | Evaluated in PlaybackWindow.draw; state changes may affect later calls. | badges |
| 287 | for bounds, text, color in overlays: | Iteration | Binds (bounds, text, color) for members of overlays. | Repeats the enclosed operations in PlaybackWindow.draw. | Loop body |
| 288 | badges.append(self.draw_badge(bounds, text, color, faces, badges)) | Function or method call | Applies badges.append to self.draw_badge(bounds, text, color, faces, badges). | Runs when PlaybackWindow.draw reaches the expression. | badges.append |
| 289 | self.canvas.tag_raise('face_badge') | Function or method call | Applies self.canvas.tag_raise to 'face_badge'. | Runs when PlaybackWindow.draw reaches the expression. | self.canvas.tag_raise |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | def draw_badge(self, bounds, text, color, faces, badges): | Function definition | Binds draw_badge with arguments self, bounds, text, color, faces, badges . | Defines the callable during module or class initialization; body runs on invocation. | draw_badge |
| 292 | """Place a name beside its detection while avoiding other names and faces.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 293 | margin, gap = 4, 5 | Assignment / annotation | Updates (margin, gap) from (4, 5). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | (margin, gap) |
| 294 | width, height = self.canvas.winfo_width(), self.canvas.winfo_height() | Assignment / annotation | Updates (width, height) from (self.canvas.winfo_width(), self.canvas.winfo_height()). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | (width, height) |
| 295 | caption = self.canvas.create_text( | Assignment / annotation | Updates caption from self.canvas.create_text(0, 0, anchor='nw', text=text, fill='#111923', font=('TkDefaultFont', 11, 'bold'), width=max(1, width - 4 * margin), tags='face_caption'). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | caption |
| 296 | 0, 0, anchor='nw', text=text, fill='#111923', | Statement / continuation | Contributes 0, 0, anchor='nw', text=text, fill='#111923', to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw_badge; effects depend on adjacent lines. | Enclosing construct |
| 297 | font=('TkDefaultFont', 11, 'bold'), width=max(1, width - 4 * margin), | Function or method call | Applies max to 1, width - 4 * margin. | Runs when PlaybackWindow.draw_badge reaches the expression. | max |
| 298 | tags='face_caption', | Statement / continuation | Contributes tags='face_caption', to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw_badge; effects depend on adjacent lines. | Enclosing construct |
| 299 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | left, top, right, bottom = self.canvas.bbox(caption) | Assignment / annotation | Updates (left, top, right, bottom) from self.canvas.bbox(caption). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | (left, top, right, bottom) |
| 301 | badge_width, badge_height = right - left + 8, bottom - top + 4 | Assignment / annotation | Updates (badge_width, badge_height) from (right - left + 8, bottom - top + 4). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | (badge_width, badge_height) |
| 302 | x1, y1, x2, y2 = bounds | Assignment / annotation | Updates (x1, y1, x2, y2) from bounds. | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | (x1, y1, x2, y2) |
| 303 | nearby = [ | Assignment / annotation | Updates nearby from [(x1, y1 - gap - badge_height), (x1, y2 + gap), (x1 - gap - badge_width, y1), (x2 + gap, y1)]. | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | nearby |
| 304 | (x1, y1 - gap - badge_height), (x1, y2 + gap), | Statement / continuation | Contributes (x1, y1 - gap - badge_height), (x1, y2 + gap), to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw_badge; effects depend on adjacent lines. | Enclosing construct |
| 305 | (x1 - gap - badge_width, y1), (x2 + gap, y1), | Statement / continuation | Contributes (x1 - gap - badge_width, y1), (x2 + gap, y1), to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw_badge; effects depend on adjacent lines. | Enclosing construct |
| 306 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | for _, other_top, _, other_bottom in badges: | Iteration | Binds (_, other_top, _, other_bottom) for members of badges. | Repeats the enclosed operations in PlaybackWindow.draw_badge. | Loop body |
| 308 | nearby.extend(((x1, other_top - badge_height - gap), (x1, other_bottom + gap))) | Function or method call | Applies nearby.extend to ((x1, other_top - badge_height - gap), (x1, other_bottom + gap)). | Runs when PlaybackWindow.draw_badge reaches the expression. | nearby.extend |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | def candidate(x, y): | Function definition | Binds candidate with arguments x, y . | Defines the callable during module or class initialization; body runs on invocation. | candidate |
| 311 | x = max(margin, min(x, width - badge_width - margin)) | Assignment / annotation | Updates x from max(margin, min(x, width - badge_width - margin)). | Evaluated in PlaybackWindow.draw_badge.candidate; state changes may affect later calls. | x |
| 312 | y = max(margin, min(y, height - badge_height - margin)) | Assignment / annotation | Updates y from max(margin, min(y, height - badge_height - margin)). | Evaluated in PlaybackWindow.draw_badge.candidate; state changes may affect later calls. | y |
| 313 | return x, y, x + badge_width, y + badge_height | Return | Exits with (x, y, x + badge_width, y + badge_height). | Control and any result return to the caller. | Caller |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | def obscured_area(label, others): | Function definition | Binds obscured_area with arguments label, others . | Defines the callable during module or class initialization; body runs on invocation. | obscured_area |
| 316 | x, y, right, bottom = label | Assignment / annotation | Updates (x, y, right, bottom) from label. | Evaluated in PlaybackWindow.draw_badge.obscured_area; state changes may affect later calls. | (x, y, right, bottom) |
| 317 | return sum( | Return | Exits with sum((max(0, min(right, other_right) - max(x, other_left)) * max(0, min(bottom, other_bottom) - max(y, other_top)) for other_left, other_top, oth…. | Control and any result return to the caller. | Caller |
| 318 | max(0, min(right, other_right) - max(x, other_left)) | Function or method call | Applies max to 0, min(right, other_right) - max(x, other_left). | Runs when PlaybackWindow.draw_badge.obscured_area reaches the expression. | max |
| 319 | * max(0, min(bottom, other_bottom) - max(y, other_top)) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 320 | for other_left, other_top, other_right, other_bottom in others | Statement / continuation | Contributes for other_left, other_top, other_right, other_bottom in others to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw_badge.obscured_area; effects depend on adjacent lines. | Enclosing construct |
| 321 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | badge = min( | Assignment / annotation | Updates badge from min((candidate(x, y) for x, y in nearby), key=lambda label: (obscured_area(label, badges), obscured_area(label, faces))). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | badge |
| 324 | (candidate(x, y) for x, y in nearby), | Function or method call | Applies candidate to x, y. | Runs when PlaybackWindow.draw_badge reaches the expression. | candidate |
| 325 | key=lambda label: (obscured_area(label, badges), obscured_area(label, faces)), | Function or method call | Applies obscured_area to label, badges. | Runs when PlaybackWindow.draw_badge reaches the expression. | obscured_area |
| 326 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 | x, y, right, bottom = badge | Assignment / annotation | Updates (x, y, right, bottom) from badge. | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | (x, y, right, bottom) |
| 328 | box_x, box_y = (x1 + x2) / 2, (y1 + y2) / 2 | Assignment / annotation | Updates (box_x, box_y) from ((x1 + x2) / 2, (y1 + y2) / 2). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | (box_x, box_y) |
| 329 | anchor_x = min(max(box_x, x), right) | Assignment / annotation | Updates anchor_x from min(max(box_x, x), right). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | anchor_x |
| 330 | anchor_y = min(max(box_y, y), bottom) | Assignment / annotation | Updates anchor_y from min(max(box_y, y), bottom). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | anchor_y |
| 331 | self.canvas.create_line( | Function or method call | Applies self.canvas.create_line to anchor_x, anchor_y, min(max(anchor_x, x1), x2), min(max(anchor_y, y1), y2). | Runs when PlaybackWindow.draw_badge reaches the expression. | self.canvas.create_line |
| 332 | anchor_x, anchor_y, min(max(anchor_x, x1), x2), min(max(anchor_y, y1), y2), | Function or method call | Applies min to max(anchor_x, x1), x2. | Runs when PlaybackWindow.draw_badge reaches the expression. | min |
| 333 | fill=color, width=2, | Statement / continuation | Contributes fill=color, width=2, to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw_badge; effects depend on adjacent lines. | Enclosing construct |
| 334 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 335 | self.canvas.move(caption, x + 4 - left, y + 2 - top) | Function or method call | Applies self.canvas.move to caption, x + 4 - left, y + 2 - top. | Runs when PlaybackWindow.draw_badge reaches the expression. | self.canvas.move |
| 336 | background = self.canvas.create_rectangle( | Assignment / annotation | Updates background from self.canvas.create_rectangle(*badge, fill=color, outline='', tags='face_badge'). | Evaluated in PlaybackWindow.draw_badge; state changes may affect later calls. | background |
| 337 | *badge, fill=color, outline='', tags='face_badge', | Statement / continuation | Contributes *badge, fill=color, outline='', tags='face_badge', to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.draw_badge; effects depend on adjacent lines. | Enclosing construct |
| 338 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 | self.canvas.tag_lower(background, caption) | Function or method call | Applies self.canvas.tag_lower to background, caption. | Runs when PlaybackWindow.draw_badge reaches the expression. | self.canvas.tag_lower |
| 340 | self.canvas.addtag_withtag('face_badge', caption) | Function or method call | Applies self.canvas.addtag_withtag to 'face_badge', caption. | Runs when PlaybackWindow.draw_badge reaches the expression. | self.canvas.addtag_withtag |
| 341 | return badge | Return | Exits with badge. | Control and any result return to the caller. | Caller |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | def update_status(self): | Function definition | Binds update_status with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | update_status |
| 344 | """Show feed freshness and counts even during camera outages.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 345 | if self.frame is None: | Conditional | Checks self.frame is None. | Only the matching branch executes in PlaybackWindow.update_status. | Branch body |
| 346 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 347 | image, faces = self.frame | Assignment / annotation | Updates (image, faces) from self.frame. | Evaluated in PlaybackWindow.update_status; state changes may affect later calls. | (image, faces) |
| 348 | stale = time.monotonic() - self.last_frame_at &gt; 2.0 | Assignment / annotation | Updates stale from time.monotonic() - self.last_frame_at &gt; 2.0. | Evaluated in PlaybackWindow.update_status; state changes may affect later calls. | stale |
| 349 | feed = 'Camera stalled' if stale else f'Live · {self.rate:.1f} processed FPS' | Assignment / annotation | Updates feed from 'Camera stalled' if stale else f'Live · {self.rate:.1f} processed FPS'. | Evaluated in PlaybackWindow.update_status; state changes may affect later calls. | feed |
| 350 | height, width = image.shape[:2] | Assignment / annotation | Updates (height, width) from image.shape[:2]. | Evaluated in PlaybackWindow.update_status; state changes may affect later calls. | (height, width) |
| 351 | identities, samples = self.identity_counts | Assignment / annotation | Updates (identities, samples) from self.identity_counts. | Evaluated in PlaybackWindow.update_status; state changes may affect later calls. | (identities, samples) |
| 352 | self.status_text.set( | Function or method call | Applies self.status_text.set to f'{feed} · {width} × {height}\\n{len(faces)} faces · {identities} enrolled people · {samples} saved photos'. | Runs when PlaybackWindow.update_status reaches the expression. | self.status_text.set |
| 353 | f'{feed} · {width} × {height}\\n' | Statement / continuation | Contributes f'{feed} · {width} × {height}\\n' to the surrounding expression, declaration or configuration. | Interpreted in PlaybackWindow.update_status; effects depend on adjacent lines. | Enclosing construct |
| 354 | f'{len(faces)} faces · {identities} enrolled people · {samples} saved photos', | Function or method call | Applies len to faces. | Runs when PlaybackWindow.update_status reaches the expression. | len |
| 355 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | def run_playback(node): | Function definition | Binds run_playback with arguments node . | Defines the callable during module or class initialization; body runs on invocation. | run_playback |
| 359 | """Run Tk on the main thread and serialize ROS and gallery writes on a worker.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 360 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in run_playback; effects depend on adjacent lines. | Enclosing construct |
| 361 | root = tk.Tk() | Assignment / annotation | Updates root from tk.Tk(). | Evaluated in run_playback; state changes may affect later calls. | root |
| 362 | except tk.TclError as error: | Statement / continuation | Contributes except tk.TclError as error: to the surrounding expression, declaration or configuration. | Interpreted in run_playback; effects depend on adjacent lines. | Enclosing construct |
| 363 | raise RuntimeError(f'Could not open the camera playback window: {error}') from error | Exception | Raises RuntimeError(f'Could not open the camera playback window: {error}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 365 | commands, notices = Queue(), Queue() | Assignment / annotation | Updates (commands, notices) from (Queue(), Queue()). | Evaluated in run_playback; state changes may affect later calls. | (commands, notices) |
| 366 | window = PlaybackWindow( | Assignment / annotation | Updates window from PlaybackWindow(root, node.camera_topic, commands, node.enrollment.gallery, node.expression is not None). | Evaluated in run_playback; state changes may affect later calls. | window |
| 367 | root, node.camera_topic, commands, node.enrollment.gallery, node.expression is not None, | Statement / continuation | Contributes root, node.camera_topic, commands, node.enrollment.gallery, node.expression is not None, to the surrounding expression, declaration or configuration. | Interpreted in run_playback; effects depend on adjacent lines. | Enclosing construct |
| 368 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 369 | quit_requested, lock = Event(), Lock() | Assignment / annotation | Updates (quit_requested, lock) from (Event(), Lock()). | Evaluated in run_playback; state changes may affect later calls. | (quit_requested, lock) |
| 370 | latest = None | Assignment / annotation | Updates latest from None. | Evaluated in run_playback; state changes may affect later calls. | latest |
| 371 | group_state = (node.enrollment.snapshot(), Counter(node.names)) | Assignment / annotation | Updates group_state from (node.enrollment.snapshot(), Counter(node.names)). | Evaluated in run_playback; state changes may affect later calls. | group_state |
| 372 | executor = SingleThreadedExecutor(context=node.context) | Assignment / annotation | Updates executor from SingleThreadedExecutor(context=node.context). | Evaluated in run_playback; state changes may affect later calls. | executor |
| 373 | executor.add_node(node) | API call | Invokes executor.add_node with the resolved arguments. | node. Runs in run_playback. | executor.add_node |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | def run_ros(): | Function definition | Binds run_ros with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | run_ros |
| 376 | nonlocal latest, group_state | Statement / continuation | Contributes nonlocal latest, group_state to the surrounding expression, declaration or configuration. | Interpreted in run_playback.run_ros; effects depend on adjacent lines. | Enclosing construct |
| 377 | last_frame = None | Assignment / annotation | Updates last_frame from None. | Evaluated in run_playback.run_ros; state changes may affect later calls. | last_frame |
| 378 | frame_times = deque(maxlen=20) | Assignment / annotation | Updates frame_times from deque(maxlen=20). | Evaluated in run_playback.run_ros; state changes may affect later calls. | frame_times |
| 379 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.run_ros; effects depend on adjacent lines. | Enclosing construct |
| 380 | while not quit_requested.is_set() and node.context.ok(): | Conditional loop | Repeats while not quit_requested.is_set() and node.context.ok() is true. | Runs until the guard changes or control exits. | Loop body |
| 381 | executor.spin_once(timeout_sec=0.05) | API call | Invokes executor.spin_once with the resolved arguments. | timeout_sec=0.05. Runs in run_playback.run_ros. | executor.spin_once |
| 382 | if not commands.empty(): | Conditional | Checks not commands.empty(). | Only the matching branch executes in run_playback.run_ros. | Branch body |
| 383 | operation, selected, name = commands.get_nowait() | Assignment / annotation | Updates (operation, selected, name) from commands.get_nowait(). | Evaluated in run_playback.run_ros; state changes may affect later calls. | (operation, selected, name) |
| 384 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.run_ros; effects depend on adjacent lines. | Enclosing construct |
| 385 | if operation == 'save': | Conditional | Checks operation == 'save'. | Only the matching branch executes in run_playback.run_ros. | Branch body |
| 386 | name, count = node.enroll(selected, name) | Assignment / annotation | Updates (name, count) from node.enroll(selected, name). | Evaluated in run_playback.run_ros; state changes may affect later calls. | (name, count) |
| 387 | notices.put(f'Saved {count} reference photo(s) for {name}.') | Function or method call | Applies notices.put to f'Saved {count} reference photo(s) for {name}.'. | Runs when run_playback.run_ros reaches the expression. | notices.put |
| 388 | elif operation == 'rename': | Conditional | Checks operation == 'rename'. | Only the matching branch executes in run_playback.run_ros. | Branch body |
| 389 | name = node.rename_identity(selected, name) | Assignment / annotation | Updates name from node.rename_identity(selected, name). | Evaluated in run_playback.run_ros; state changes may affect later calls. | name |
| 390 | notices.put(f'Renamed {selected} to {name}.') | Function or method call | Applies notices.put to f'Renamed {selected} to {name}.'. | Runs when run_playback.run_ros reaches the expression. | notices.put |
| 391 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.run_ros; effects depend on adjacent lines. | Enclosing construct |
| 392 | node.enrollment.pending.pop(selected, None) | Function or method call | Applies node.enrollment.pending.pop to selected, None. | Runs when run_playback.run_ros reaches the expression. | node.enrollment.pending.pop |
| 393 | notices.put('Discarded captured photos.') | Function or method call | Applies notices.put to 'Discarded captured photos.'. | Runs when run_playback.run_ros reaches the expression. | notices.put |
| 394 | except (OSError, ValueError, cv2.error) as error: | Statement / continuation | Contributes except (OSError, ValueError, cv2.error) as error: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.run_ros; effects depend on adjacent lines. | Enclosing construct |
| 395 | notices.put(str(error)) | Function or method call | Applies notices.put to str(error). | Runs when run_playback.run_ros reaches the expression. | notices.put |
| 396 | with lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 397 | group_state = (node.enrollment.snapshot(), Counter(node.names)) | Assignment / annotation | Updates group_state from (node.enrollment.snapshot(), Counter(node.names)). | Evaluated in run_playback.run_ros; state changes may affect later calls. | group_state |
| 398 | frame = node.preview_frame | Assignment / annotation | Updates frame from node.preview_frame. | Evaluated in run_playback.run_ros; state changes may affect later calls. | frame |
| 399 | if frame is not None and frame is not last_frame: | Conditional | Checks frame is not None and frame is not last_frame. | Only the matching branch executes in run_playback.run_ros. | Branch body |
| 400 | last_frame = frame | Assignment / annotation | Updates last_frame from frame. | Evaluated in run_playback.run_ros; state changes may affect later calls. | last_frame |
| 401 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in run_playback.run_ros; state changes may affect later calls. | now |
| 402 | frame_times.append(now) | Function or method call | Applies frame_times.append to now. | Runs when run_playback.run_ros reaches the expression. | frame_times.append |
| 403 | fps = (len(frame_times) - 1) / max(0.001, now - frame_times[0]) | Assignment / annotation | Updates fps from (len(frame_times) - 1) / max(0.001, now - frame_times[0]). | Evaluated in run_playback.run_ros; state changes may affect later calls. | fps |
| 404 | groups = node.enrollment.snapshot() | Assignment / annotation | Updates groups from node.enrollment.snapshot(). | Evaluated in run_playback.run_ros; state changes may affect later calls. | groups |
| 405 | with lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 406 | latest = (frame, now, fps) | Assignment / annotation | Updates latest from (frame, now, fps). | Evaluated in run_playback.run_ros; state changes may affect later calls. | latest |
| 407 | previous = group_state[0] | Assignment / annotation | Updates previous from group_state[0]. | Evaluated in run_playback.run_ros; state changes may affect later calls. | previous |
| 408 | if groups.keys() != previous.keys() or any( | Conditional | Checks groups.keys() != previous.keys() or any((len(photos) != len(previous[key]) for key, photos in groups.items())). | Only the matching branch executes in run_playback.run_ros. | Branch body |
| 409 | len(photos) != len(previous[key]) for key, photos in groups.items() | Function or method call | Applies len to photos. | Runs when run_playback.run_ros reaches the expression. | len |
| 410 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in run_playback.run_ros; effects depend on adjacent lines. | Enclosing construct |
| 411 | group_state = (groups, group_state[1]) | Assignment / annotation | Updates group_state from (groups, group_state[1]). | Evaluated in run_playback.run_ros; state changes may affect later calls. | group_state |
| 412 | except ExternalShutdownException: | Statement / continuation | Contributes except ExternalShutdownException: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.run_ros; effects depend on adjacent lines. | Enclosing construct |
| 413 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 414 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.run_ros; effects depend on adjacent lines. | Enclosing construct |
| 415 | quit_requested.set() | Function or method call | Applies quit_requested.set to the configured arguments. | Runs when run_playback.run_ros reaches the expression. | quit_requested.set |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | displayed = None | Assignment / annotation | Updates displayed from None. | Evaluated in run_playback; state changes may affect later calls. | displayed |
| 418 | displayed_people = None | Assignment / annotation | Updates displayed_people from None. | Evaluated in run_playback; state changes may affect later calls. | displayed_people |
| 419 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 420 | def update(): | Function definition | Binds update with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | update |
| 421 | nonlocal displayed, displayed_people | Statement / continuation | Contributes nonlocal displayed, displayed_people to the surrounding expression, declaration or configuration. | Interpreted in run_playback.update; effects depend on adjacent lines. | Enclosing construct |
| 422 | if quit_requested.is_set(): | Conditional | Checks quit_requested.is_set(). | Only the matching branch executes in run_playback.update. | Branch body |
| 423 | root.quit() | Function or method call | Applies root.quit to the configured arguments. | Runs when run_playback.update reaches the expression. | root.quit |
| 424 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 425 | with lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 426 | frame = latest | Assignment / annotation | Updates frame from latest. | Evaluated in run_playback.update; state changes may affect later calls. | frame |
| 427 | people = group_state | Assignment / annotation | Updates people from group_state. | Evaluated in run_playback.update; state changes may affect later calls. | people |
| 428 | if frame is not None and frame is not displayed: | Conditional | Checks frame is not None and frame is not displayed. | Only the matching branch executes in run_playback.update. | Branch body |
| 429 | window.update_frame(*frame) | Function or method call | Applies window.update_frame to *frame. | Runs when run_playback.update reaches the expression. | window.update_frame |
| 430 | displayed = frame | Assignment / annotation | Updates displayed from frame. | Evaluated in run_playback.update; state changes may affect later calls. | displayed |
| 431 | if people is not displayed_people: | Conditional | Checks people is not displayed_people. | Only the matching branch executes in run_playback.update. | Branch body |
| 432 | groups, saved_people = people | Assignment / annotation | Updates (groups, saved_people) from people. | Evaluated in run_playback.update; state changes may affect later calls. | (groups, saved_people) |
| 433 | window.identity_counts = (len(saved_people), sum(saved_people.values())) | Assignment / annotation | Updates window.identity_counts from (len(saved_people), sum(saved_people.values())). | Evaluated in run_playback.update; state changes may affect later calls. | window.identity_counts |
| 434 | window.update_people(groups, saved_people) | Function or method call | Applies window.update_people to groups, saved_people. | Runs when run_playback.update reaches the expression. | window.update_people |
| 435 | displayed_people = people | Assignment / annotation | Updates displayed_people from people. | Evaluated in run_playback.update; state changes may affect later calls. | displayed_people |
| 436 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.update; effects depend on adjacent lines. | Enclosing construct |
| 437 | message = notices.get_nowait() | Assignment / annotation | Updates message from notices.get_nowait(). | Evaluated in run_playback.update; state changes may affect later calls. | message |
| 438 | except Empty: | Statement / continuation | Contributes except Empty: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.update; effects depend on adjacent lines. | Enclosing construct |
| 439 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 440 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in run_playback.update; effects depend on adjacent lines. | Enclosing construct |
| 441 | window.waiting = False | Assignment / annotation | Updates window.waiting from False. | Evaluated in run_playback.update; state changes may affect later calls. | window.waiting |
| 442 | window.feedback.set(message) | Function or method call | Applies window.feedback.set to message. | Runs when run_playback.update reaches the expression. | window.feedback.set |
| 443 | window.update_buttons() | Function or method call | Applies window.update_buttons to the configured arguments. | Runs when run_playback.update reaches the expression. | window.update_buttons |
| 444 | window.update_status() | Function or method call | Applies window.update_status to the configured arguments. | Runs when run_playback.update reaches the expression. | window.update_status |
| 445 | root.after(40, update) | Function or method call | Applies root.after to 40, update. | Runs when run_playback.update reaches the expression. | root.after |
| 446 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 447 | worker = Thread(target=run_ros, name='face-recognition-ros') | Assignment / annotation | Updates worker from Thread(target=run_ros, name='face-recognition-ros'). | Evaluated in run_playback; state changes may affect later calls. | worker |
| 448 | worker.start() | Function or method call | Applies worker.start to the configured arguments. | Runs when run_playback reaches the expression. | worker.start |
| 449 | root.protocol('WM_DELETE_WINDOW', root.quit) | Function or method call | Applies root.protocol to 'WM_DELETE_WINDOW', root.quit. | Runs when run_playback reaches the expression. | root.protocol |
| 450 | root.after(0, update) | Function or method call | Applies root.after to 0, update. | Runs when run_playback reaches the expression. | root.after |
| 451 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in run_playback; effects depend on adjacent lines. | Enclosing construct |
| 452 | root.mainloop() | Function or method call | Applies root.mainloop to the configured arguments. | Runs when run_playback reaches the expression. | root.mainloop |
| 453 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in run_playback; effects depend on adjacent lines. | Enclosing construct |
| 454 | quit_requested.set() | Function or method call | Applies quit_requested.set to the configured arguments. | Runs when run_playback reaches the expression. | quit_requested.set |
| 455 | worker.join() | Function or method call | Applies worker.join to the configured arguments. | Runs when run_playback reaches the expression. | worker.join |
| 456 | executor.shutdown() | Function or method call | Applies executor.shutdown to the configured arguments. | Runs when run_playback reaches the expression. | executor.shutdown |
| 457 | root.destroy() | Function or method call | Applies root.destroy to the configured arguments. | Runs when run_playback reaches the expression. | root.destroy |

<a id="f-83f981f440238c"></a>

#### 10.50 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_recognition_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 254 lines.
- Role Recognize enrolled faces in a ROS camera stream using OpenCV..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_enrollment.py](#f-e94ffeca8bd952), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/face_playback.py](#f-e4ef0057df0fb7).
- Referenced by No incoming static filename match.
- Definitions expression_result L24, FaceRecognitionNode L41, main L232, configure L44, detect L98, embed L105, estimate_expression L111, load_gallery L119, enroll L144, rename_identity L153, on_image L161.

**Original source with line numbers**

```python
    1  """Recognize enrolled faces in a ROS camera stream using OpenCV."""
    2  
    3  import json
    4  from pathlib import Path
    5  
    6  import cv2
    7  from cv_bridge import CvBridge, CvBridgeError
    8  import numpy as np
    9  import rclpy
   10  from rclpy.node import Node
   11  from rclpy.qos import HistoryPolicy, QoSProfile, ReliabilityPolicy
   12  from sensor_msgs.msg import Image
   13  from std_msgs.msg import String
   14  
   15  from .face_enrollment import FaceEnrollment, reference_files
   16  
   17  
   18  DETECTION_MODEL = 'face_detection_yunet_2023mar.onnx'
   19  RECOGNITION_MODEL = 'face_recognition_sface_2021dec.onnx'
   20  EXPRESSION_MODEL = 'facial_expression_recognition_mobilefacenet_2022july.onnx'
   21  EXPRESSION_LABELS = ('angry', 'disgust', 'fearful', 'happy', 'neutral', 'sad', 'surprised')
   22  
   23  
   24  def expression_result(logits):
   25      """Convert MobileFaceNet logits to a sadness-to-happiness score."""
   26      logits = np.asarray(logits, dtype=np.float64).reshape(-1)
   27      if logits.size != len(EXPRESSION_LABELS) or not np.all(np.isfinite(logits)):
   28          raise ValueError('Expected seven finite MobileFaceNet expression logits.')
   29      weights = np.exp(logits - np.max(logits))
   30      probabilities = weights / weights.sum()
   31      happy = float(probabilities[3])
   32      sad = float(probabilities[5])
   33      return {
   34          'label': EXPRESSION_LABELS[int(np.argmax(probabilities))],
   35          'score': round(50.0 + 50.0 * (happy - sad), 1),
   36          'happy_probability': round(happy, 4),
   37          'sad_probability': round(sad, 4),
   38      }
   39  
   40  
   41  class FaceRecognitionNode(Node):
   42      """Publish identities, similarity scores, and bounds for detected faces."""
   43  
   44      def configure(self):
   45          """Load local models and reference photos before subscribing."""
   46          self.camera_topic = self.declare_parameter('camera_topic', '/camera/color/image_raw').value
   47          output = self.declare_parameter(
   48              'results_topic', '/humanoid/perception/face_recognition',
   49          ).value
   50          models_dir = self.declare_parameter('models_dir', '').value
   51          gallery_dir = self.declare_parameter('gallery_dir', '').value
   52          expression_model = self.declare_parameter('expression_model', '').value
   53          self.playback = self.declare_parameter('playback', False).value
   54          detection_threshold = self.declare_parameter('detection_threshold', 0.70).value
   55          self.match_threshold = self.declare_parameter('match_threshold', 0.55).value
   56          if not 0.0 < detection_threshold <= 1.0 or not 0.0 < self.match_threshold <= 1.0:
   57              raise ValueError('Detection and match thresholds must be in (0, 1].')
   58          if not models_dir or not gallery_dir:
   59              raise ValueError('Set models_dir and gallery_dir to local directories.')
   60  
   61          models = Path(models_dir).expanduser()
   62          for model in (DETECTION_MODEL, RECOGNITION_MODEL):
   63              if not (models / model).is_file():
   64                  raise ValueError(f'Missing face model: {models / model}')
   65          self.detector = cv2.FaceDetectorYN.create(
   66              str(models / DETECTION_MODEL), '', (320, 320), detection_threshold,
   67          )
   68          self.recognizer = cv2.FaceRecognizerSF.create(str(models / RECOGNITION_MODEL), '')
   69          self.expression = None
   70          model_path = Path(expression_model).expanduser() if expression_model else None
   71          if model_path is None and self.playback and (models / EXPRESSION_MODEL).is_file():
   72              model_path = models / EXPRESSION_MODEL
   73          if model_path is not None:
   74              if not model_path.is_file():
   75                  raise ValueError(f'Missing expression model: {model_path}')
   76              self.expression = cv2.dnn.readNetFromONNX(str(model_path))
   77          gallery = Path(gallery_dir).expanduser()
   78          self.enrollment = None
   79          self.preview_frame = None
   80          if self.playback:
   81              gallery.mkdir(parents=True, exist_ok=True)
   82              self.enrollment = FaceEnrollment(gallery, self.match_threshold)
   83          self.names, self.embeddings = self.load_gallery(gallery)
   84          self.bridge = CvBridge()
   85          self.publisher = self.create_publisher(String, output, 10)
   86          self.create_subscription(
   87              Image, self.camera_topic, self.on_image,
   88              QoSProfile(
   89                  history=HistoryPolicy.KEEP_LAST, depth=1,
   90                  reliability=ReliabilityPolicy.BEST_EFFORT,
   91              ),
   92          )
   93          self.get_logger().info(
   94              f'Recognizing {len(set(self.names))} enrolled identities on {self.camera_topic} '
   95              f'with {len(self.names)} reference photos. Results: {output}.',
   96          )
   97  
   98      def detect(self, image):
   99          """Return YuNet face rows for an image."""
  100          height, width = image.shape[:2]
  101          self.detector.setInputSize((width, height))
  102          _, faces = self.detector.detect(image)
  103          return faces if faces is not None else ()
  104  
  105      def embed(self, aligned):
  106          """Return a unit-length SFace embedding from an aligned face."""
  107          embedding = self.recognizer.feature(aligned).reshape(-1)
  108          length = np.linalg.norm(embedding)
  109          return embedding / length if np.isfinite(length) and length > 0 else None
  110  
  111      def estimate_expression(self, aligned):
  112          """Score one aligned crop with OpenCV Zoo's MobileFaceNet model."""
  113          blob = cv2.dnn.blobFromImage(
  114              aligned, 1.0 / 127.5, (112, 112), (127.5, 127.5, 127.5), swapRB=True,
  115          )
  116          self.expression.setInput(blob, 'data')
  117          return expression_result(self.expression.forward('label'))
  118  
  119      def load_gallery(self, gallery):
  120          """Read gallery/<identity> photos with exactly one detectable face."""
  121          if not gallery.is_dir():
  122              raise ValueError(f'Gallery directory does not exist: {gallery}')
  123          names, embeddings = [], []
  124          for person in sorted(gallery.iterdir()):
  125              if person.name.startswith('.') or not person.is_dir():
  126                  continue
  127              for photo in reference_files(person):
  128                  image = cv2.imread(str(photo))
  129                  faces = self.detect(image) if image is not None else ()
  130                  embedding = None
  131                  if len(faces) == 1 and np.all(np.isfinite(faces[0])):
  132                      embedding = self.embed(self.recognizer.alignCrop(image, faces[0]))
  133                  if embedding is None:
  134                      self.get_logger().warning(
  135                          f'Skipping reference without one usable face: {photo}',
  136                      )
  137                      continue
  138                  names.append(person.name)
  139                  embeddings.append(embedding)
  140          if not embeddings and not self.playback:
  141              raise ValueError(f'No usable gallery photos found in {gallery}')
  142          return names, np.stack(embeddings) if embeddings else None
  143  
  144      def enroll(self, person_id, name):
  145          """Save references and add the identity to subsequent live matches."""
  146          name, vectors = self.enrollment.save(person_id, name)
  147          self.embeddings = (
  148              vectors if self.embeddings is None else np.vstack((self.embeddings, vectors))
  149          )
  150          self.names.extend([name] * len(vectors))
  151          return name, len(vectors)
  152  
  153      def rename_identity(self, current_name, name):
  154          """Persist a new name and use it for all matches to that person's photos."""
  155          if current_name not in self.names:
  156              raise ValueError('The selected name is no longer in this gallery.')
  157          name = self.enrollment.rename(current_name, name)
  158          self.names = [name if existing == current_name else existing for existing in self.names]
  159          return name
  160  
  161      def on_image(self, message):
  162          """Recognize faces in a frame and publish them with its source header."""
  163          try:
  164              image = self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8')
  165              height, width = image.shape[:2]
  166              faces = []
  167              used_ids = set()
  168              for face in self.detect(image):
  169                  if not np.all(np.isfinite(face)):
  170                      continue
  171                  x, y, box_width, box_height = map(float, face[:4])
  172                  x1, x2 = np.clip([x, x + box_width], 0, width).tolist()
  173                  y1, y2 = np.clip([y, y + box_height], 0, height).tolist()
  174                  if x2 <= x1 or y2 <= y1:
  175                      continue
  176                  aligned = self.recognizer.alignCrop(image, face)
  177                  embedding = self.embed(aligned)
  178                  similarity, name = None, None
  179                  if embedding is not None and self.embeddings is not None:
  180                      scores = self.embeddings @ embedding
  181                      best = int(np.argmax(scores))
  182                      similarity = float(np.clip(scores[best], -1.0, 1.0))
  183                      if similarity >= self.match_threshold:
  184                          name = self.names[best]
  185                  detection = {
  186                      'name': name,
  187                      'similarity': similarity,
  188                      'score': float(face[14]),
  189                      'bbox': {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2},
  190                  }
  191                  if self.enrollment is not None and name is None:
  192                      person_id = self.enrollment.observe(
  193                          image, (x1, y1, x2, y2), embedding, detection['score'], used_ids,
  194                      )
  195                      if person_id is not None:
  196                          used_ids.add(person_id)
  197                          detection['unknown_id'] = person_id
  198                  if self.expression is not None:
  199                      try:
  200                          detection['expression'] = self.estimate_expression(aligned)
  201                      except (cv2.error, ValueError) as error:
  202                          detection['expression'] = None
  203                          self.get_logger().error(
  204                              f'Expression estimation failed: {error}', throttle_duration_sec=5.0,
  205                          )
  206                  faces.append(detection)
  207          except (CvBridgeError, cv2.error) as error:
  208              self.get_logger().error(f'Face recognition failed: {error}', throttle_duration_sec=5.0)
  209              return
  210  
  211          stamp = message.header.stamp
  212          payload = {
  213              'schema': 1,
  214              'header': {
  215                  'frame_id': message.header.frame_id,
  216                  'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec},
  217              },
  218              'image': {'width': width, 'height': height},
  219              'face_count': len(faces),
  220              'faces': faces,
  221          }
  222          try:
  223              self.publisher.publish(String(data=json.dumps(payload, separators=(',', ':'))))
  224          except RuntimeError:
  225              if self.context.ok():
  226                  raise
  227              return
  228          if self.playback:
  229              self.preview_frame = (image, faces)
  230  
  231  
  232  def main(args=None):
  233      """Run the face recognition node."""
  234      with rclpy.init(args=args):
  235          node = FaceRecognitionNode('face_recognition_node')
  236          try:
  237              try:
  238                  node.configure()
  239              except (ValueError, OSError, cv2.error) as error:
  240                  node.get_logger().error(f'Could not start face recognition: {error}')
  241                  return 1
  242              if node.playback:
  243                  from .face_playback import run_playback
  244  
  245                  run_playback(node)
  246              else:
  247                  rclpy.spin(node)
  248          except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
  249              pass
  250          except (ImportError, RuntimeError) as error:
  251              node.get_logger().error(f'Could not run face playback: {error}')
  252              return 1
  253          finally:
  254              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Recognize enrolled faces in a ROS camera stream using OpenCV.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from cv_bridge import CvBridge, CvBridgeError | Python import | from cv_bridge import CvBridge, CvBridgeError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.qos import HistoryPolicy, QoSProfile, ReliabilityPolicy | Python import | from rclpy.qos import HistoryPolicy, QoSProfile, ReliabilityPolicy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from .face_enrollment import FaceEnrollment, reference_files | Python import | from .face_enrollment import FaceEnrollment, reference_files | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | DETECTION_MODEL = 'face_detection_yunet_2023mar.onnx' | Assignment / annotation | Updates DETECTION_MODEL from 'face_detection_yunet_2023mar.onnx'. | Evaluated in module / file scope; state changes may affect later calls. | DETECTION_MODEL |
| 19 | RECOGNITION_MODEL = 'face_recognition_sface_2021dec.onnx' | Assignment / annotation | Updates RECOGNITION_MODEL from 'face_recognition_sface_2021dec.onnx'. | Evaluated in module / file scope; state changes may affect later calls. | RECOGNITION_MODEL |
| 20 | EXPRESSION_MODEL = 'facial_expression_recognition_mobilefacenet_2022july.onnx' | Assignment / annotation | Updates EXPRESSION_MODEL from 'facial_expression_recognition_mobilefacenet_2022july.onnx'. | Evaluated in module / file scope; state changes may affect later calls. | EXPRESSION_MODEL |
| 21 | EXPRESSION_LABELS = ('angry', 'disgust', 'fearful', 'happy', 'neutral', 'sad', 'surprised') | Assignment / annotation | Updates EXPRESSION_LABELS from ('angry', 'disgust', 'fearful', 'happy', 'neutral', 'sad', 'surprised'). | Evaluated in module / file scope; state changes may affect later calls. | EXPRESSION_LABELS |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | def expression_result(logits): | Function definition | Binds expression_result with arguments logits . | Defines the callable during module or class initialization; body runs on invocation. | expression_result |
| 25 | """Convert MobileFaceNet logits to a sadness-to-happiness score.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 26 | logits = np.asarray(logits, dtype=np.float64).reshape(-1) | Assignment / annotation | Updates logits from np.asarray(logits, dtype=np.float64).reshape(-1). | Evaluated in expression_result; state changes may affect later calls. | logits |
| 27 | if logits.size != len(EXPRESSION_LABELS) or not np.all(np.isfinite(logits)): | Conditional | Checks logits.size != len(EXPRESSION_LABELS) or not np.all(np.isfinite(logits)). | Only the matching branch executes in expression_result. | Branch body |
| 28 | raise ValueError('Expected seven finite MobileFaceNet expression logits.') | Exception | Raises ValueError('Expected seven finite MobileFaceNet expression logits.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 29 | weights = np.exp(logits - np.max(logits)) | Assignment / annotation | Updates weights from np.exp(logits - np.max(logits)). | Evaluated in expression_result; state changes may affect later calls. | weights |
| 30 | probabilities = weights / weights.sum() | Assignment / annotation | Updates probabilities from weights / weights.sum(). | Evaluated in expression_result; state changes may affect later calls. | probabilities |
| 31 | happy = float(probabilities[3]) | Assignment / annotation | Updates happy from float(probabilities[3]). | Evaluated in expression_result; state changes may affect later calls. | happy |
| 32 | sad = float(probabilities[5]) | Assignment / annotation | Updates sad from float(probabilities[5]). | Evaluated in expression_result; state changes may affect later calls. | sad |
| 33 | return { | Return | Exits with {'label': EXPRESSION_LABELS[int(np.argmax(probabilities))], 'score': round(50.0 + 50.0 * (happy - sad), 1), 'happy_probability': round(happy, 4)…. | Control and any result return to the caller. | Caller |
| 34 | 'label': EXPRESSION_LABELS[int(np.argmax(probabilities))], | Function or method call | Applies int to np.argmax(probabilities). | Runs when expression_result reaches the expression. | int |
| 35 | 'score': round(50.0 + 50.0 * (happy - sad), 1), | Function or method call | Applies round to 50.0 + 50.0 * (happy - sad), 1. | Runs when expression_result reaches the expression. | round |
| 36 | 'happy_probability': round(happy, 4), | Function or method call | Applies round to happy, 4. | Runs when expression_result reaches the expression. | round |
| 37 | 'sad_probability': round(sad, 4), | Function or method call | Applies round to sad, 4. | Runs when expression_result reaches the expression. | round |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | class FaceRecognitionNode(Node): | Class definition | Binds FaceRecognitionNode with bases Node. | Class body is evaluated when the definition is reached. | FaceRecognitionNode |
| 42 | """Publish identities, similarity scores, and bounds for detected faces.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | def configure(self): | Function definition | Binds configure with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | configure |
| 45 | """Load local models and reference photos before subscribing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 46 | self.camera_topic = self.declare_parameter('camera_topic', '/camera/color/image_raw').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'camera_topic', '/camera/color/image_raw'. Runs in FaceRecognitionNode.configure. | self.declare_parameter |
| 47 | output = self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'results_topic', '/humanoid/perception/face_recognition'. Runs in FaceRecognitionNode.configure. | self.declare_parameter |
| 48 | 'results_topic', '/humanoid/perception/face_recognition', | Statement / continuation | Contributes 'results_topic', '/humanoid/perception/face_recognition', to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 49 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 50 | models_dir = self.declare_parameter('models_dir', '').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'models_dir', ''. Runs in FaceRecognitionNode.configure. | self.declare_parameter |
| 51 | gallery_dir = self.declare_parameter('gallery_dir', '').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'gallery_dir', ''. Runs in FaceRecognitionNode.configure. | self.declare_parameter |
| 52 | expression_model = self.declare_parameter('expression_model', '').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'expression_model', ''. Runs in FaceRecognitionNode.configure. | self.declare_parameter |
| 53 | self.playback = self.declare_parameter('playback', False).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'playback', False. Runs in FaceRecognitionNode.configure. | self.declare_parameter |
| 54 | detection_threshold = self.declare_parameter('detection_threshold', 0.70).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'detection_threshold', 0.7. Runs in FaceRecognitionNode.configure. | self.declare_parameter |
| 55 | self.match_threshold = self.declare_parameter('match_threshold', 0.55).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'match_threshold', 0.55. Runs in FaceRecognitionNode.configure. | self.declare_parameter |
| 56 | if not 0.0 &lt; detection_threshold &lt;= 1.0 or not 0.0 &lt; self.match_threshold &lt;= 1.0: | Conditional | Checks not 0.0 &lt; detection_threshold &lt;= 1.0 or not 0.0 &lt; self.match_threshold &lt;= 1.0. | Only the matching branch executes in FaceRecognitionNode.configure. | Branch body |
| 57 | raise ValueError('Detection and match thresholds must be in (0, 1].') | Exception | Raises ValueError('Detection and match thresholds must be in (0, 1].'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 58 | if not models_dir or not gallery_dir: | Conditional | Checks not models_dir or not gallery_dir. | Only the matching branch executes in FaceRecognitionNode.configure. | Branch body |
| 59 | raise ValueError('Set models_dir and gallery_dir to local directories.') | Exception | Raises ValueError('Set models_dir and gallery_dir to local directories.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | models = Path(models_dir).expanduser() | Assignment / annotation | Updates models from Path(models_dir).expanduser(). | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | models |
| 62 | for model in (DETECTION_MODEL, RECOGNITION_MODEL): | Iteration | Binds model for members of (DETECTION_MODEL, RECOGNITION_MODEL). | Repeats the enclosed operations in FaceRecognitionNode.configure. | Loop body |
| 63 | if not (models / model).is_file(): | Conditional | Checks not (models / model).is_file(). | Only the matching branch executes in FaceRecognitionNode.configure. | Branch body |
| 64 | raise ValueError(f'Missing face model: {models / model}') | Exception | Raises ValueError(f'Missing face model: {models / model}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 65 | self.detector = cv2.FaceDetectorYN.create( | Assignment / annotation | Updates self.detector from cv2.FaceDetectorYN.create(str(models / DETECTION_MODEL), '', (320, 320), detection_threshold). | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | self.detector |
| 66 | str(models / DETECTION_MODEL), '', (320, 320), detection_threshold, | Function or method call | Applies str to models / DETECTION_MODEL. | Runs when FaceRecognitionNode.configure reaches the expression. | str |
| 67 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | self.recognizer = cv2.FaceRecognizerSF.create(str(models / RECOGNITION_MODEL), '') | Assignment / annotation | Updates self.recognizer from cv2.FaceRecognizerSF.create(str(models / RECOGNITION_MODEL), ''). | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | self.recognizer |
| 69 | self.expression = None | Assignment / annotation | Updates self.expression from None. | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | self.expression |
| 70 | model_path = Path(expression_model).expanduser() if expression_model else None | Assignment / annotation | Updates model_path from Path(expression_model).expanduser() if expression_model else None. | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | model_path |
| 71 | if model_path is None and self.playback and (models / EXPRESSION_MODEL).is_file(): | Conditional | Checks model_path is None and self.playback and (models / EXPRESSION_MODEL).is_file(). | Only the matching branch executes in FaceRecognitionNode.configure. | Branch body |
| 72 | model_path = models / EXPRESSION_MODEL | Assignment / annotation | Updates model_path from models / EXPRESSION_MODEL. | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | model_path |
| 73 | if model_path is not None: | Conditional | Checks model_path is not None. | Only the matching branch executes in FaceRecognitionNode.configure. | Branch body |
| 74 | if not model_path.is_file(): | Conditional | Checks not model_path.is_file(). | Only the matching branch executes in FaceRecognitionNode.configure. | Branch body |
| 75 | raise ValueError(f'Missing expression model: {model_path}') | Exception | Raises ValueError(f'Missing expression model: {model_path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 76 | self.expression = cv2.dnn.readNetFromONNX(str(model_path)) | Assignment / annotation | Updates self.expression from cv2.dnn.readNetFromONNX(str(model_path)). | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | self.expression |
| 77 | gallery = Path(gallery_dir).expanduser() | Assignment / annotation | Updates gallery from Path(gallery_dir).expanduser(). | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | gallery |
| 78 | self.enrollment = None | Assignment / annotation | Updates self.enrollment from None. | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | self.enrollment |
| 79 | self.preview_frame = None | Assignment / annotation | Updates self.preview_frame from None. | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | self.preview_frame |
| 80 | if self.playback: | Conditional | Checks self.playback. | Only the matching branch executes in FaceRecognitionNode.configure. | Branch body |
| 81 | gallery.mkdir(parents=True, exist_ok=True) | Function or method call | Applies gallery.mkdir to the configured arguments. | Runs when FaceRecognitionNode.configure reaches the expression. | gallery.mkdir |
| 82 | self.enrollment = FaceEnrollment(gallery, self.match_threshold) | Assignment / annotation | Updates self.enrollment from FaceEnrollment(gallery, self.match_threshold). | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | self.enrollment |
| 83 | self.names, self.embeddings = self.load_gallery(gallery) | Assignment / annotation | Updates (self.names, self.embeddings) from self.load_gallery(gallery). | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | (self.names, self.embeddings) |
| 84 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in FaceRecognitionNode.configure; state changes may affect later calls. | self.bridge |
| 85 | self.publisher = self.create_publisher(String, output, 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, output, 10. Runs in FaceRecognitionNode.configure. | self.create_publisher |
| 86 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.camera_topic, self.on_image, QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=1, reliability=ReliabilityPolicy.BEST_EFFORT). Runs in FaceRecognitionNode.configure. | self.create_subscription |
| 87 | Image, self.camera_topic, self.on_image, | Statement / continuation | Contributes Image, self.camera_topic, self.on_image, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 88 | QoSProfile( | Function or method call | Applies QoSProfile to the configured arguments. | Runs when FaceRecognitionNode.configure reaches the expression. | QoSProfile |
| 89 | history=HistoryPolicy.KEEP_LAST, depth=1, | Statement / continuation | Contributes history=HistoryPolicy.KEEP_LAST, depth=1, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 90 | reliability=ReliabilityPolicy.BEST_EFFORT, | Statement / continuation | Contributes reliability=ReliabilityPolicy.BEST_EFFORT, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 91 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Recognizing {len(set(self.names))} enrolled identities on {self.camera_topic} with {len(self.names)} reference photos. Results: {output}.'. | Runs when FaceRecognitionNode.configure reaches the expression. | self.get_logger().info |
| 94 | f'Recognizing {len(set(self.names))} enrolled identities on {self.camera_topic} ' | Function or method call | Applies len to set(self.names). | Runs when FaceRecognitionNode.configure reaches the expression. | len |
| 95 | f'with {len(self.names)} reference photos. Results: {output}.', | Function or method call | Applies len to self.names. | Runs when FaceRecognitionNode.configure reaches the expression. | len |
| 96 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def detect(self, image): | Function definition | Binds detect with arguments self, image . | Defines the callable during module or class initialization; body runs on invocation. | detect |
| 99 | """Return YuNet face rows for an image.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 100 | height, width = image.shape[:2] | Assignment / annotation | Updates (height, width) from image.shape[:2]. | Evaluated in FaceRecognitionNode.detect; state changes may affect later calls. | (height, width) |
| 101 | self.detector.setInputSize((width, height)) | Function or method call | Applies self.detector.setInputSize to (width, height). | Runs when FaceRecognitionNode.detect reaches the expression. | self.detector.setInputSize |
| 102 | _, faces = self.detector.detect(image) | Assignment / annotation | Updates (_, faces) from self.detector.detect(image). | Evaluated in FaceRecognitionNode.detect; state changes may affect later calls. | (_, faces) |
| 103 | return faces if faces is not None else () | Return | Exits with faces if faces is not None else (). | Control and any result return to the caller. | Caller |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def embed(self, aligned): | Function definition | Binds embed with arguments self, aligned . | Defines the callable during module or class initialization; body runs on invocation. | embed |
| 106 | """Return a unit-length SFace embedding from an aligned face.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 107 | embedding = self.recognizer.feature(aligned).reshape(-1) | Assignment / annotation | Updates embedding from self.recognizer.feature(aligned).reshape(-1). | Evaluated in FaceRecognitionNode.embed; state changes may affect later calls. | embedding |
| 108 | length = np.linalg.norm(embedding) | Assignment / annotation | Updates length from np.linalg.norm(embedding). | Evaluated in FaceRecognitionNode.embed; state changes may affect later calls. | length |
| 109 | return embedding / length if np.isfinite(length) and length &gt; 0 else None | Return | Exits with embedding / length if np.isfinite(length) and length &gt; 0 else None. | Control and any result return to the caller. | Caller |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | def estimate_expression(self, aligned): | Function definition | Binds estimate_expression with arguments self, aligned . | Defines the callable during module or class initialization; body runs on invocation. | estimate_expression |
| 112 | """Score one aligned crop with OpenCV Zoo's MobileFaceNet model.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 113 | blob = cv2.dnn.blobFromImage( | Assignment / annotation | Updates blob from cv2.dnn.blobFromImage(aligned, 1.0 / 127.5, (112, 112), (127.5, 127.5, 127.5), swapRB=True). | Evaluated in FaceRecognitionNode.estimate_expression; state changes may affect later calls. | blob |
| 114 | aligned, 1.0 / 127.5, (112, 112), (127.5, 127.5, 127.5), swapRB=True, | Statement / continuation | Contributes aligned, 1.0 / 127.5, (112, 112), (127.5, 127.5, 127.5), swapRB=True, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.estimate_expression; effects depend on adjacent lines. | Enclosing construct |
| 115 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | self.expression.setInput(blob, 'data') | Function or method call | Applies self.expression.setInput to blob, 'data'. | Runs when FaceRecognitionNode.estimate_expression reaches the expression. | self.expression.setInput |
| 117 | return expression_result(self.expression.forward('label')) | Return | Exits with expression_result(self.expression.forward('label')). | Control and any result return to the caller. | Caller |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | def load_gallery(self, gallery): | Function definition | Binds load_gallery with arguments self, gallery . | Defines the callable during module or class initialization; body runs on invocation. | load_gallery |
| 120 | """Read gallery/&lt;identity&gt; photos with exactly one detectable face.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 121 | if not gallery.is_dir(): | Conditional | Checks not gallery.is_dir(). | Only the matching branch executes in FaceRecognitionNode.load_gallery. | Branch body |
| 122 | raise ValueError(f'Gallery directory does not exist: {gallery}') | Exception | Raises ValueError(f'Gallery directory does not exist: {gallery}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 123 | names, embeddings = [], [] | Assignment / annotation | Updates (names, embeddings) from ([], []). | Evaluated in FaceRecognitionNode.load_gallery; state changes may affect later calls. | (names, embeddings) |
| 124 | for person in sorted(gallery.iterdir()): | Iteration | Binds person for members of sorted(gallery.iterdir()). | Repeats the enclosed operations in FaceRecognitionNode.load_gallery. | Loop body |
| 125 | if person.name.startswith('.') or not person.is_dir(): | Conditional | Checks person.name.startswith('.') or not person.is_dir(). | Only the matching branch executes in FaceRecognitionNode.load_gallery. | Branch body |
| 126 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.load_gallery; effects depend on adjacent lines. | Enclosing construct |
| 127 | for photo in reference_files(person): | Iteration | Binds photo for members of reference_files(person). | Repeats the enclosed operations in FaceRecognitionNode.load_gallery. | Loop body |
| 128 | image = cv2.imread(str(photo)) | Assignment / annotation | Updates image from cv2.imread(str(photo)). | Evaluated in FaceRecognitionNode.load_gallery; state changes may affect later calls. | image |
| 129 | faces = self.detect(image) if image is not None else () | Assignment / annotation | Updates faces from self.detect(image) if image is not None else (). | Evaluated in FaceRecognitionNode.load_gallery; state changes may affect later calls. | faces |
| 130 | embedding = None | Assignment / annotation | Updates embedding from None. | Evaluated in FaceRecognitionNode.load_gallery; state changes may affect later calls. | embedding |
| 131 | if len(faces) == 1 and np.all(np.isfinite(faces[0])): | Conditional | Checks len(faces) == 1 and np.all(np.isfinite(faces[0])). | Only the matching branch executes in FaceRecognitionNode.load_gallery. | Branch body |
| 132 | embedding = self.embed(self.recognizer.alignCrop(image, faces[0])) | Assignment / annotation | Updates embedding from self.embed(self.recognizer.alignCrop(image, faces[0])). | Evaluated in FaceRecognitionNode.load_gallery; state changes may affect later calls. | embedding |
| 133 | if embedding is None: | Conditional | Checks embedding is None. | Only the matching branch executes in FaceRecognitionNode.load_gallery. | Branch body |
| 134 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to f'Skipping reference without one usable face: {photo}'. | Runs when FaceRecognitionNode.load_gallery reaches the expression. | self.get_logger().warning |
| 135 | f'Skipping reference without one usable face: {photo}', | Statement / continuation | Contributes f'Skipping reference without one usable face: {photo}', to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.load_gallery; effects depend on adjacent lines. | Enclosing construct |
| 136 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.load_gallery; effects depend on adjacent lines. | Enclosing construct |
| 138 | names.append(person.name) | Function or method call | Applies names.append to person.name. | Runs when FaceRecognitionNode.load_gallery reaches the expression. | names.append |
| 139 | embeddings.append(embedding) | Function or method call | Applies embeddings.append to embedding. | Runs when FaceRecognitionNode.load_gallery reaches the expression. | embeddings.append |
| 140 | if not embeddings and not self.playback: | Conditional | Checks not embeddings and (not self.playback). | Only the matching branch executes in FaceRecognitionNode.load_gallery. | Branch body |
| 141 | raise ValueError(f'No usable gallery photos found in {gallery}') | Exception | Raises ValueError(f'No usable gallery photos found in {gallery}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 142 | return names, np.stack(embeddings) if embeddings else None | Return | Exits with (names, np.stack(embeddings) if embeddings else None). | Control and any result return to the caller. | Caller |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def enroll(self, person_id, name): | Function definition | Binds enroll with arguments self, person_id, name . | Defines the callable during module or class initialization; body runs on invocation. | enroll |
| 145 | """Save references and add the identity to subsequent live matches.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 146 | name, vectors = self.enrollment.save(person_id, name) | Assignment / annotation | Updates (name, vectors) from self.enrollment.save(person_id, name). | Evaluated in FaceRecognitionNode.enroll; state changes may affect later calls. | (name, vectors) |
| 147 | self.embeddings = ( | Assignment / annotation | Updates self.embeddings from vectors if self.embeddings is None else np.vstack((self.embeddings, vectors)). | Evaluated in FaceRecognitionNode.enroll; state changes may affect later calls. | self.embeddings |
| 148 | vectors if self.embeddings is None else np.vstack((self.embeddings, vectors)) | Function or method call | Applies np.vstack to (self.embeddings, vectors). | Runs when FaceRecognitionNode.enroll reaches the expression. | np.vstack |
| 149 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | self.names.extend([name] * len(vectors)) | Function or method call | Applies self.names.extend to [name] * len(vectors). | Runs when FaceRecognitionNode.enroll reaches the expression. | self.names.extend |
| 151 | return name, len(vectors) | Return | Exits with (name, len(vectors)). | Control and any result return to the caller. | Caller |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | def rename_identity(self, current_name, name): | Function definition | Binds rename_identity with arguments self, current_name, name . | Defines the callable during module or class initialization; body runs on invocation. | rename_identity |
| 154 | """Persist a new name and use it for all matches to that person's photos.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 155 | if current_name not in self.names: | Conditional | Checks current_name not in self.names. | Only the matching branch executes in FaceRecognitionNode.rename_identity. | Branch body |
| 156 | raise ValueError('The selected name is no longer in this gallery.') | Exception | Raises ValueError('The selected name is no longer in this gallery.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 157 | name = self.enrollment.rename(current_name, name) | Assignment / annotation | Updates name from self.enrollment.rename(current_name, name). | Evaluated in FaceRecognitionNode.rename_identity; state changes may affect later calls. | name |
| 158 | self.names = [name if existing == current_name else existing for existing in self.names] | Assignment / annotation | Updates self.names from [name if existing == current_name else existing for existing in self.names]. | Evaluated in FaceRecognitionNode.rename_identity; state changes may affect later calls. | self.names |
| 159 | return name | Return | Exits with name. | Control and any result return to the caller. | Caller |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | def on_image(self, message): | Function definition | Binds on_image with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | on_image |
| 162 | """Recognize faces in a frame and publish them with its source header.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 163 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 164 | image = self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8') | Assignment / annotation | Updates image from self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8'). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | image |
| 165 | height, width = image.shape[:2] | Assignment / annotation | Updates (height, width) from image.shape[:2]. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | (height, width) |
| 166 | faces = [] | Assignment / annotation | Updates faces from []. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | faces |
| 167 | used_ids = set() | Assignment / annotation | Updates used_ids from set(). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | used_ids |
| 168 | for face in self.detect(image): | Iteration | Binds face for members of self.detect(image). | Repeats the enclosed operations in FaceRecognitionNode.on_image. | Loop body |
| 169 | if not np.all(np.isfinite(face)): | Conditional | Checks not np.all(np.isfinite(face)). | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 170 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 171 | x, y, box_width, box_height = map(float, face[:4]) | Assignment / annotation | Updates (x, y, box_width, box_height) from map(float, face[:4]). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | (x, y, box_width, box_height) |
| 172 | x1, x2 = np.clip([x, x + box_width], 0, width).tolist() | Assignment / annotation | Updates (x1, x2) from np.clip([x, x + box_width], 0, width).tolist(). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | (x1, x2) |
| 173 | y1, y2 = np.clip([y, y + box_height], 0, height).tolist() | Assignment / annotation | Updates (y1, y2) from np.clip([y, y + box_height], 0, height).tolist(). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | (y1, y2) |
| 174 | if x2 &lt;= x1 or y2 &lt;= y1: | Conditional | Checks x2 &lt;= x1 or y2 &lt;= y1. | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 175 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 176 | aligned = self.recognizer.alignCrop(image, face) | Assignment / annotation | Updates aligned from self.recognizer.alignCrop(image, face). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | aligned |
| 177 | embedding = self.embed(aligned) | Assignment / annotation | Updates embedding from self.embed(aligned). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | embedding |
| 178 | similarity, name = None, None | Assignment / annotation | Updates (similarity, name) from (None, None). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | (similarity, name) |
| 179 | if embedding is not None and self.embeddings is not None: | Conditional | Checks embedding is not None and self.embeddings is not None. | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 180 | scores = self.embeddings @ embedding | Assignment / annotation | Updates scores from self.embeddings @ embedding. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | scores |
| 181 | best = int(np.argmax(scores)) | Assignment / annotation | Updates best from int(np.argmax(scores)). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | best |
| 182 | similarity = float(np.clip(scores[best], -1.0, 1.0)) | Assignment / annotation | Updates similarity from float(np.clip(scores[best], -1.0, 1.0)). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | similarity |
| 183 | if similarity &gt;= self.match_threshold: | Conditional | Checks similarity &gt;= self.match_threshold. | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 184 | name = self.names[best] | Assignment / annotation | Updates name from self.names[best]. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | name |
| 185 | detection = { | Assignment / annotation | Updates detection from {'name': name, 'similarity': similarity, 'score': float(face[14]), 'bbox': {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2}}. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | detection |
| 186 | 'name': name, | Statement / continuation | Contributes 'name': name, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 187 | 'similarity': similarity, | Statement / continuation | Contributes 'similarity': similarity, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 188 | 'score': float(face[14]), | Function or method call | Applies float to face[14]. | Runs when FaceRecognitionNode.on_image reaches the expression. | float |
| 189 | 'bbox': {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2}, | Statement / continuation | Contributes 'bbox': {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2}, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 190 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | if self.enrollment is not None and name is None: | Conditional | Checks self.enrollment is not None and name is None. | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 192 | person_id = self.enrollment.observe( | Assignment / annotation | Updates person_id from self.enrollment.observe(image, (x1, y1, x2, y2), embedding, detection['score'], used_ids). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | person_id |
| 193 | image, (x1, y1, x2, y2), embedding, detection['score'], used_ids, | Statement / continuation | Contributes image, (x1, y1, x2, y2), embedding, detection['score'], used_ids, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 194 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | if person_id is not None: | Conditional | Checks person_id is not None. | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 196 | used_ids.add(person_id) | Function or method call | Applies used_ids.add to person_id. | Runs when FaceRecognitionNode.on_image reaches the expression. | used_ids.add |
| 197 | detection['unknown_id'] = person_id | Assignment / annotation | Updates detection['unknown_id'] from person_id. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | detection['unknown_id'] |
| 198 | if self.expression is not None: | Conditional | Checks self.expression is not None. | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 199 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 200 | detection['expression'] = self.estimate_expression(aligned) | Assignment / annotation | Updates detection['expression'] from self.estimate_expression(aligned). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | detection['expression'] |
| 201 | except (cv2.error, ValueError) as error: | Statement / continuation | Contributes except (cv2.error, ValueError) as error: to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 202 | detection['expression'] = None | Assignment / annotation | Updates detection['expression'] from None. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | detection['expression'] |
| 203 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'Expression estimation failed: {error}'. | Runs when FaceRecognitionNode.on_image reaches the expression. | self.get_logger().error |
| 204 | f'Expression estimation failed: {error}', throttle_duration_sec=5.0, | Statement / continuation | Contributes f'Expression estimation failed: {error}', throttle_duration_sec=5.0, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 205 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | faces.append(detection) | Function or method call | Applies faces.append to detection. | Runs when FaceRecognitionNode.on_image reaches the expression. | faces.append |
| 207 | except (CvBridgeError, cv2.error) as error: | Statement / continuation | Contributes except (CvBridgeError, cv2.error) as error: to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 208 | self.get_logger().error(f'Face recognition failed: {error}', throttle_duration_sec=5.0) | Function or method call | Applies self.get_logger().error to f'Face recognition failed: {error}'. | Runs when FaceRecognitionNode.on_image reaches the expression. | self.get_logger().error |
| 209 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | stamp = message.header.stamp | Assignment / annotation | Updates stamp from message.header.stamp. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | stamp |
| 212 | payload = { | Assignment / annotation | Updates payload from {'schema': 1, 'header': {'frame_id': message.header.frame_id, 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}}, 'image': {'width': width, 'height': heigh…. | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | payload |
| 213 | 'schema': 1, | Statement / continuation | Contributes 'schema': 1, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 214 | 'header': { | Statement / continuation | Contributes 'header': { to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 215 | 'frame_id': message.header.frame_id, | Statement / continuation | Contributes 'frame_id': message.header.frame_id, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 216 | 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}, | Statement / continuation | Contributes 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 217 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | 'image': {'width': width, 'height': height}, | Statement / continuation | Contributes 'image': {'width': width, 'height': height}, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 219 | 'face_count': len(faces), | Function or method call | Applies len to faces. | Runs when FaceRecognitionNode.on_image reaches the expression. | len |
| 220 | 'faces': faces, | Statement / continuation | Contributes 'faces': faces, to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 221 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 223 | self.publisher.publish(String(data=json.dumps(payload, separators=(',', ':')))) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=json.dumps(payload, separators=(',', ':'))). Runs in FaceRecognitionNode.on_image. | self.publisher.publish |
| 224 | except RuntimeError: | Statement / continuation | Contributes except RuntimeError: to the surrounding expression, declaration or configuration. | Interpreted in FaceRecognitionNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 225 | if self.context.ok(): | Conditional | Checks self.context.ok(). | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 226 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 227 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 228 | if self.playback: | Conditional | Checks self.playback. | Only the matching branch executes in FaceRecognitionNode.on_image. | Branch body |
| 229 | self.preview_frame = (image, faces) | Assignment / annotation | Updates self.preview_frame from (image, faces). | Evaluated in FaceRecognitionNode.on_image; state changes may affect later calls. | self.preview_frame |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 233 | """Run the face recognition node.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 234 | with rclpy.init(args=args): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 235 | node = FaceRecognitionNode('face_recognition_node') | Assignment / annotation | Updates node from FaceRecognitionNode('face_recognition_node'). | Evaluated in main; state changes may affect later calls. | node |
| 236 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 237 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 238 | node.configure() | Function or method call | Applies node.configure to the configured arguments. | Runs when main reaches the expression. | node.configure |
| 239 | except (ValueError, OSError, cv2.error) as error: | Statement / continuation | Contributes except (ValueError, OSError, cv2.error) as error: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 240 | node.get_logger().error(f'Could not start face recognition: {error}') | Function or method call | Applies node.get_logger().error to f'Could not start face recognition: {error}'. | Runs when main reaches the expression. | node.get_logger().error |
| 241 | return 1 | Return | Exits with 1. | Control and any result return to the caller. | Caller |
| 242 | if node.playback: | Conditional | Checks node.playback. | Only the matching branch executes in main. | Branch body |
| 243 | from .face_playback import run_playback | Python import | from .face_playback import run_playback | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | run_playback(node) | Function or method call | Applies run_playback to node. | Runs when main reaches the expression. | run_playback |
| 246 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 247 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 248 | except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 249 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | except (ImportError, RuntimeError) as error: | Statement / continuation | Contributes except (ImportError, RuntimeError) as error: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 251 | node.get_logger().error(f'Could not run face playback: {error}') | Function or method call | Applies node.get_logger().error to f'Could not run face playback: {error}'. | Runs when main reaches the expression. | node.get_logger().error |
| 252 | return 1 | Return | Exits with 1. | Control and any result return to the caller. | Caller |
| 253 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 254 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

