# C++ through the SDK bridge

A C++ compiler translates sources into object code. A linker resolves symbols from objects and libraries into an executable. The operating system starts that executable and its compiled main. Headers provide declarations and sometimes inline and template definitions.

## Worked example

At 20 Hz, the nominal interval is 0.05 s. The measured callback interval can differ because the executor schedules work.

| Syntax | Meaning |
|---|---|
| include, preprocessor and namespace | Include supplies declarations. Preprocessor branches select compilation. A namespace qualifies names. |
| bool, scalars, enums | Flags, numbers and named states cross API boundaries. Validate conversions. |
| Pointers, references and const | A pointer may be null. A reference aliases an object. Const limits mutation through a binding. |
| Objects, constructors, destructors | Construction establishes invariants. Destruction releases resources through RAII. A virtual method supports dispatch through a base type. |
| Templates and ownership | A ROS publisher specializes on its message type. shared_ptr shares ownership, unique_ptr owns alone, and make_shared constructs and returns an owner. |
| Containers | vector holds indexed elements, map associates keys, string owns text. |
| Callbacks and synchronization | Lambda captures or bind attach context. Mutexes protect critical regions; atomic objects support atomic individual operations. Exceptions alter control flow. |

```cpp
#include <memory>
int main() {
    auto hz = std::make_shared<double>(20.);
    const double period_s = 1. / *hz;
    return period_s < .1 ? 0 : 1;
}
```

## Read the implementation

[booster_t2_teleop_node.cpp](../../Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp) · lines 646–657 in the inspected worktree.

```cpp
    rclcpp::init(
        argc,
        argv);


    auto node =
        std::make_shared<
            booster_t2_ros_bridge::
                BoosterT2TeleopNode>();


    rclcpp::spin(
```

```mermaid
flowchart LR
  N0["CMake target and linker"]
  N1["main and ROS init"]
  N2["Node constructor"]
  N3["Executor"]
  N4["Typed callback"]
  N0 --> N1 --> N2 --> N3 --> N4
```

## Inspect it

Use `rg -n "add_executable|target_link_libraries" Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt` to see what compiled together. Compare the workstation and ARM64 dependency architectures before deployment.
