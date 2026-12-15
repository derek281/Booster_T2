# Source atlas · Part 14

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_013.md) · [Next part](part_015.md)

<a id="f-dcc9d612853e01"></a>

#### 10.122 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp

- Package and format booster_t2_ros_bridge · cpp · mode depends on caller. 143 lines.
- Role ros teleop core — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp](#f-f938f3c6efdbf3), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](#f-281eb044a9596a), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp](#f-0a810cbd7da01f), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_ros_teleop_core.cpp](#f-88c06a33e9724d).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <chrono>
    4  #include <cstdint>
    5  #include <string>
    6  
    7  
    8  namespace booster_t2_ros_bridge
    9  {
   10  
   11  
   12  struct RosTeleopCommand
   13  {
   14      double vx = 0.0;
   15  
   16      double vy = 0.0;
   17  
   18      double vyaw = 0.0;
   19  };
   20  
   21  
   22  struct RosTeleopDecision
   23  {
   24      bool valid = false;
   25  
   26      bool deadman = false;
   27  
   28      bool execute_requested = false;
   29  
   30      bool watchdog_ok = false;
   31  
   32      bool limits_ok = false;
   33  
   34      bool finite = false;
   35  
   36      bool stop_required = true;
   37  
   38      bool dry_run_only = true;
   39  
   40      RosTeleopCommand command;
   41  
   42      std::string reason;
   43  };
   44  
   45  
   46  class RosTeleopCore
   47  {
   48  
   49  public:
   50  
   51      // Development limits (raised 2026-10-02 from 0.25 / 0.25 / 0.50).
   52      // Keep in sync with the C++ core validators and the dashboard settings.
   53  
   54      static constexpr double kMaxVx =
   55          2.00;
   56  
   57      static constexpr double kMaxVy =
   58          0.50;
   59  
   60      static constexpr double kMaxVyaw =
   61          1.00;
   62  
   63  
   64      explicit RosTeleopCore(
   65          std::uint32_t watchdog_ms = 500
   66      );
   67  
   68  
   69      void SetDeadman(
   70          bool enabled
   71      );
   72  
   73  
   74      void SetExecuteRequested(
   75          bool enabled
   76      );
   77  
   78  
   79      RosTeleopDecision AcceptCommand(
   80          const RosTeleopCommand& command
   81      );
   82  
   83  
   84      RosTeleopDecision EvaluateWatchdog();
   85  
   86  
   87      RosTeleopDecision CurrentDecision() const;
   88  
   89  
   90      bool Deadman() const;
   91  
   92  
   93      bool ExecuteRequested() const;
   94  
   95  
   96      std::uint32_t WatchdogMs() const;
   97  
   98  
   99      static bool IsFinite(
  100          const RosTeleopCommand& command
  101      );
  102  
  103  
  104      static bool IsWithinLimits(
  105          const RosTeleopCommand& command
  106      );
  107  
  108  
  109  private:
  110  
  111      RosTeleopDecision MakeStopDecision(
  112          const std::string& reason,
  113          bool watchdog_ok
  114      ) const;
  115  
  116  
  117      std::uint32_t watchdog_ms_ =
  118          500;
  119  
  120  
  121      bool deadman_ =
  122          false;
  123  
  124  
  125      bool execute_requested_ =
  126          false;
  127  
  128  
  129      bool has_command_ =
  130          false;
  131  
  132  
  133      std::chrono::steady_clock::time_point
  134          last_command_time_;
  135  
  136  
  137      RosTeleopDecision
  138          current_decision_;
  139  
  140  };
  141  
  142  
  143  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2_ros_bridge | Type, namespace or function declaration | Introduces namespace booster_t2_ros_bridge. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | struct RosTeleopCommand | Type, namespace or function declaration | Introduces struct RosTeleopCommand. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | double vx = 0.0; | Assignment / declaration | Sets or initializes state with double vx = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | double vy = 0.0; | Assignment / declaration | Sets or initializes state with double vy = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | double vyaw = 0.0; | Assignment / declaration | Sets or initializes state with double vyaw = 0.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | struct RosTeleopDecision | Type, namespace or function declaration | Introduces struct RosTeleopDecision. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | bool valid = false; | Assignment / declaration | Sets or initializes state with bool valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | bool deadman = false; | Assignment / declaration | Sets or initializes state with bool deadman = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | bool execute_requested = false; | Assignment / declaration | Sets or initializes state with bool execute_requested = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | bool watchdog_ok = false; | Assignment / declaration | Sets or initializes state with bool watchdog_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | bool limits_ok = false; | Assignment / declaration | Sets or initializes state with bool limits_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | bool finite = false; | Assignment / declaration | Sets or initializes state with bool finite = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | bool stop_required = true; | Assignment / declaration | Sets or initializes state with bool stop_required = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | bool dry_run_only = true; | Assignment / declaration | Sets or initializes state with bool dry_run_only = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | RosTeleopCommand command; | Statement / continuation | Contributes RosTeleopCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | std::string reason; | Statement / continuation | Contributes std::string reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | class RosTeleopCore | Type, namespace or function declaration | Introduces class RosTeleopCore. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | // Development limits (raised 2026-10-02 from 0.25 / 0.25 / 0.50). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | // Keep in sync with the C++ core validators and the dashboard settings. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | static constexpr double kMaxVx = | Statement / continuation | Contributes static constexpr double kMaxVx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | 2.00; | Statement / continuation | Contributes 2.00; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | static constexpr double kMaxVy = | Statement / continuation | Contributes static constexpr double kMaxVy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | 0.50; | Statement / continuation | Contributes 0.50; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | static constexpr double kMaxVyaw = | Statement / continuation | Contributes static constexpr double kMaxVyaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | 1.00; | Statement / continuation | Contributes 1.00; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | explicit RosTeleopCore( | Call, signature or argument list | Uses RosTeleopCore in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore |
| 65 | std::uint32_t watchdog_ms = 500 | Assignment / declaration | Sets or initializes state with std::uint32_t watchdog_ms = 500. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | void SetDeadman( | Call, signature or argument list | Uses SetDeadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SetDeadman |
| 70 | bool enabled | Statement / continuation | Contributes bool enabled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | void SetExecuteRequested( | Call, signature or argument list | Uses SetExecuteRequested in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SetExecuteRequested |
| 75 | bool enabled | Statement / continuation | Contributes bool enabled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | RosTeleopDecision AcceptCommand( | Call, signature or argument list | Uses AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | AcceptCommand |
| 80 | const RosTeleopCommand& command | Statement / continuation | Contributes const RosTeleopCommand& command to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | RosTeleopDecision EvaluateWatchdog(); | Call, signature or argument list | Uses EvaluateWatchdog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EvaluateWatchdog |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | RosTeleopDecision CurrentDecision() const; | Call, signature or argument list | Uses CurrentDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CurrentDecision |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | bool Deadman() const; | Call, signature or argument list | Uses Deadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Deadman |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | bool ExecuteRequested() const; | Call, signature or argument list | Uses ExecuteRequested in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ExecuteRequested |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | std::uint32_t WatchdogMs() const; | Call, signature or argument list | Uses WatchdogMs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | WatchdogMs |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | static bool IsFinite( | Call, signature or argument list | Uses IsFinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IsFinite |
| 100 | const RosTeleopCommand& command | Statement / continuation | Contributes const RosTeleopCommand& command to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | static bool IsWithinLimits( | Call, signature or argument list | Uses IsWithinLimits in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IsWithinLimits |
| 105 | const RosTeleopCommand& command | Statement / continuation | Contributes const RosTeleopCommand& command to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | RosTeleopDecision MakeStopDecision( | Call, signature or argument list | Uses MakeStopDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MakeStopDecision |
| 112 | const std::string& reason, | Statement / continuation | Contributes const std::string& reason, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | bool watchdog_ok | Statement / continuation | Contributes bool watchdog_ok to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | ) const; | Statement / continuation | Contributes ) const; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | std::uint32_t watchdog_ms_ = | Statement / continuation | Contributes std::uint32_t watchdog_ms_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | 500; | Statement / continuation | Contributes 500; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | bool deadman_ = | Statement / continuation | Contributes bool deadman_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | bool execute_requested_ = | Statement / continuation | Contributes bool execute_requested_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | bool has_command_ = | Statement / continuation | Contributes bool has_command_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | std::chrono::steady_clock::time_point | Statement / continuation | Contributes std::chrono::steady_clock::time_point to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | last_command_time_; | Statement / continuation | Contributes last_command_time_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | RosTeleopDecision | Statement / continuation | Contributes RosTeleopDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | current_decision_; | Statement / continuation | Contributes current_decision_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f938f3c6efdbf3"></a>

#### 10.123 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp

- Package and format booster_t2_ros_bridge · cpp · mode depends on caller. 25 lines.
- Role ros teleop formatter — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp](#f-dcc9d612853e01).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp](#f-281eb044a9596a), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_formatter.cpp](#f-f185b7ff857977), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_ros_teleop_core.cpp](#f-88c06a33e9724d).

**Original source with line numbers**

```cpp
    1  #pragma once
    2  
    3  #include <string>
    4  
    5  #include "booster_t2_ros_bridge/ros_teleop_core.hpp"
    6  
    7  
    8  namespace booster_t2_ros_bridge
    9  {
   10  
   11  
   12  class RosTeleopFormatter
   13  {
   14  
   15  public:
   16  
   17      static std::string FormatDecision(
   18          const RosTeleopDecision& decision
   19      );
   20  
   21  
   22  };
   23  
   24  
   25  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #pragma once | Preprocessor directive | Applies #pragma once before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2_ros_bridge/ros_teleop_core.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/ros_teleop_core.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | namespace booster_t2_ros_bridge | Type, namespace or function declaration | Introduces namespace booster_t2_ros_bridge. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | class RosTeleopFormatter | Type, namespace or function declaration | Introduces class RosTeleopFormatter. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | static std::string FormatDecision( | Call, signature or argument list | Uses FormatDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatDecision |
| 18 | const RosTeleopDecision& decision | Statement / continuation | Contributes const RosTeleopDecision& decision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-ab7dcaba3e372d"></a>

#### 10.124 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_bridge.launch.py

- Package and format booster_t2_ros_bridge · python · mode depends on caller. 22 lines.
- Role ROS launch graph for booster t2 bridge.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L6.

**Original source with line numbers**

```python
    1  from launch import LaunchDescription
    2  
    3  from launch_ros.actions import Node
    4  
    5  
    6  def generate_launch_description():
    7  
    8      return LaunchDescription(
    9          [
   10              Node(
   11                  package="booster_t2_ros_bridge",
   12                  executable="booster_t2_bridge_node",
   13                  name="booster_t2_bridge",
   14                  output="screen",
   15                  parameters=[
   16                      {
   17                          "publish_period_ms": 500,
   18                      }
   19                  ],
   20              )
   21          ]
   22      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | return LaunchDescription( | Return | Exits with LaunchDescription([Node(package='booster_t2_ros_bridge', executable='booster_t2_bridge_node', name='booster_t2_bridge', output='screen', paramet…. | Control and any result return to the caller. | Caller |
| 9 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_ros_bridge', executable='booster_t2_bridge_node', name='booster_t2_bridge', output='screen', parameters=[{'publish_period_ms': 500}]. Runs in generate_launch_description. | Node |
| 11 | package="booster_t2_ros_bridge", | Statement / continuation | Contributes package="booster_t2_ros_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 12 | executable="booster_t2_bridge_node", | Statement / continuation | Contributes executable="booster_t2_bridge_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 13 | name="booster_t2_bridge", | Statement / continuation | Contributes name="booster_t2_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | "publish_period_ms": 500, | Statement / continuation | Contributes "publish_period_ms": 500, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f46f1032d68a24"></a>

#### 10.125 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/launch/booster_t2_teleop.launch.py

- Package and format booster_t2_ros_bridge · python · mode depends on caller. 22 lines.
- Role ROS launch graph for booster t2 teleop.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L6.

**Original source with line numbers**

```python
    1  from launch import LaunchDescription
    2  
    3  from launch_ros.actions import Node
    4  
    5  
    6  def generate_launch_description():
    7  
    8      return LaunchDescription(
    9          [
   10              Node(
   11                  package="booster_t2_ros_bridge",
   12                  executable="booster_t2_teleop_node",
   13                  name="booster_t2_teleop",
   14                  output="screen",
   15                  parameters=[
   16                      {
   17                          "watchdog_ms": 500,
   18                      }
   19                  ],
   20              )
   21          ]
   22      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | return LaunchDescription( | Return | Exits with LaunchDescription([Node(package='booster_t2_ros_bridge', executable='booster_t2_teleop_node', name='booster_t2_teleop', output='screen', paramet…. | Control and any result return to the caller. | Caller |
| 9 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_ros_bridge', executable='booster_t2_teleop_node', name='booster_t2_teleop', output='screen', parameters=[{'watchdog_ms': 500}]. Runs in generate_launch_description. | Node |
| 11 | package="booster_t2_ros_bridge", | Statement / continuation | Contributes package="booster_t2_ros_bridge", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 12 | executable="booster_t2_teleop_node", | Statement / continuation | Contributes executable="booster_t2_teleop_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 13 | name="booster_t2_teleop", | Statement / continuation | Contributes name="booster_t2_teleop", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | "watchdog_ms": 500, | Statement / continuation | Contributes "watchdog_ms": 500, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-061bb76ab5d281"></a>

#### 10.126 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/package.xml

- Package and format booster_t2_ros_bridge · xml · mode depends on caller. 56 lines.
- Role ROS package metadata and dependency declaration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <package format="3">
    3  
    4    <name>booster_t2_ros_bridge</name>
    5  
    6    <version>0.1.0</version>
    7  
    8    <description>
    9      Read-only ROS 2 bridge for the Booster T2 application wrapper.
   10    </description>
   11  
   12    <maintainer email="member1@example.com">
   13      member1
   14    </maintainer>
   15  
   16    <license>Proprietary</license>
   17  
   18    <buildtool_depend>
   19      ament_cmake
   20    </buildtool_depend>
   21  
   22    <depend>
   23      rclcpp
   24    </depend>
   25  
   26    <depend>
   27      geometry_msgs
   28    </depend>
   29  
   30    <depend>
   31      std_msgs
   32    </depend>
   33  
   34    <depend>
   35      std_srvs
   36    </depend>
   37  
   38    <depend>booster_interface</depend>
   39  
   40    <depend>sensor_msgs</depend>
   41  
   42    <exec_depend>
   43      launch
   44    </exec_depend>
   45  
   46    <exec_depend>
   47      launch_ros
   48    </exec_depend>
   49  
   50    <export>
   51      <build_type>
   52        ament_cmake
   53      </build_type>
   54    </export>
   55  
   56  </package>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;package format="3"&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | &lt;name&gt;booster_t2_ros_bridge&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | &lt;version&gt;0.1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | &lt;description&gt; | Markup element | Defines or closes the description element. | Parsed by the owning manifest, model or markup loader. | description |
| 9 | Read-only ROS 2 bridge for the Booster T2 application wrapper. | Statement / continuation | Contributes Read-only ROS 2 bridge for the Booster T2 application wrapper. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | &lt;/description&gt; | Markup element | Defines or closes the description element. | Parsed by the owning manifest, model or markup loader. | description |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | &lt;maintainer email="member1@example.com"&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 13 | member1 | Statement / continuation | Contributes member1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;/maintainer&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | &lt;license&gt;Proprietary&lt;/license&gt; | Markup element | Defines or closes the license element. | Parsed by the owning manifest, model or markup loader. | license |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;buildtool_depend&gt; | Markup element | Defines or closes the buildtool_depend element. | Parsed by the owning manifest, model or markup loader. | buildtool_depend |
| 19 | ament_cmake | Statement / continuation | Contributes ament_cmake to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | &lt;/buildtool_depend&gt; | Markup element | Defines or closes the buildtool_depend element. | Parsed by the owning manifest, model or markup loader. | buildtool_depend |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 23 | rclcpp | Statement / continuation | Contributes rclcpp to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | &lt;/depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 27 | geometry_msgs | Statement / continuation | Contributes geometry_msgs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | &lt;/depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 31 | std_msgs | Statement / continuation | Contributes std_msgs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | &lt;/depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 35 | std_srvs | Statement / continuation | Contributes std_srvs to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | &lt;/depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;depend&gt;booster_interface&lt;/depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | &lt;depend&gt;sensor_msgs&lt;/depend&gt; | Markup element | Defines or closes the depend element. | Parsed by the owning manifest, model or markup loader. | depend |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 43 | launch | Statement / continuation | Contributes launch to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | &lt;exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 47 | launch_ros | Statement / continuation | Contributes launch_ros to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | &lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 51 | &lt;build_type&gt; | Markup element | Defines or closes the build_type element. | Parsed by the owning manifest, model or markup loader. | build_type |
| 52 | ament_cmake | Statement / continuation | Contributes ament_cmake to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | &lt;/build_type&gt; | Markup element | Defines or closes the build_type element. | Parsed by the owning manifest, model or markup loader. | build_type |
| 54 | &lt;/export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | &lt;/package&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |

<a id="f-2dc108992d875d"></a>

#### 10.127 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_sdk_locomotion_backend.cpp

- Package and format booster_t2_ros_bridge · cpp · hardware-facing or SDK; inspect gates. 220 lines.
- Role booster sdk locomotion backend — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp](part_013.md#f-9197a42ddb02a5).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp"
    2  
    3  #include <cmath>
    4  #include <sstream>
    5  
    6  #include "booster/robot/channel/channel_factory.hpp"
    7  #include "booster/robot/common/robot_shared.hpp"
    8  
    9  namespace booster_t2_ros_bridge
   10  {
   11  
   12  bool
   13  BoosterSdkLocomotionBackend::Initialize(
   14      int domain_id,
   15      const std::string& network_interface,
   16      std::string& reason
   17  )
   18  {
   19      if(network_interface.empty())
   20      {
   21          reason =
   22              "SDK network interface is empty";
   23  
   24          return false;
   25      }
   26  
   27      booster::robot::ChannelFactory::Instance()->Init(
   28          domain_id,
   29          network_interface
   30      );
   31  
   32      client_.Init();
   33  
   34      // Transport initialization must work before the robot is online.
   35      // Each RPC reports its own timeout/failure; discovery at startup must not
   36      // permanently disable commands when the robot later returns.
   37      initialized_ = true;
   38      walking_mode_ready_ = false;
   39      reason = "B1LocoClient transport initialized (robot availability checked by RPC)";
   40  
   41      return true;
   42  }
   43  
   44  
   45  bool
   46  BoosterSdkLocomotionBackend::Ready() const
   47  {
   48      return
   49          initialized_;
   50  }
   51  
   52  
   53  bool
   54  BoosterSdkLocomotionBackend::EnsureWalkingMode(
   55      std::string& reason
   56  )
   57  {
   58      if(!Ready())
   59      {
   60          reason =
   61              "SDK locomotion backend not ready";
   62  
   63          return false;
   64      }
   65  
   66      if(walking_mode_ready_)
   67      {
   68          reason =
   69              "walking mode already ready";
   70  
   71          return true;
   72      }
   73  
   74      const int32_t rc =
   75          client_.ChangeMode(
   76              booster::robot::RobotMode::kWalking
   77          );
   78  
   79      if(rc != 0)
   80      {
   81          std::ostringstream stream;
   82  
   83          stream
   84              << "ChangeMode(kWalking) failed, rc="
   85              << rc;
   86  
   87          reason = stream.str();
   88  
   89          return false;
   90      }
   91  
   92      walking_mode_ready_ = true;
   93  
   94      reason =
   95          "walking mode ready";
   96  
   97      return true;
   98  }
   99  
  100  
  101  bool
  102  BoosterSdkLocomotionBackend::MoveCommand(
  103      double vx,
  104      double vy,
  105      double vyaw,
  106      std::string& reason
  107  )
  108  {
  109      if(
  110          !std::isfinite(vx) ||
  111          !std::isfinite(vy) ||
  112          !std::isfinite(vyaw)
  113      )
  114      {
  115          reason =
  116              "non-finite velocity rejected";
  117  
  118          return false;
  119      }
  120  
  121      if(!Ready())
  122      {
  123          reason =
  124              "SDK locomotion backend not ready";
  125  
  126          return false;
  127      }
  128  
  129      if(!EnsureWalkingMode(reason))
  130      {
  131          return false;
  132      }
  133  
  134      const int32_t rc =
  135          client_.MoveCommand(
  136              static_cast<float>(vx),
  137              static_cast<float>(vy),
  138              static_cast<float>(vyaw)
  139          );
  140  
  141      if(rc != 0)
  142      {
  143          std::ostringstream stream;
  144  
  145          stream
  146              << "MoveCommand failed, rc="
  147              << rc;
  148  
  149          reason = stream.str();
  150  
  151          return false;
  152      }
  153  
  154      std::ostringstream stream;
  155  
  156      stream
  157          << "MoveCommand submitted"
  158          << " vx=" << vx
  159          << " vy=" << vy
  160          << " vyaw=" << vyaw;
  161  
  162      reason = stream.str();
  163  
  164      return true;
  165  }
  166  
  167  
  168  
  169  bool
  170  BoosterSdkLocomotionBackend::StopCommand(
  171      std::string& reason
  172  )
  173  {
  174      if(!Ready())
  175      {
  176          reason =
  177              "SDK locomotion backend not ready";
  178  
  179          return false;
  180      }
  181  
  182      /*
  183       * High-level Booster factory locomotion STOP.
  184       *
  185       * Do not use:
  186       *   LowCmd
  187       *   joint control
  188       *   custom gait control
  189       *
  190       * The existing Booster T2 project uses Move(0,0,0)
  191       * as its high-level stop path.
  192       */
  193      const int32_t rc =
  194          client_.Move(
  195              0.0F,
  196              0.0F,
  197              0.0F
  198          );
  199  
  200      if(rc != 0)
  201      {
  202          std::ostringstream stream;
  203  
  204          stream
  205              << "Move(0,0,0) stop failed, rc="
  206              << rc;
  207  
  208          reason = stream.str();
  209  
  210          return false;
  211      }
  212  
  213      reason =
  214          "high-level zero-velocity stop submitted";
  215  
  216      return true;
  217  }
  218  
  219  
  220  }  // namespace booster_t2_ros_bridge
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster/robot/channel/channel_factory.hpp" | Preprocessor directive | Applies #include "booster/robot/channel/channel_factory.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster/robot/common/robot_shared.hpp" | Preprocessor directive | Applies #include "booster/robot/common/robot_shared.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | namespace booster_t2_ros_bridge | Type, namespace or function declaration | Introduces namespace booster_t2_ros_bridge. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | BoosterSdkLocomotionBackend::Initialize( | Call, signature or argument list | Uses BoosterSdkLocomotionBackend::Initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkLocomotionBackend::Initialize |
| 14 | int domain_id, | Statement / continuation | Contributes int domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | const std::string& network_interface, | Statement / continuation | Contributes const std::string& network_interface, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | if(network_interface.empty()) | Branch, loop or handler | Controls the following block with if(network_interface.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | "SDK network interface is empty"; | Statement / continuation | Contributes "SDK network interface is empty"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | booster::robot::ChannelFactory::Instance()-&gt;Init( | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 28 | domain_id, | Statement / continuation | Contributes domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | network_interface | Statement / continuation | Contributes network_interface to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | client_.Init(); | Call, signature or argument list | Uses client_.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client_.Init |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | // Transport initialization must work before the robot is online. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | // Each RPC reports its own timeout/failure; discovery at startup must not | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | // permanently disable commands when the robot later returns. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | initialized_ = true; | Assignment / declaration | Sets or initializes state with initialized_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | walking_mode_ready_ = false; | Assignment / declaration | Sets or initializes state with walking_mode_ready_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | reason = "B1LocoClient transport initialized (robot availability checked by RPC)"; | Assignment / declaration | Sets or initializes state with reason = "B1LocoClient transport initialized (robot availability checked by RPC)";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | BoosterSdkLocomotionBackend::Ready() const | Call, signature or argument list | Uses BoosterSdkLocomotionBackend::Ready in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkLocomotionBackend::Ready |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | initialized_; | Statement / continuation | Contributes initialized_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | BoosterSdkLocomotionBackend::EnsureWalkingMode( | Call, signature or argument list | Uses BoosterSdkLocomotionBackend::EnsureWalkingMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkLocomotionBackend::EnsureWalkingMode |
| 55 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | if(!Ready()) | Branch, loop or handler | Controls the following block with if(!Ready()). | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | "SDK locomotion backend not ready"; | Statement / continuation | Contributes "SDK locomotion backend not ready"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | if(walking_mode_ready_) | Branch, loop or handler | Controls the following block with if(walking_mode_ready_). | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "walking mode already ready"; | Statement / continuation | Contributes "walking mode already ready"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | client_.ChangeMode( | Call, signature or argument list | Uses client_.ChangeMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client_.ChangeMode |
| 76 | booster::robot::RobotMode::kWalking | Statement / continuation | Contributes booster::robot::RobotMode::kWalking to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | if(rc != 0) | Branch, loop or handler | Controls the following block with if(rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | std::ostringstream stream; | Statement / continuation | Contributes std::ostringstream stream; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | stream | Statement / continuation | Contributes stream to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | &lt;&lt; "ChangeMode(kWalking) failed, rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ChangeMode(kWalking) failed, rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | &lt;&lt; rc; | JSX or markup | Contributes &lt;&lt; rc; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | reason = stream.str(); | Assignment / declaration | Sets or initializes state with reason = stream.str();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | walking_mode_ready_ = true; | Assignment / declaration | Sets or initializes state with walking_mode_ready_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | "walking mode ready"; | Statement / continuation | Contributes "walking mode ready"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | BoosterSdkLocomotionBackend::MoveCommand( | Call, signature or argument list | Uses BoosterSdkLocomotionBackend::MoveCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkLocomotionBackend::MoveCommand |
| 103 | double vx, | Statement / continuation | Contributes double vx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | double vy, | Statement / continuation | Contributes double vy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | double vyaw, | Statement / continuation | Contributes double vyaw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | !std::isfinite(vx) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 111 | !std::isfinite(vy) \|\| | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 112 | !std::isfinite(vyaw) | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 113 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | "non-finite velocity rejected"; | Statement / continuation | Contributes "non-finite velocity rejected"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | if(!Ready()) | Branch, loop or handler | Controls the following block with if(!Ready()). | Can change which calls and state updates execute. | Enclosing implementation |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | "SDK locomotion backend not ready"; | Statement / continuation | Contributes "SDK locomotion backend not ready"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | if(!EnsureWalkingMode(reason)) | Branch, loop or handler | Controls the following block with if(!EnsureWalkingMode(reason)). | Can change which calls and state updates execute. | Enclosing implementation |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | client_.MoveCommand( | Call, signature or argument list | Uses client_.MoveCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client_.MoveCommand |
| 136 | static_cast&lt;float&gt;(vx), | Call, signature or argument list | Uses float&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt; |
| 137 | static_cast&lt;float&gt;(vy), | Call, signature or argument list | Uses float&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt; |
| 138 | static_cast&lt;float&gt;(vyaw) | Call, signature or argument list | Uses float&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt; |
| 139 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | if(rc != 0) | Branch, loop or handler | Controls the following block with if(rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 142 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | std::ostringstream stream; | Statement / continuation | Contributes std::ostringstream stream; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | stream | Statement / continuation | Contributes stream to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | &lt;&lt; "MoveCommand failed, rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "MoveCommand failed, rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | &lt;&lt; rc; | JSX or markup | Contributes &lt;&lt; rc; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | reason = stream.str(); | Assignment / declaration | Sets or initializes state with reason = stream.str();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | std::ostringstream stream; | Statement / continuation | Contributes std::ostringstream stream; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | stream | Statement / continuation | Contributes stream to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | &lt;&lt; "MoveCommand submitted" | JSX or markup | Contributes &lt;&lt; "MoveCommand submitted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | &lt;&lt; " vx=" &lt;&lt; vx | Assignment / declaration | Sets or initializes state with &lt;&lt; " vx=" &lt;&lt; vx. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 159 | &lt;&lt; " vy=" &lt;&lt; vy | Assignment / declaration | Sets or initializes state with &lt;&lt; " vy=" &lt;&lt; vy. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 160 | &lt;&lt; " vyaw=" &lt;&lt; vyaw; | Assignment / declaration | Sets or initializes state with &lt;&lt; " vyaw=" &lt;&lt; vyaw;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | reason = stream.str(); | Assignment / declaration | Sets or initializes state with reason = stream.str();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | BoosterSdkLocomotionBackend::StopCommand( | Call, signature or argument list | Uses BoosterSdkLocomotionBackend::StopCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterSdkLocomotionBackend::StopCommand |
| 171 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | if(!Ready()) | Branch, loop or handler | Controls the following block with if(!Ready()). | Can change which calls and state updates execute. | Enclosing implementation |
| 175 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | "SDK locomotion backend not ready"; | Statement / continuation | Contributes "SDK locomotion backend not ready"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 180 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | * High-level Booster factory locomotion STOP. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | * Do not use: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 186 | *   LowCmd | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 187 | *   joint control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 188 | *   custom gait control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 189 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | * The existing Booster T2 project uses Move(0,0,0) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | * as its high-level stop path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 | const int32_t rc = | Statement / continuation | Contributes const int32_t rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | client_.Move( | Call, signature or argument list | Uses client_.Move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client_.Move |
| 195 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | 0.0F, | Statement / continuation | Contributes 0.0F, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | 0.0F | Statement / continuation | Contributes 0.0F to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | if(rc != 0) | Branch, loop or handler | Controls the following block with if(rc != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 201 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | std::ostringstream stream; | Statement / continuation | Contributes std::ostringstream stream; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | stream | Statement / continuation | Contributes stream to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | &lt;&lt; "Move(0,0,0) stop failed, rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "Move(0,0,0) stop failed, rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 206 | &lt;&lt; rc; | JSX or markup | Contributes &lt;&lt; rc; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | reason = stream.str(); | Assignment / declaration | Sets or initializes state with reason = stream.str();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | "high-level zero-velocity stop submitted"; | Statement / continuation | Contributes "high-level zero-velocity stop submitted"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 217 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | }  // namespace booster_t2_ros_bridge | Statement / continuation | Contributes } // namespace booster_t2_ros_bridge to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e221fe92b3be70"></a>

#### 10.128 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_actions_node.cpp

- Package and format booster_t2_ros_bridge · cpp · mode depends on caller. 92 lines.
- Role booster t2 actions node — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp](part_013.md#f-66a3cb02d1e10a), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/battery.hpp](part_013.md#f-2aae19e677d39b).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt](part_013.md#f-cc5d84dbd9a6df).

**Original source with line numbers**

```cpp
    1  #include <atomic>
    2  #include <chrono>
    3  #include <memory>
    4  #include <set>
    5  #include <string>
    6  #include "rclcpp/rclcpp.hpp"
    7  #include "sensor_msgs/msg/battery_state.hpp"
    8  #include "booster_interface/srv/rpc_service.hpp"
    9  #include "booster/idl/b1/BatteryState.h"
   10  #include "booster/robot/channel/channel_factory.hpp"
   11  #include "booster/robot/channel/channel_subscriber.hpp"
   12  #include "booster/robot/b1/b1_loco_client.hpp"
   13  #include "booster_t2_ros_bridge/action_payloads.hpp"
   14  #include "booster_t2_ros_bridge/battery.hpp"
   15  
   16  // Local ROS domain -> official SDK DDS domain. Only catalog APIs are exposed.
   17  // Also relays the SDK's battery (rt/battery_state, read-only) as sensor_msgs/BatteryState for the dashboard.
   18  class ActionsNode : public rclcpp::Node {
   19  public:
   20      ActionsNode() : Node("booster_t2_actions") {
   21          const auto iface = declare_parameter<std::string>("sdk_network_interface", "eth0");
   22          const auto domain = declare_parameter<int>("sdk_domain_id", 0);
   23          booster::robot::ChannelFactory::Instance()->Init(domain, iface);
   24          client_.Init();
   25          service_ = create_service<booster_interface::srv::RpcService>(
   26              "/booster_t2/actions/rpc", [this](
   27                  const std::shared_ptr<booster_interface::srv::RpcService::Request> req,
   28                  std::shared_ptr<booster_interface::srv::RpcService::Response> res) {
   29                  // Unsupported/model-dependent APIs and low-level control are excluded.
   30                  static const std::set<int64_t> allowed = {
   31                      2000, 2004, 2005, 2007, 2008, 2010, 2013, 2015, 2025, 2029, 2047, 2050
   32                  };
   33                  if (!allowed.count(req->msg.api_id)) {
   34                      res->msg.status = 400;
   35                      res->msg.body = "API is not in the T2 motion catalog";
   36                      return;
   37                  }
   38                  try {
   39                      if (!booster_t2_ros_bridge::valid_action_payload(req->msg.api_id, req->msg.body)) {
   40                          res->msg.status = 400;
   41                          res->msg.body = "Payload does not match an approved T2 action";
   42                          return;
   43                      }
   44                      booster::robot::Response response;
   45                      res->msg.status = client_.SendApiRequestWithResponse(
   46                          static_cast<booster::robot::b1::LocoApiId>(req->msg.api_id), req->msg.body, response);
   47                      res->msg.body = response.GetBody();
   48                      RCLCPP_INFO(get_logger(), "Motion API %ld: SDK rc=%ld", req->msg.api_id, res->msg.status);
   49                  } catch (const std::exception& e) {
   50                      res->msg.status = 500;
   51                      res->msg.body = e.what();
   52                  }
   53              });
   54          RCLCPP_INFO(get_logger(), "Motion SDK bridge ready: interface=%s SDK domain=%ld", iface.c_str(), domain);
   55          start_battery_relay();
   56      }
   57  private:
   58      // Read-only relay: SDK rt/battery_state -> ROS battery topic, at most kBatteryMaxHz.
   59      static constexpr double kBatteryMaxHz = 5.0;
   60      void start_battery_relay() {
   61          const auto topic = declare_parameter<std::string>("battery_topic", "/booster_t2/battery_state");
   62          battery_pub_ = create_publisher<sensor_msgs::msg::BatteryState>(topic, 10);
   63          battery_sub_ = std::make_unique<booster::robot::ChannelSubscriber<booster_interface::msg::BatteryState>>(
   64              "rt/battery_state", [this](const void* raw) {
   65                  const auto now_ns = std::chrono::steady_clock::now().time_since_epoch().count();
   66                  const auto min_gap_ns = static_cast<int64_t>(1e9 / kBatteryMaxHz);
   67                  if (now_ns - last_battery_ns_.load() < min_gap_ns) return;
   68                  last_battery_ns_.store(now_ns);
   69                  const auto* bat = static_cast<const booster_interface::msg::BatteryState*>(raw);
   70                  auto msg = booster_t2_ros_bridge::battery_to_ros(bat->voltage(), bat->current(), bat->soc());
   71                  msg.header.stamp = now();
   72                  battery_pub_->publish(msg);
   73                  if (!battery_seen_.exchange(true)) {
   74                      RCLCPP_INFO(get_logger(), "Battery relay: first rt/battery_state (soc %.1f %%, %.2f V)", bat->soc(), bat->voltage());
   75                  }
   76              });
   77          battery_sub_->InitChannel();
   78          RCLCPP_INFO(get_logger(), "Battery relay: SDK rt/battery_state -> %s", topic.c_str());
   79      }
   80      rclcpp::Publisher<sensor_msgs::msg::BatteryState>::SharedPtr battery_pub_;
   81      std::unique_ptr<booster::robot::ChannelSubscriber<booster_interface::msg::BatteryState>> battery_sub_;
   82      std::atomic<int64_t> last_battery_ns_{0};
   83      std::atomic<bool> battery_seen_{false};
   84      booster::robot::b1::B1LocoClient client_;
   85      rclcpp::Service<booster_interface::srv::RpcService>::SharedPtr service_;
   86  };
   87  int main(int argc, char** argv) {
   88      rclcpp::init(argc, argv);
   89      rclcpp::spin(std::make_shared<ActionsNode>());
   90      rclcpp::shutdown();
   91      return 0;
   92  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;atomic&gt; | Preprocessor directive | Applies #include &lt;atomic&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;set&gt; | Preprocessor directive | Applies #include &lt;set&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "rclcpp/rclcpp.hpp" | Preprocessor directive | Applies #include "rclcpp/rclcpp.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "sensor_msgs/msg/battery_state.hpp" | Preprocessor directive | Applies #include "sensor_msgs/msg/battery_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_interface/srv/rpc_service.hpp" | Preprocessor directive | Applies #include "booster_interface/srv/rpc_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster/idl/b1/BatteryState.h" | Preprocessor directive | Applies #include "booster/idl/b1/BatteryState.h" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "booster/robot/channel/channel_factory.hpp" | Preprocessor directive | Applies #include "booster/robot/channel/channel_factory.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 | #include "booster/robot/channel/channel_subscriber.hpp" | Preprocessor directive | Applies #include "booster/robot/channel/channel_subscriber.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 | #include "booster/robot/b1/b1_loco_client.hpp" | Preprocessor directive | Applies #include "booster/robot/b1/b1_loco_client.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 | #include "booster_t2_ros_bridge/action_payloads.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/action_payloads.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 14 | #include "booster_t2_ros_bridge/battery.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/battery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | // Local ROS domain -&gt; official SDK DDS domain. Only catalog APIs are exposed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | // Also relays the SDK's battery (rt/battery_state, read-only) as sensor_msgs/BatteryState for the dashboard. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | class ActionsNode : public rclcpp::Node { | Type, namespace or function declaration | Introduces class ActionsNode : public rclcpp::Node {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ActionsNode() : Node("booster_t2_actions") { | Call, signature or argument list | Uses ActionsNode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ActionsNode |
| 21 | const auto iface = declare_parameter&lt;std::string&gt;("sdk_network_interface", "eth0"); | Assignment / declaration | Sets or initializes state with const auto iface = declare_parameter&lt;std::string&gt;("sdk_network_interface", "eth0");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | const auto domain = declare_parameter&lt;int&gt;("sdk_domain_id", 0); | Assignment / declaration | Sets or initializes state with const auto domain = declare_parameter&lt;int&gt;("sdk_domain_id", 0);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | booster::robot::ChannelFactory::Instance()-&gt;Init(domain, iface); | Call, signature or argument list | Uses booster::robot::ChannelFactory::Instance in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::ChannelFactory::Instance |
| 24 | client_.Init(); | Call, signature or argument list | Uses client_.Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | client_.Init |
| 25 | service_ = create_service&lt;booster_interface::srv::RpcService&gt;( | Assignment / declaration | Sets or initializes state with service_ = create_service&lt;booster_interface::srv::RpcService&gt;(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | "/booster_t2/actions/rpc", [this]( | Statement / continuation | Contributes "/booster_t2/actions/rpc", [this]( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | const std::shared_ptr&lt;booster_interface::srv::RpcService::Request&gt; req, | Statement / continuation | Contributes const std::shared_ptr&lt;booster_interface::srv::RpcService::Request&gt; req, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | std::shared_ptr&lt;booster_interface::srv::RpcService::Response&gt; res) { | Statement / continuation | Contributes std::shared_ptr&lt;booster_interface::srv::RpcService::Response&gt; res) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | // Unsupported/model-dependent APIs and low-level control are excluded. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | static const std::set&lt;int64_t&gt; allowed = { | Assignment / declaration | Sets or initializes state with static const std::set&lt;int64_t&gt; allowed = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | 2000, 2004, 2005, 2007, 2008, 2010, 2013, 2015, 2025, 2029, 2047, 2050 | Statement / continuation | Contributes 2000, 2004, 2005, 2007, 2008, 2010, 2013, 2015, 2025, 2029, 2047, 2050 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | if (!allowed.count(req-&gt;msg.api_id)) { | Branch, loop or handler | Controls the following block with if (!allowed.count(req-&gt;msg.api_id)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | res-&gt;msg.status = 400; | Assignment / declaration | Sets or initializes state with res-&gt;msg.status = 400;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | res-&gt;msg.body = "API is not in the T2 motion catalog"; | Assignment / declaration | Sets or initializes state with res-&gt;msg.body = "API is not in the T2 motion catalog";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | try { | Branch, loop or handler | Controls the following block with try {. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | if (!booster_t2_ros_bridge::valid_action_payload(req-&gt;msg.api_id, req-&gt;msg.body)) { | Branch, loop or handler | Controls the following block with if (!booster_t2_ros_bridge::valid_action_payload(req-&gt;msg.api_id, req-&gt;msg.body)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | res-&gt;msg.status = 400; | Assignment / declaration | Sets or initializes state with res-&gt;msg.status = 400;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | res-&gt;msg.body = "Payload does not match an approved T2 action"; | Assignment / declaration | Sets or initializes state with res-&gt;msg.body = "Payload does not match an approved T2 action";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | booster::robot::Response response; | Statement / continuation | Contributes booster::robot::Response response; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | res-&gt;msg.status = client_.SendApiRequestWithResponse( | Assignment / declaration | Sets or initializes state with res-&gt;msg.status = client_.SendApiRequestWithResponse(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | static_cast&lt;booster::robot::b1::LocoApiId&gt;(req-&gt;msg.api_id), req-&gt;msg.body, response); | Call, signature or argument list | Uses booster::robot::b1::LocoApiId&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster::robot::b1::LocoApiId&gt; |
| 47 | res-&gt;msg.body = response.GetBody(); | Assignment / declaration | Sets or initializes state with res-&gt;msg.body = response.GetBody();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | RCLCPP_INFO(get_logger(), "Motion API %ld: SDK rc=%ld", req-&gt;msg.api_id, res-&gt;msg.status); | Assignment / declaration | Sets or initializes state with RCLCPP_INFO(get_logger(), "Motion API %ld: SDK rc=%ld", req-&gt;msg.api_id, res-&gt;msg.status);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | } catch (const std::exception& e) { | Call, signature or argument list | Uses catch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | catch |
| 50 | res-&gt;msg.status = 500; | Assignment / declaration | Sets or initializes state with res-&gt;msg.status = 500;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | res-&gt;msg.body = e.what(); | Assignment / declaration | Sets or initializes state with res-&gt;msg.body = e.what();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | RCLCPP_INFO(get_logger(), "Motion SDK bridge ready: interface=%s SDK domain=%ld", iface.c_str(), domain); | Assignment / declaration | Sets or initializes state with RCLCPP_INFO(get_logger(), "Motion SDK bridge ready: interface=%s SDK domain=%ld", iface.c_str(), domain);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | start_battery_relay(); | Call, signature or argument list | Uses start_battery_relay in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | start_battery_relay |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | // Read-only relay: SDK rt/battery_state -&gt; ROS battery topic, at most kBatteryMaxHz. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | static constexpr double kBatteryMaxHz = 5.0; | Assignment / declaration | Sets or initializes state with static constexpr double kBatteryMaxHz = 5.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | void start_battery_relay() { | Call, signature or argument list | Uses start_battery_relay in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | start_battery_relay |
| 61 | const auto topic = declare_parameter&lt;std::string&gt;("battery_topic", "/booster_t2/battery_state"); | Assignment / declaration | Sets or initializes state with const auto topic = declare_parameter&lt;std::string&gt;("battery_topic", "/booster_t2/battery_state");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | battery_pub_ = create_publisher&lt;sensor_msgs::msg::BatteryState&gt;(topic, 10); | Assignment / declaration | Sets or initializes state with battery_pub_ = create_publisher&lt;sensor_msgs::msg::BatteryState&gt;(topic, 10);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | battery_sub_ = std::make_unique&lt;booster::robot::ChannelSubscriber&lt;booster_interface::msg::BatteryState&gt;&gt;( | Assignment / declaration | Sets or initializes state with battery_sub_ = std::make_unique&lt;booster::robot::ChannelSubscriber&lt;booster_interface::msg::BatteryState&gt;&gt;(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | "rt/battery_state", [this](const void* raw) { | Statement / continuation | Contributes "rt/battery_state", [this](const void* raw) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | const auto now_ns = std::chrono::steady_clock::now().time_since_epoch().count(); | Assignment / declaration | Sets or initializes state with const auto now_ns = std::chrono::steady_clock::now().time_since_epoch().count();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | const auto min_gap_ns = static_cast&lt;int64_t&gt;(1e9 / kBatteryMaxHz); | Assignment / declaration | Sets or initializes state with const auto min_gap_ns = static_cast&lt;int64_t&gt;(1e9 / kBatteryMaxHz);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | if (now_ns - last_battery_ns_.load() &lt; min_gap_ns) return; | Branch, loop or handler | Controls the following block with if (now_ns - last_battery_ns_.load() &lt; min_gap_ns) return;. | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | last_battery_ns_.store(now_ns); | Call, signature or argument list | Uses last_battery_ns_.store in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | last_battery_ns_.store |
| 69 | const auto* bat = static_cast&lt;const booster_interface::msg::BatteryState*&gt;(raw); | Assignment / declaration | Sets or initializes state with const auto* bat = static_cast&lt;const booster_interface::msg::BatteryState*&gt;(raw);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | auto msg = booster_t2_ros_bridge::battery_to_ros(bat-&gt;voltage(), bat-&gt;current(), bat-&gt;soc()); | Assignment / declaration | Sets or initializes state with auto msg = booster_t2_ros_bridge::battery_to_ros(bat-&gt;voltage(), bat-&gt;current(), bat-&gt;soc());. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | msg.header.stamp = now(); | Assignment / declaration | Sets or initializes state with msg.header.stamp = now();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | battery_pub_-&gt;publish(msg); | Call, signature or argument list | Uses &gt;publish in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;publish |
| 73 | if (!battery_seen_.exchange(true)) { | Branch, loop or handler | Controls the following block with if (!battery_seen_.exchange(true)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | RCLCPP_INFO(get_logger(), "Battery relay: first rt/battery_state (soc %.1f %%, %.2f V)", bat-&gt;soc(), bat-&gt;voltage()); | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | battery_sub_-&gt;InitChannel(); | Call, signature or argument list | Uses &gt;InitChannel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;InitChannel |
| 78 | RCLCPP_INFO(get_logger(), "Battery relay: SDK rt/battery_state -&gt; %s", topic.c_str()); | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | rclcpp::Publisher&lt;sensor_msgs::msg::BatteryState&gt;::SharedPtr battery_pub_; | Statement / continuation | Contributes rclcpp::Publisher&lt;sensor_msgs::msg::BatteryState&gt;::SharedPtr battery_pub_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | std::unique_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_interface::msg::BatteryState&gt;&gt; battery_sub_; | Statement / continuation | Contributes std::unique_ptr&lt;booster::robot::ChannelSubscriber&lt;booster_interface::msg::BatteryState&gt;&gt; battery_sub_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | std::atomic&lt;int64_t&gt; last_battery_ns_{0}; | Statement / continuation | Contributes std::atomic&lt;int64_t&gt; last_battery_ns_{0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | std::atomic&lt;bool&gt; battery_seen_{false}; | Statement / continuation | Contributes std::atomic&lt;bool&gt; battery_seen_{false}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | booster::robot::b1::B1LocoClient client_; | Statement / continuation | Contributes booster::robot::b1::B1LocoClient client_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | rclcpp::Service&lt;booster_interface::srv::RpcService&gt;::SharedPtr service_; | Statement / continuation | Contributes rclcpp::Service&lt;booster_interface::srv::RpcService&gt;::SharedPtr service_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | int main(int argc, char** argv) { | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 88 | rclcpp::init(argc, argv); | Call, signature or argument list | Uses rclcpp::init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::init |
| 89 | rclcpp::spin(std::make_shared&lt;ActionsNode&gt;()); | Call, signature or argument list | Uses rclcpp::spin in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::spin |
| 90 | rclcpp::shutdown(); | Call, signature or argument list | Uses rclcpp::shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::shutdown |
| 91 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-8c3387c2814f12"></a>

#### 10.129 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_bridge_node.cpp

- Package and format booster_t2_ros_bridge · cpp · mode depends on caller. 258 lines.
- Role booster t2 bridge node — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_t2_wrapper.hpp](part_075.md#f-3993faa9c5616f), [Booster_T2/include/booster_t2/booster_t2_wrapper_formatter.hpp](part_075.md#f-f642e0f782461a).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <chrono>
    2  #include <cstdint>
    3  #include <functional>
    4  #include <memory>
    5  #include <string>
    6  
    7  #include "rclcpp/rclcpp.hpp"
    8  #include "std_msgs/msg/string.hpp"
    9  #include "std_srvs/srv/trigger.hpp"
   10  
   11  #include "booster_t2/booster_t2_wrapper.hpp"
   12  #include "booster_t2/booster_t2_wrapper_formatter.hpp"
   13  
   14  
   15  using namespace std::chrono_literals;
   16  
   17  
   18  namespace booster_t2_ros_bridge
   19  {
   20  
   21  
   22  class BoosterT2BridgeNode final
   23      : public rclcpp::Node
   24  {
   25  
   26  public:
   27  
   28      BoosterT2BridgeNode()
   29          : Node("booster_t2_bridge")
   30      {
   31          publish_period_ms_ =
   32              declare_parameter<int>(
   33                  "publish_period_ms",
   34                  500);
   35  
   36  
   37          if(publish_period_ms_ < 100)
   38          {
   39              publish_period_ms_ =
   40                  100;
   41          }
   42  
   43  
   44          /*
   45           * Section 34 is intentionally status-only.
   46           *
   47           * The wrapper is initialized without a physical robot
   48           * execution backend.
   49           */
   50          if(
   51              !wrapper_.Initialize(
   52                  "ros2-status-bridge"))
   53          {
   54              throw std::runtime_error(
   55                  "failed to initialize BoosterT2Wrapper");
   56          }
   57  
   58  
   59          booster_t2::WrapperCapabilities capabilities;
   60  
   61          capabilities.read_only_state =
   62              true;
   63  
   64          /*
   65           * Command capabilities are deliberately FALSE here.
   66           *
   67           * Section 34 does not expose motion/action ingress.
   68           */
   69          capabilities.posture =
   70              false;
   71  
   72          capabilities.locomotion =
   73              false;
   74  
   75          capabilities.builtin_action =
   76              false;
   77  
   78          capabilities.head =
   79              false;
   80  
   81          capabilities.gripper =
   82              false;
   83  
   84          capabilities.dexterous_hand =
   85              false;
   86  
   87  
   88          wrapper_.SetCapabilities(
   89              capabilities);
   90  
   91  
   92          /*
   93           * Execution remains disabled for the entire
   94           * Section 34 bridge.
   95           */
   96          wrapper_.SetExecutionEnabled(
   97              false);
   98  
   99  
  100          status_publisher_ =
  101              create_publisher<
  102                  std_msgs::msg::String>(
  103                      "/booster_t2/bridge/status",
  104                      10);
  105  
  106  
  107          capabilities_publisher_ =
  108              create_publisher<
  109                  std_msgs::msg::String>(
  110                      "/booster_t2/bridge/capabilities",
  111                      10);
  112  
  113  
  114          status_service_ =
  115              create_service<
  116                  std_srvs::srv::Trigger>(
  117                      "/booster_t2/bridge/get_status",
  118                      std::bind(
  119                          &BoosterT2BridgeNode::
  120                              HandleGetStatus,
  121                          this,
  122                          std::placeholders::_1,
  123                          std::placeholders::_2));
  124  
  125  
  126          timer_ =
  127              create_wall_timer(
  128                  std::chrono::milliseconds(
  129                      publish_period_ms_),
  130                  std::bind(
  131                      &BoosterT2BridgeNode::
  132                          PublishStatus,
  133                      this));
  134  
  135  
  136          RCLCPP_INFO(
  137              get_logger(),
  138              "Booster T2 ROS 2 status bridge started");
  139  
  140  
  141          RCLCPP_INFO(
  142              get_logger(),
  143              "robot command authority: NONE");
  144  
  145  
  146          RCLCPP_INFO(
  147              get_logger(),
  148              "execution enabled: false");
  149      }
  150  
  151  
  152  private:
  153  
  154      void PublishStatus()
  155      {
  156          std_msgs::msg::String status_message;
  157  
  158          status_message.data =
  159              booster_t2::BoosterT2WrapperFormatter::
  160                  FormatStatus(
  161                      wrapper_.Status());
  162  
  163  
  164          status_publisher_->publish(
  165              status_message);
  166  
  167  
  168          std_msgs::msg::String
  169              capabilities_message;
  170  
  171  
  172          capabilities_message.data =
  173              booster_t2::BoosterT2WrapperFormatter::
  174                  FormatCapabilities(
  175                      wrapper_.Capabilities());
  176  
  177  
  178          capabilities_publisher_->publish(
  179              capabilities_message);
  180      }
  181  
  182  
  183      void HandleGetStatus(
  184          const std::shared_ptr<
  185              std_srvs::srv::Trigger::Request>,
  186          std::shared_ptr<
  187              std_srvs::srv::Trigger::Response>
  188              response
  189      )
  190      {
  191          response->success =
  192              true;
  193  
  194  
  195          response->message =
  196              booster_t2::BoosterT2WrapperFormatter::
  197                  FormatStatus(
  198                      wrapper_.Status());
  199      }
  200  
  201  
  202      booster_t2::BoosterT2Wrapper
  203          wrapper_;
  204  
  205  
  206      int publish_period_ms_ =
  207          500;
  208  
  209  
  210      rclcpp::Publisher<
  211          std_msgs::msg::String>::SharedPtr
  212          status_publisher_;
  213  
  214  
  215      rclcpp::Publisher<
  216          std_msgs::msg::String>::SharedPtr
  217          capabilities_publisher_;
  218  
  219  
  220      rclcpp::Service<
  221          std_srvs::srv::Trigger>::SharedPtr
  222          status_service_;
  223  
  224  
  225      rclcpp::TimerBase::SharedPtr
  226          timer_;
  227  
  228  };
  229  
  230  
  231  }
  232  
  233  
  234  int main(
  235      int argc,
  236      char** argv
  237  )
  238  {
  239      rclcpp::init(
  240          argc,
  241          argv);
  242  
  243  
  244      auto node =
  245          std::make_shared<
  246              booster_t2_ros_bridge::
  247                  BoosterT2BridgeNode>();
  248  
  249  
  250      rclcpp::spin(
  251          node);
  252  
  253  
  254      rclcpp::shutdown();
  255  
  256  
  257      return 0;
  258  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;functional&gt; | Preprocessor directive | Applies #include &lt;functional&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include "rclcpp/rclcpp.hpp" | Preprocessor directive | Applies #include "rclcpp/rclcpp.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "std_msgs/msg/string.hpp" | Preprocessor directive | Applies #include "std_msgs/msg/string.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "std_srvs/srv/trigger.hpp" | Preprocessor directive | Applies #include "std_srvs/srv/trigger.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | #include "booster_t2/booster_t2_wrapper.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 | #include "booster_t2/booster_t2_wrapper_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | using namespace std::chrono_literals; | Type, namespace or function declaration | Introduces using namespace std::chrono_literals;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | namespace booster_t2_ros_bridge | Type, namespace or function declaration | Introduces namespace booster_t2_ros_bridge. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | class BoosterT2BridgeNode final | Type, namespace or function declaration | Introduces class BoosterT2BridgeNode final. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | : public rclcpp::Node | Statement / continuation | Contributes : public rclcpp::Node to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | BoosterT2BridgeNode() | Call, signature or argument list | Uses BoosterT2BridgeNode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2BridgeNode |
| 29 | : Node("booster_t2_bridge") | Call, signature or argument list | Uses Node in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Node |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | publish_period_ms_ = | Statement / continuation | Contributes publish_period_ms_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | declare_parameter&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 33 | "publish_period_ms", | Statement / continuation | Contributes "publish_period_ms", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | 500); | Statement / continuation | Contributes 500); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | if(publish_period_ms_ &lt; 100) | Branch, loop or handler | Controls the following block with if(publish_period_ms_ &lt; 100). | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | publish_period_ms_ = | Statement / continuation | Contributes publish_period_ms_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | 100; | Statement / continuation | Contributes 100; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | * Section 34 is intentionally status-only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | * The wrapper is initialized without a physical robot | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | * execution backend. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | !wrapper_.Initialize( | Call, signature or argument list | Uses wrapper_.Initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.Initialize |
| 52 | "ros2-status-bridge")) | Statement / continuation | Contributes "ros2-status-bridge")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | throw std::runtime_error( | Control transfer | Executes throw std::runtime_error( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | "failed to initialize BoosterT2Wrapper"); | Statement / continuation | Contributes "failed to initialize BoosterT2Wrapper"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | booster_t2::WrapperCapabilities capabilities; | Statement / continuation | Contributes booster_t2::WrapperCapabilities capabilities; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | capabilities.read_only_state = | Statement / continuation | Contributes capabilities.read_only_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | * Command capabilities are deliberately FALSE here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | * Section 34 does not expose motion/action ingress. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | capabilities.posture = | Statement / continuation | Contributes capabilities.posture = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | capabilities.locomotion = | Statement / continuation | Contributes capabilities.locomotion = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | capabilities.builtin_action = | Statement / continuation | Contributes capabilities.builtin_action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | capabilities.head = | Statement / continuation | Contributes capabilities.head = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | capabilities.gripper = | Statement / continuation | Contributes capabilities.gripper = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | capabilities.dexterous_hand = | Statement / continuation | Contributes capabilities.dexterous_hand = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | wrapper_.SetCapabilities( | Call, signature or argument list | Uses wrapper_.SetCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.SetCapabilities |
| 89 | capabilities); | Statement / continuation | Contributes capabilities); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | * Execution remains disabled for the entire | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | * Section 34 bridge. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | wrapper_.SetExecutionEnabled( | Call, signature or argument list | Uses wrapper_.SetExecutionEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.SetExecutionEnabled |
| 97 | false); | Statement / continuation | Contributes false); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | status_publisher_ = | Statement / continuation | Contributes status_publisher_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | create_publisher&lt; | Statement / continuation | Contributes create_publisher&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | std_msgs::msg::String&gt;( | Call, signature or argument list | Uses std_msgs::msg::String&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std_msgs::msg::String&gt; |
| 103 | "/booster_t2/bridge/status", | Statement / continuation | Contributes "/booster_t2/bridge/status", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | 10); | Statement / continuation | Contributes 10); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | capabilities_publisher_ = | Statement / continuation | Contributes capabilities_publisher_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | create_publisher&lt; | Statement / continuation | Contributes create_publisher&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | std_msgs::msg::String&gt;( | Call, signature or argument list | Uses std_msgs::msg::String&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std_msgs::msg::String&gt; |
| 110 | "/booster_t2/bridge/capabilities", | Statement / continuation | Contributes "/booster_t2/bridge/capabilities", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | 10); | Statement / continuation | Contributes 10); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | status_service_ = | Statement / continuation | Contributes status_service_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | create_service&lt; | Statement / continuation | Contributes create_service&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | std_srvs::srv::Trigger&gt;( | Call, signature or argument list | Uses std_srvs::srv::Trigger&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std_srvs::srv::Trigger&gt; |
| 117 | "/booster_t2/bridge/get_status", | Statement / continuation | Contributes "/booster_t2/bridge/get_status", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | std::bind( | Call, signature or argument list | Uses std::bind in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::bind |
| 119 | &BoosterT2BridgeNode:: | Statement / continuation | Contributes &BoosterT2BridgeNode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | HandleGetStatus, | Statement / continuation | Contributes HandleGetStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | this, | Statement / continuation | Contributes this, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | std::placeholders::_1, | Statement / continuation | Contributes std::placeholders::_1, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | std::placeholders::_2)); | Statement / continuation | Contributes std::placeholders::_2)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | timer_ = | Statement / continuation | Contributes timer_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | create_wall_timer( | Call, signature or argument list | Uses create_wall_timer in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | create_wall_timer |
| 128 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 129 | publish_period_ms_), | Statement / continuation | Contributes publish_period_ms_), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | std::bind( | Call, signature or argument list | Uses std::bind in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::bind |
| 131 | &BoosterT2BridgeNode:: | Statement / continuation | Contributes &BoosterT2BridgeNode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | PublishStatus, | Statement / continuation | Contributes PublishStatus, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | this)); | Statement / continuation | Contributes this)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 137 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 138 | "Booster T2 ROS 2 status bridge started"); | Statement / continuation | Contributes "Booster T2 ROS 2 status bridge started"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 142 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 143 | "robot command authority: NONE"); | Statement / continuation | Contributes "robot command authority: NONE"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 147 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 148 | "execution enabled: false"); | Statement / continuation | Contributes "execution enabled: false"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | void PublishStatus() | Call, signature or argument list | Uses PublishStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PublishStatus |
| 155 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | std_msgs::msg::String status_message; | Statement / continuation | Contributes std_msgs::msg::String status_message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | status_message.data = | Statement / continuation | Contributes status_message.data = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | booster_t2::BoosterT2WrapperFormatter:: | Statement / continuation | Contributes booster_t2::BoosterT2WrapperFormatter:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | FormatStatus( | Call, signature or argument list | Uses FormatStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatStatus |
| 161 | wrapper_.Status()); | Call, signature or argument list | Uses wrapper_.Status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.Status |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | status_publisher_-&gt;publish( | Call, signature or argument list | Uses &gt;publish in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;publish |
| 165 | status_message); | Statement / continuation | Contributes status_message); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | std_msgs::msg::String | Statement / continuation | Contributes std_msgs::msg::String to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | capabilities_message; | Statement / continuation | Contributes capabilities_message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | capabilities_message.data = | Statement / continuation | Contributes capabilities_message.data = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | booster_t2::BoosterT2WrapperFormatter:: | Statement / continuation | Contributes booster_t2::BoosterT2WrapperFormatter:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | FormatCapabilities( | Call, signature or argument list | Uses FormatCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatCapabilities |
| 175 | wrapper_.Capabilities()); | Call, signature or argument list | Uses wrapper_.Capabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.Capabilities |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | capabilities_publisher_-&gt;publish( | Call, signature or argument list | Uses &gt;publish in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;publish |
| 179 | capabilities_message); | Statement / continuation | Contributes capabilities_message); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | void HandleGetStatus( | Call, signature or argument list | Uses HandleGetStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandleGetStatus |
| 184 | const std::shared_ptr&lt; | Statement / continuation | Contributes const std::shared_ptr&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | std_srvs::srv::Trigger::Request&gt;, | Statement / continuation | Contributes std_srvs::srv::Trigger::Request&gt;, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | std::shared_ptr&lt; | Statement / continuation | Contributes std::shared_ptr&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | std_srvs::srv::Trigger::Response&gt; | Statement / continuation | Contributes std_srvs::srv::Trigger::Response&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | response | Statement / continuation | Contributes response to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | response-&gt;success = | Statement / continuation | Contributes response-&gt;success = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | response-&gt;message = | Statement / continuation | Contributes response-&gt;message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | booster_t2::BoosterT2WrapperFormatter:: | Statement / continuation | Contributes booster_t2::BoosterT2WrapperFormatter:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | FormatStatus( | Call, signature or argument list | Uses FormatStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatStatus |
| 198 | wrapper_.Status()); | Call, signature or argument list | Uses wrapper_.Status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.Status |
| 199 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | booster_t2::BoosterT2Wrapper | Statement / continuation | Contributes booster_t2::BoosterT2Wrapper to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | wrapper_; | Statement / continuation | Contributes wrapper_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | int publish_period_ms_ = | Statement / continuation | Contributes int publish_period_ms_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | 500; | Statement / continuation | Contributes 500; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | rclcpp::Publisher&lt; | Statement / continuation | Contributes rclcpp::Publisher&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | std_msgs::msg::String&gt;::SharedPtr | Statement / continuation | Contributes std_msgs::msg::String&gt;::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | status_publisher_; | Statement / continuation | Contributes status_publisher_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | rclcpp::Publisher&lt; | Statement / continuation | Contributes rclcpp::Publisher&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | std_msgs::msg::String&gt;::SharedPtr | Statement / continuation | Contributes std_msgs::msg::String&gt;::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | capabilities_publisher_; | Statement / continuation | Contributes capabilities_publisher_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | rclcpp::Service&lt; | Statement / continuation | Contributes rclcpp::Service&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | std_srvs::srv::Trigger&gt;::SharedPtr | Statement / continuation | Contributes std_srvs::srv::Trigger&gt;::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | status_service_; | Statement / continuation | Contributes status_service_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | rclcpp::TimerBase::SharedPtr | Statement / continuation | Contributes rclcpp::TimerBase::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | timer_; | Statement / continuation | Contributes timer_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 235 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | char** argv | Statement / continuation | Contributes char** argv to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | rclcpp::init( | Call, signature or argument list | Uses rclcpp::init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::init |
| 240 | argc, | Statement / continuation | Contributes argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | argv); | Statement / continuation | Contributes argv); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | auto node = | Statement / continuation | Contributes auto node = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | std::make_shared&lt; | Statement / continuation | Contributes std::make_shared&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | booster_t2_ros_bridge:: | Statement / continuation | Contributes booster_t2_ros_bridge:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | BoosterT2BridgeNode&gt;(); | Call, signature or argument list | Uses BoosterT2BridgeNode&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2BridgeNode&gt; |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | rclcpp::spin( | Call, signature or argument list | Uses rclcpp::spin in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::spin |
| 251 | node); | Statement / continuation | Contributes node); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | rclcpp::shutdown(); | Call, signature or argument list | Uses rclcpp::shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::shutdown |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 258 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-281eb044a9596a"></a>

#### 10.130 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/booster_t2_teleop_node.cpp

- Package and format booster_t2_ros_bridge · cpp · mode depends on caller. 665 lines.
- Role booster t2 teleop node — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_t2_wrapper.hpp](part_075.md#f-3993faa9c5616f), [Booster_T2/include/booster_t2/booster_t2_wrapper_formatter.hpp](part_075.md#f-f642e0f782461a), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp](part_013.md#f-9197a42ddb02a5), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp](#f-dcc9d612853e01), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp](#f-f938f3c6efdbf3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <chrono>
    2  #include <cstdint>
    3  #include <functional>
    4  #include <memory>
    5  #include <string>
    6  
    7  #include "geometry_msgs/msg/twist.hpp"
    8  #include "rclcpp/rclcpp.hpp"
    9  #include "std_msgs/msg/bool.hpp"
   10  #include "std_msgs/msg/string.hpp"
   11  
   12  #include "booster_t2/booster_t2_wrapper.hpp"
   13  #include "booster_t2/booster_t2_wrapper_formatter.hpp"
   14  
   15  #include "booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp"
   16  #include "booster_t2_ros_bridge/ros_teleop_core.hpp"
   17  #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp"
   18  
   19  
   20  using namespace std::chrono_literals;
   21  
   22  
   23  namespace booster_t2_ros_bridge
   24  {
   25  
   26  
   27  class BoosterT2TeleopNode final
   28      : public rclcpp::Node
   29  {
   30  
   31  public:
   32  
   33      BoosterT2TeleopNode()
   34          : Node(
   35                "booster_t2_teleop"),
   36            teleop_core_(
   37                static_cast<std::uint32_t>(
   38                    declare_parameter<int>(
   39                        "watchdog_ms",
   40                        500)))
   41      {
   42          const bool sdk_backend_enabled =
   43              declare_parameter<bool>(
   44                  "sdk_backend_enabled",
   45                  false
   46              );
   47  
   48          physical_execution_enabled_ =
   49              declare_parameter<bool>(
   50                  "physical_execution_enabled",
   51                  false
   52              );
   53  
   54  
   55          const int sdk_domain_id =
   56              declare_parameter<int>(
   57                  "sdk_domain_id",
   58                  0
   59              );
   60  
   61          const std::string sdk_network_interface =
   62              declare_parameter<std::string>(
   63                  "sdk_network_interface",
   64                  ""
   65              );
   66  
   67          wrapper_.Initialize(
   68              "ros2-teleop-dry-run");
   69  
   70  
   71          booster_t2::WrapperCapabilities
   72              capabilities;
   73  
   74  
   75          capabilities.read_only_state =
   76              true;
   77  
   78          capabilities.locomotion =
   79              true;
   80  
   81  
   82          wrapper_.SetCapabilities(
   83              capabilities);
   84  
   85          /*
   86           * SDK_LOCOMOTION_BACKEND_BOUND
   87           *
   88           * The real official SDK backend is now structurally connected.
   89           *
   90           * The official SDK locomotion backend is registered here.
   91           *
   92           * Registration alone grants no motion authority. Physical execution
   93           * requires the explicit master enable, a ready SDK backend, and the
   94           * per-command execution gate below.
   95           */
   96          wrapper_.SetBackend(
   97              booster_t2::WrapperOperation::LOCOMOTION,
   98              [this](
   99                  const booster_t2::WrapperOperationRequest& request,
  100                  std::string& reason
  101              )
  102              {
  103                  return
  104                      sdk_locomotion_backend_.MoveCommand(
  105                          request.value_a,
  106                          request.value_b,
  107                          request.value_c,
  108                          reason
  109                      );
  110              }
  111          );
  112  
  113          /*
  114           * SDK_STOP_BACKEND_BOUND
  115           *
  116           * Register the official high-level zero-velocity STOP path.
  117           *
  118           * Registration alone does not permit physical execution.
  119           */
  120          wrapper_.SetBackend(
  121              booster_t2::WrapperOperation::STOP,
  122              [this](
  123                  const booster_t2::WrapperOperationRequest&,
  124                  std::string& reason
  125              )
  126              {
  127                  return
  128                      sdk_locomotion_backend_.StopCommand(
  129                          reason
  130                      );
  131              }
  132          );
  133  
  134  
  135          /*
  136           * SDK_BACKEND_OPTIONAL_INITIALIZATION
  137           *
  138           * This only initializes the official Booster SDK transport.
  139           * It does NOT grant physical execution authority.
  140           *
  141           * Default:
  142           *   sdk_backend_enabled = false
  143           */
  144          if(sdk_backend_enabled)
  145          {
  146              std::string sdk_reason;
  147  
  148              sdk_backend_ready_ =
  149                  sdk_locomotion_backend_.Initialize(
  150                      sdk_domain_id,
  151                      sdk_network_interface,
  152                      sdk_reason
  153                  );
  154  
  155              if(sdk_backend_ready_)
  156              {
  157                  RCLCPP_INFO(
  158                      get_logger(),
  159                      "Booster SDK locomotion backend ready: %s",
  160                      sdk_reason.c_str()
  161                  );
  162              }
  163              else
  164              {
  165                  RCLCPP_ERROR(
  166                      get_logger(),
  167                      "Booster SDK locomotion backend unavailable: %s",
  168                      sdk_reason.c_str()
  169                  );
  170              }
  171          }
  172          else
  173          {
  174              sdk_backend_ready_ =
  175                  false;
  176  
  177              RCLCPP_INFO(
  178                  get_logger(),
  179                  "Booster SDK locomotion backend initialization: disabled"
  180              );
  181          }
  182  
  183  
  184  
  185  
  186          /*
  187           * Important:
  188           *
  189           * Section 35 software acceptance does NOT enable
  190           * physical execution.
  191           */
  192          wrapper_.SetExecutionEnabled(
  193              physical_execution_enabled_ &&
  194              sdk_backend_ready_
  195          );
  196  
  197  
  198          wrapper_.SetApplicationState(
  199              booster_t2::ApplicationState::READY,
  200              "ROS 2 teleop ready");
  201  
  202  
  203          wrapper_.SetApplicationState(
  204              booster_t2::ApplicationState::ACTIVE,
  205              "ROS 2 teleop active");
  206  
  207  
  208          cmd_vel_subscriber_ =
  209              create_subscription<
  210                  geometry_msgs::msg::Twist>(
  211                      "/booster_t2/teleop/cmd_vel",
  212                      10,
  213                      std::bind(
  214                          &BoosterT2TeleopNode::
  215                              HandleCmdVel,
  216                          this,
  217                          std::placeholders::_1));
  218  
  219  
  220          deadman_subscriber_ =
  221              create_subscription<
  222                  std_msgs::msg::Bool>(
  223                      "/booster_t2/teleop/deadman",
  224                      10,
  225                      std::bind(
  226                          &BoosterT2TeleopNode::
  227                              HandleDeadman,
  228                          this,
  229                          std::placeholders::_1));
  230  
  231  
  232          execute_subscriber_ =
  233              create_subscription<
  234                  std_msgs::msg::Bool>(
  235                      "/booster_t2/teleop/execute_enable",
  236                      10,
  237                      std::bind(
  238                          &BoosterT2TeleopNode::
  239                              HandleExecuteRequest,
  240                          this,
  241                          std::placeholders::_1));
  242  
  243  
  244          status_publisher_ =
  245              create_publisher<
  246                  std_msgs::msg::String>(
  247                      "/booster_t2/teleop/status",
  248                      10);
  249  
  250  
  251          watchdog_timer_ =
  252              create_wall_timer(
  253                  100ms,
  254                  std::bind(
  255                      &BoosterT2TeleopNode::
  256                          HandleWatchdog,
  257                      this));
  258  
  259  
  260          PublishDecision(
  261              teleop_core_.CurrentDecision());
  262  
  263  
  264          RCLCPP_INFO(
  265              get_logger(),
  266              "Booster T2 ROS 2 teleop started");
  267  
  268  
  269          RCLCPP_INFO(
  270              get_logger(),
  271              "physical SDK execution: %s",
  272              (
  273                  physical_execution_enabled_ &&
  274                  sdk_backend_ready_
  275              )
  276                  ? "enabled"
  277                  : "disabled"
  278          );
  279  
  280  
  281          RCLCPP_INFO(
  282              get_logger(),
  283              "vx limit: %.2f m/s",
  284              RosTeleopCore::kMaxVx);
  285  
  286  
  287          RCLCPP_INFO(
  288              get_logger(),
  289              "vy limit: %.2f m/s",
  290              RosTeleopCore::kMaxVy);
  291  
  292  
  293          RCLCPP_INFO(
  294              get_logger(),
  295              "vyaw limit: %.2f rad/s",
  296              RosTeleopCore::kMaxVyaw);
  297      }
  298  
  299  
  300  private:
  301  
  302      void RequestPhysicalStop(
  303          const char* source
  304      )
  305      {
  306          /*
  307           * Fail-closed physical stop helper.
  308           *
  309           * If real SDK execution has not been explicitly enabled, there is
  310           * nothing physical to dispatch here.
  311           */
  312          if(
  313              !physical_execution_enabled_ ||
  314              !sdk_backend_ready_ ||
  315              !physical_motion_active_
  316          )
  317          {
  318              return;
  319          }
  320  
  321          booster_t2::WrapperOperationRequest
  322              request;
  323  
  324          request.operation =
  325              booster_t2::WrapperOperation::STOP;
  326  
  327          /*
  328           * STOP must actually execute when physical operation is armed.
  329           * The wrapper itself still requires execution_enabled_.
  330           */
  331          request.execute =
  332              true;
  333  
  334          const auto result =
  335              wrapper_.Request(
  336                  request);
  337  
  338          if(!result.accepted)
  339          {
  340              RCLCPP_ERROR(
  341                  get_logger(),
  342                  "physical STOP rejected from %s: %s",
  343                  source,
  344                  result.reason.c_str()
  345              );
  346  
  347              return;
  348          }
  349  
  350          if(result.executed)
  351          {
  352              physical_motion_active_ =
  353                  false;
  354  
  355              RCLCPP_WARN(
  356                  get_logger(),
  357                  "physical STOP executed from %s",
  358                  source
  359              );
  360          }
  361          else
  362          {
  363              RCLCPP_WARN(
  364                  get_logger(),
  365                  "physical STOP accepted but not executed from %s: %s",
  366                  source,
  367                  result.reason.c_str()
  368              );
  369          }
  370      }
  371  
  372  
  373      void HandleCmdVel(
  374          const geometry_msgs::msg::Twist::SharedPtr
  375              message
  376      )
  377      {
  378          RosTeleopCommand command;
  379  
  380  
  381          command.vx =
  382              message->linear.x;
  383  
  384  
  385          command.vy =
  386              message->linear.y;
  387  
  388  
  389          command.vyaw =
  390              message->angular.z;
  391  
  392  
  393          auto decision =
  394              teleop_core_.AcceptCommand(
  395                  command);
  396  
  397  
  398          if(
  399              decision.valid &&
  400              !decision.stop_required)
  401          {
  402              booster_t2::WrapperOperationRequest
  403                  request;
  404  
  405  
  406              request.operation =
  407                  booster_t2::WrapperOperation::
  408                      LOCOMOTION;
  409  
  410  
  411              request.value_a =
  412                  decision.command.vx;
  413  
  414  
  415              request.value_b =
  416                  decision.command.vy;
  417  
  418  
  419              request.value_c =
  420                  decision.command.vyaw;
  421  
  422  
  423              request.duration_ms =
  424                  1000;
  425  
  426  
  427              /*
  428               * Physical execution authority is fail-closed.
  429               *
  430               * Every condition below must be true before the wrapper may
  431               * dispatch this velocity command to B1LocoClient::MoveCommand().
  432               *
  433               * The physical_execution_enabled parameter defaults to false.
  434               */
  435              request.execute =
  436                  physical_execution_enabled_ &&
  437                  sdk_backend_ready_ &&
  438                  decision.valid &&
  439                  !decision.stop_required &&
  440                  decision.deadman &&
  441                  decision.execute_requested &&
  442                  decision.watchdog_ok &&
  443                  decision.finite &&
  444                  decision.limits_ok;
  445  
  446  
  447              const auto wrapper_result =
  448                  wrapper_.Request(
  449                      request);
  450  
  451  
  452              if(wrapper_result.executed)
  453              {
  454                  physical_motion_active_ =
  455                      true;
  456              }
  457  
  458  
  459              if(!wrapper_result.accepted)
  460              {
  461                  decision.valid =
  462                      false;
  463  
  464  
  465                  decision.stop_required =
  466                      true;
  467  
  468  
  469                  decision.command =
  470                      RosTeleopCommand{};
  471  
  472  
  473                  decision.reason =
  474                      std::string(
  475                          "WRAPPER_REJECTED:") +
  476                      wrapper_result.reason;
  477              }
  478          }
  479  
  480  
  481          PublishDecision(
  482              decision);
  483      }
  484  
  485  
  486      void HandleDeadman(
  487          const std_msgs::msg::Bool::SharedPtr
  488              message
  489      )
  490      {
  491          teleop_core_.SetDeadman(
  492              message->data);
  493  
  494          /*
  495           * AUTO_STOP_DEADMAN_RELEASE
  496           */
  497          if(!message->data)
  498          {
  499              RequestPhysicalStop(
  500                  "deadman release"
  501              );
  502          }
  503  
  504  
  505  
  506          PublishDecision(
  507              teleop_core_.CurrentDecision());
  508      }
  509  
  510  
  511      void HandleExecuteRequest(
  512          const std_msgs::msg::Bool::SharedPtr
  513              message
  514      )
  515      {
  516          teleop_core_.SetExecuteRequested(
  517              message->data);
  518  
  519          /*
  520           * AUTO_STOP_EXECUTE_DISABLE
  521           */
  522          if(!message->data)
  523          {
  524              RequestPhysicalStop(
  525                  "execute request disabled"
  526              );
  527          }
  528  
  529  
  530  
  531          PublishDecision(
  532              teleop_core_.CurrentDecision());
  533      }
  534  
  535  
  536      void HandleWatchdog()
  537      {
  538          /*
  539           * Evaluate the stale-command watchdog and always publish
  540           * the current decision.
  541           *
  542           * Continuous status publication is intentional:
  543           *
  544           * - late ROS subscribers immediately receive current state
  545           * - the dashboard can attach at any time
  546           * - status does not depend on subscribing before an event
  547           */
  548          const auto current =
  549              teleop_core_.EvaluateWatchdog();
  550  
  551          /*
  552           * AUTO_STOP_WATCHDOG
  553           */
  554          if(
  555              current.stop_required &&
  556              current.reason == "WATCHDOG_TIMEOUT"
  557          )
  558          {
  559              RequestPhysicalStop(
  560                  "watchdog timeout"
  561              );
  562          }
  563  
  564  
  565  
  566          PublishDecision(
  567              current);
  568      }
  569  
  570  
  571      void PublishDecision(
  572          const RosTeleopDecision& decision
  573      )
  574      {
  575          std_msgs::msg::String message;
  576  
  577  
  578          message.data =
  579              RosTeleopFormatter::
  580                  FormatDecision(
  581                      decision);
  582  
  583  
  584          status_publisher_->publish(
  585              message);
  586      }
  587  
  588  
  589      BoosterSdkLocomotionBackend
  590          sdk_locomotion_backend_;
  591  
  592  
  593      bool sdk_backend_ready_ =
  594          false;
  595  
  596      bool physical_execution_enabled_ =
  597          false;
  598  
  599  
  600      bool physical_motion_active_ =
  601          false;
  602  
  603  
  604      booster_t2::BoosterT2Wrapper
  605          wrapper_;
  606  
  607  
  608      RosTeleopCore
  609          teleop_core_;
  610  
  611  
  612      rclcpp::Subscription<
  613          geometry_msgs::msg::Twist>::SharedPtr
  614          cmd_vel_subscriber_;
  615  
  616  
  617      rclcpp::Subscription<
  618          std_msgs::msg::Bool>::SharedPtr
  619          deadman_subscriber_;
  620  
  621  
  622      rclcpp::Subscription<
  623          std_msgs::msg::Bool>::SharedPtr
  624          execute_subscriber_;
  625  
  626  
  627      rclcpp::Publisher<
  628          std_msgs::msg::String>::SharedPtr
  629          status_publisher_;
  630  
  631  
  632      rclcpp::TimerBase::SharedPtr
  633          watchdog_timer_;
  634  
  635  };
  636  
  637  
  638  }
  639  
  640  
  641  int main(
  642      int argc,
  643      char** argv
  644  )
  645  {
  646      rclcpp::init(
  647          argc,
  648          argv);
  649  
  650  
  651      auto node =
  652          std::make_shared<
  653              booster_t2_ros_bridge::
  654                  BoosterT2TeleopNode>();
  655  
  656  
  657      rclcpp::spin(
  658          node);
  659  
  660  
  661      rclcpp::shutdown();
  662  
  663  
  664      return 0;
  665  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;cstdint&gt; | Preprocessor directive | Applies #include &lt;cstdint&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;functional&gt; | Preprocessor directive | Applies #include &lt;functional&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include "geometry_msgs/msg/twist.hpp" | Preprocessor directive | Applies #include "geometry_msgs/msg/twist.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "rclcpp/rclcpp.hpp" | Preprocessor directive | Applies #include "rclcpp/rclcpp.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "std_msgs/msg/bool.hpp" | Preprocessor directive | Applies #include "std_msgs/msg/bool.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "std_msgs/msg/string.hpp" | Preprocessor directive | Applies #include "std_msgs/msg/string.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | #include "booster_t2/booster_t2_wrapper.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 13 | #include "booster_t2/booster_t2_wrapper_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | #include "booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/booster_sdk_locomotion_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 16 | #include "booster_t2_ros_bridge/ros_teleop_core.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/ros_teleop_core.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 17 | #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | using namespace std::chrono_literals; | Type, namespace or function declaration | Introduces using namespace std::chrono_literals;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | namespace booster_t2_ros_bridge | Type, namespace or function declaration | Introduces namespace booster_t2_ros_bridge. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | class BoosterT2TeleopNode final | Type, namespace or function declaration | Introduces class BoosterT2TeleopNode final. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 28 | : public rclcpp::Node | Statement / continuation | Contributes : public rclcpp::Node to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | BoosterT2TeleopNode() | Call, signature or argument list | Uses BoosterT2TeleopNode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2TeleopNode |
| 34 | : Node( | Call, signature or argument list | Uses Node in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Node |
| 35 | "booster_t2_teleop"), | Statement / continuation | Contributes "booster_t2_teleop"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | teleop_core_( | Call, signature or argument list | Uses teleop_core_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop_core_ |
| 37 | static_cast&lt;std::uint32_t&gt;( | Call, signature or argument list | Uses std::uint32_t&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::uint32_t&gt; |
| 38 | declare_parameter&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 39 | "watchdog_ms", | Statement / continuation | Contributes "watchdog_ms", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | 500))) | Statement / continuation | Contributes 500))) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | const bool sdk_backend_enabled = | Statement / continuation | Contributes const bool sdk_backend_enabled = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | declare_parameter&lt;bool&gt;( | Call, signature or argument list | Uses bool&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | bool&gt; |
| 44 | "sdk_backend_enabled", | Statement / continuation | Contributes "sdk_backend_enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | physical_execution_enabled_ = | Statement / continuation | Contributes physical_execution_enabled_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | declare_parameter&lt;bool&gt;( | Call, signature or argument list | Uses bool&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | bool&gt; |
| 50 | "physical_execution_enabled", | Statement / continuation | Contributes "physical_execution_enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | const int sdk_domain_id = | Statement / continuation | Contributes const int sdk_domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | declare_parameter&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 57 | "sdk_domain_id", | Statement / continuation | Contributes "sdk_domain_id", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | 0 | Statement / continuation | Contributes 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | const std::string sdk_network_interface = | Statement / continuation | Contributes const std::string sdk_network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | declare_parameter&lt;std::string&gt;( | Call, signature or argument list | Uses std::string&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string&gt; |
| 63 | "sdk_network_interface", | Statement / continuation | Contributes "sdk_network_interface", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "" | Statement / continuation | Contributes "" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | wrapper_.Initialize( | Call, signature or argument list | Uses wrapper_.Initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.Initialize |
| 68 | "ros2-teleop-dry-run"); | Statement / continuation | Contributes "ros2-teleop-dry-run"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | booster_t2::WrapperCapabilities | Statement / continuation | Contributes booster_t2::WrapperCapabilities to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | capabilities; | Statement / continuation | Contributes capabilities; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | capabilities.read_only_state = | Statement / continuation | Contributes capabilities.read_only_state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | capabilities.locomotion = | Statement / continuation | Contributes capabilities.locomotion = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | wrapper_.SetCapabilities( | Call, signature or argument list | Uses wrapper_.SetCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.SetCapabilities |
| 83 | capabilities); | Statement / continuation | Contributes capabilities); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | * SDK_LOCOMOTION_BACKEND_BOUND | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | * The real official SDK backend is now structurally connected. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | * The official SDK locomotion backend is registered here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | * Registration alone grants no motion authority. Physical execution | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | * requires the explicit master enable, a ready SDK backend, and the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | * per-command execution gate below. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | wrapper_.SetBackend( | Call, signature or argument list | Uses wrapper_.SetBackend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.SetBackend |
| 97 | booster_t2::WrapperOperation::LOCOMOTION, | Statement / continuation | Contributes booster_t2::WrapperOperation::LOCOMOTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | [this]( | Statement / continuation | Contributes [this]( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | const booster_t2::WrapperOperationRequest& request, | Statement / continuation | Contributes const booster_t2::WrapperOperationRequest& request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | sdk_locomotion_backend_.MoveCommand( | Call, signature or argument list | Uses sdk_locomotion_backend_.MoveCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sdk_locomotion_backend_.MoveCommand |
| 105 | request.value_a, | Statement / continuation | Contributes request.value_a, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | request.value_b, | Statement / continuation | Contributes request.value_b, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | request.value_c, | Statement / continuation | Contributes request.value_c, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | reason | Statement / continuation | Contributes reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 114 | * SDK_STOP_BACKEND_BOUND | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | * Register the official high-level zero-velocity STOP path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | * Registration alone does not permit physical execution. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | wrapper_.SetBackend( | Call, signature or argument list | Uses wrapper_.SetBackend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.SetBackend |
| 121 | booster_t2::WrapperOperation::STOP, | Statement / continuation | Contributes booster_t2::WrapperOperation::STOP, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | [this]( | Statement / continuation | Contributes [this]( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | const booster_t2::WrapperOperationRequest&, | Statement / continuation | Contributes const booster_t2::WrapperOperationRequest&, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | std::string& reason | Statement / continuation | Contributes std::string& reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | sdk_locomotion_backend_.StopCommand( | Call, signature or argument list | Uses sdk_locomotion_backend_.StopCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sdk_locomotion_backend_.StopCommand |
| 129 | reason | Statement / continuation | Contributes reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 136 | * SDK_BACKEND_OPTIONAL_INITIALIZATION | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | * This only initializes the official Booster SDK transport. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 139 | * It does NOT grant physical execution authority. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 140 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | * Default: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | *   sdk_backend_enabled = false | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | if(sdk_backend_enabled) | Branch, loop or handler | Controls the following block with if(sdk_backend_enabled). | Can change which calls and state updates execute. | Enclosing implementation |
| 145 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | std::string sdk_reason; | Statement / continuation | Contributes std::string sdk_reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | sdk_backend_ready_ = | Statement / continuation | Contributes sdk_backend_ready_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | sdk_locomotion_backend_.Initialize( | Call, signature or argument list | Uses sdk_locomotion_backend_.Initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sdk_locomotion_backend_.Initialize |
| 150 | sdk_domain_id, | Statement / continuation | Contributes sdk_domain_id, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | sdk_network_interface, | Statement / continuation | Contributes sdk_network_interface, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | sdk_reason | Statement / continuation | Contributes sdk_reason to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | if(sdk_backend_ready_) | Branch, loop or handler | Controls the following block with if(sdk_backend_ready_). | Can change which calls and state updates execute. | Enclosing implementation |
| 156 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 158 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 159 | "Booster SDK locomotion backend ready: %s", | Statement / continuation | Contributes "Booster SDK locomotion backend ready: %s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | sdk_reason.c_str() | Call, signature or argument list | Uses sdk_reason.c_str in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sdk_reason.c_str |
| 161 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | RCLCPP_ERROR( | Call, signature or argument list | Uses RCLCPP_ERROR in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_ERROR |
| 166 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 167 | "Booster SDK locomotion backend unavailable: %s", | Statement / continuation | Contributes "Booster SDK locomotion backend unavailable: %s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | sdk_reason.c_str() | Call, signature or argument list | Uses sdk_reason.c_str in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sdk_reason.c_str |
| 169 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | sdk_backend_ready_ = | Statement / continuation | Contributes sdk_backend_ready_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 178 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 179 | "Booster SDK locomotion backend initialization: disabled" | Statement / continuation | Contributes "Booster SDK locomotion backend initialization: disabled" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 187 | * Important: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 188 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | * Section 35 software acceptance does NOT enable | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 190 | * physical execution. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | wrapper_.SetExecutionEnabled( | Call, signature or argument list | Uses wrapper_.SetExecutionEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.SetExecutionEnabled |
| 193 | physical_execution_enabled_ && | Statement / continuation | Contributes physical_execution_enabled_ && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | sdk_backend_ready_ | Statement / continuation | Contributes sdk_backend_ready_ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | wrapper_.SetApplicationState( | Call, signature or argument list | Uses wrapper_.SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.SetApplicationState |
| 199 | booster_t2::ApplicationState::READY, | Statement / continuation | Contributes booster_t2::ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | "ROS 2 teleop ready"); | Statement / continuation | Contributes "ROS 2 teleop ready"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | wrapper_.SetApplicationState( | Call, signature or argument list | Uses wrapper_.SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.SetApplicationState |
| 204 | booster_t2::ApplicationState::ACTIVE, | Statement / continuation | Contributes booster_t2::ApplicationState::ACTIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | "ROS 2 teleop active"); | Statement / continuation | Contributes "ROS 2 teleop active"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | cmd_vel_subscriber_ = | Statement / continuation | Contributes cmd_vel_subscriber_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | create_subscription&lt; | Statement / continuation | Contributes create_subscription&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | geometry_msgs::msg::Twist&gt;( | Call, signature or argument list | Uses geometry_msgs::msg::Twist&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | geometry_msgs::msg::Twist&gt; |
| 211 | "/booster_t2/teleop/cmd_vel", | Statement / continuation | Contributes "/booster_t2/teleop/cmd_vel", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | std::bind( | Call, signature or argument list | Uses std::bind in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::bind |
| 214 | &BoosterT2TeleopNode:: | Statement / continuation | Contributes &BoosterT2TeleopNode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | HandleCmdVel, | Statement / continuation | Contributes HandleCmdVel, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | this, | Statement / continuation | Contributes this, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | std::placeholders::_1)); | Statement / continuation | Contributes std::placeholders::_1)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | deadman_subscriber_ = | Statement / continuation | Contributes deadman_subscriber_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | create_subscription&lt; | Statement / continuation | Contributes create_subscription&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | std_msgs::msg::Bool&gt;( | Call, signature or argument list | Uses std_msgs::msg::Bool&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std_msgs::msg::Bool&gt; |
| 223 | "/booster_t2/teleop/deadman", | Statement / continuation | Contributes "/booster_t2/teleop/deadman", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | std::bind( | Call, signature or argument list | Uses std::bind in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::bind |
| 226 | &BoosterT2TeleopNode:: | Statement / continuation | Contributes &BoosterT2TeleopNode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | HandleDeadman, | Statement / continuation | Contributes HandleDeadman, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | this, | Statement / continuation | Contributes this, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | std::placeholders::_1)); | Statement / continuation | Contributes std::placeholders::_1)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | execute_subscriber_ = | Statement / continuation | Contributes execute_subscriber_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | create_subscription&lt; | Statement / continuation | Contributes create_subscription&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | std_msgs::msg::Bool&gt;( | Call, signature or argument list | Uses std_msgs::msg::Bool&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std_msgs::msg::Bool&gt; |
| 235 | "/booster_t2/teleop/execute_enable", | Statement / continuation | Contributes "/booster_t2/teleop/execute_enable", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | std::bind( | Call, signature or argument list | Uses std::bind in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::bind |
| 238 | &BoosterT2TeleopNode:: | Statement / continuation | Contributes &BoosterT2TeleopNode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | HandleExecuteRequest, | Statement / continuation | Contributes HandleExecuteRequest, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | this, | Statement / continuation | Contributes this, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | std::placeholders::_1)); | Statement / continuation | Contributes std::placeholders::_1)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | status_publisher_ = | Statement / continuation | Contributes status_publisher_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | create_publisher&lt; | Statement / continuation | Contributes create_publisher&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | std_msgs::msg::String&gt;( | Call, signature or argument list | Uses std_msgs::msg::String&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std_msgs::msg::String&gt; |
| 247 | "/booster_t2/teleop/status", | Statement / continuation | Contributes "/booster_t2/teleop/status", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | 10); | Statement / continuation | Contributes 10); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | watchdog_timer_ = | Statement / continuation | Contributes watchdog_timer_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | create_wall_timer( | Call, signature or argument list | Uses create_wall_timer in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | create_wall_timer |
| 253 | 100ms, | Statement / continuation | Contributes 100ms, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | std::bind( | Call, signature or argument list | Uses std::bind in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::bind |
| 255 | &BoosterT2TeleopNode:: | Statement / continuation | Contributes &BoosterT2TeleopNode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | HandleWatchdog, | Statement / continuation | Contributes HandleWatchdog, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | this)); | Statement / continuation | Contributes this)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | PublishDecision( | Call, signature or argument list | Uses PublishDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PublishDecision |
| 261 | teleop_core_.CurrentDecision()); | Call, signature or argument list | Uses teleop_core_.CurrentDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop_core_.CurrentDecision |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 265 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 266 | "Booster T2 ROS 2 teleop started"); | Statement / continuation | Contributes "Booster T2 ROS 2 teleop started"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 270 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 271 | "physical SDK execution: %s", | Statement / continuation | Contributes "physical SDK execution: %s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 | physical_execution_enabled_ && | Statement / continuation | Contributes physical_execution_enabled_ && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | sdk_backend_ready_ | Statement / continuation | Contributes sdk_backend_ready_ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | ? "enabled" | Statement / continuation | Contributes ? "enabled" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | : "disabled" | Statement / continuation | Contributes : "disabled" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 282 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 283 | "vx limit: %.2f m/s", | Statement / continuation | Contributes "vx limit: %.2f m/s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | RosTeleopCore::kMaxVx); | Statement / continuation | Contributes RosTeleopCore::kMaxVx); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 288 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 289 | "vy limit: %.2f m/s", | Statement / continuation | Contributes "vy limit: %.2f m/s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | RosTeleopCore::kMaxVy); | Statement / continuation | Contributes RosTeleopCore::kMaxVy); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | RCLCPP_INFO( | Call, signature or argument list | Uses RCLCPP_INFO in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_INFO |
| 294 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 295 | "vyaw limit: %.2f rad/s", | Statement / continuation | Contributes "vyaw limit: %.2f rad/s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | RosTeleopCore::kMaxVyaw); | Statement / continuation | Contributes RosTeleopCore::kMaxVyaw); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | void RequestPhysicalStop( | Call, signature or argument list | Uses RequestPhysicalStop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RequestPhysicalStop |
| 303 | const char* source | Statement / continuation | Contributes const char* source to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 307 | * Fail-closed physical stop helper. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 308 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | * If real SDK execution has not been explicitly enabled, there is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 310 | * nothing physical to dispatch here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 311 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 312 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 313 | !physical_execution_enabled_ \|\| | Statement / continuation | Contributes !physical_execution_enabled_ \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | !sdk_backend_ready_ \|\| | Statement / continuation | Contributes !sdk_backend_ready_ \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | !physical_motion_active_ | Statement / continuation | Contributes !physical_motion_active_ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 318 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | booster_t2::WrapperOperationRequest | Statement / continuation | Contributes booster_t2::WrapperOperationRequest to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | request; | Statement / continuation | Contributes request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 | request.operation = | Statement / continuation | Contributes request.operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | booster_t2::WrapperOperation::STOP; | Statement / continuation | Contributes booster_t2::WrapperOperation::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 328 | * STOP must actually execute when physical operation is armed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 329 | * The wrapper itself still requires execution_enabled_. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 330 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 331 | request.execute = | Statement / continuation | Contributes request.execute = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | wrapper_.Request( | Call, signature or argument list | Uses wrapper_.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.Request |
| 336 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | if(!result.accepted) | Branch, loop or handler | Controls the following block with if(!result.accepted). | Can change which calls and state updates execute. | Enclosing implementation |
| 339 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | RCLCPP_ERROR( | Call, signature or argument list | Uses RCLCPP_ERROR in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_ERROR |
| 341 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 342 | "physical STOP rejected from %s: %s", | Statement / continuation | Contributes "physical STOP rejected from %s: %s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | source, | Statement / continuation | Contributes source, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | result.reason.c_str() | Call, signature or argument list | Uses result.reason.c_str in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.reason.c_str |
| 345 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | if(result.executed) | Branch, loop or handler | Controls the following block with if(result.executed). | Can change which calls and state updates execute. | Enclosing implementation |
| 351 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | physical_motion_active_ = | Statement / continuation | Contributes physical_motion_active_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 | RCLCPP_WARN( | Call, signature or argument list | Uses RCLCPP_WARN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_WARN |
| 356 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 357 | "physical STOP executed from %s", | Statement / continuation | Contributes "physical STOP executed from %s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | source | Statement / continuation | Contributes source to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 360 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 361 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 362 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 363 | RCLCPP_WARN( | Call, signature or argument list | Uses RCLCPP_WARN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RCLCPP_WARN |
| 364 | get_logger(), | Call, signature or argument list | Uses get_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | get_logger |
| 365 | "physical STOP accepted but not executed from %s: %s", | Statement / continuation | Contributes "physical STOP accepted but not executed from %s: %s", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | source, | Statement / continuation | Contributes source, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | result.reason.c_str() | Call, signature or argument list | Uses result.reason.c_str in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.reason.c_str |
| 368 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 369 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 373 | void HandleCmdVel( | Call, signature or argument list | Uses HandleCmdVel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandleCmdVel |
| 374 | const geometry_msgs::msg::Twist::SharedPtr | Statement / continuation | Contributes const geometry_msgs::msg::Twist::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | message | Statement / continuation | Contributes message to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 377 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 378 | RosTeleopCommand command; | Statement / continuation | Contributes RosTeleopCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 381 | command.vx = | Statement / continuation | Contributes command.vx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | message-&gt;linear.x; | Statement / continuation | Contributes message-&gt;linear.x; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | command.vy = | Statement / continuation | Contributes command.vy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | message-&gt;linear.y; | Statement / continuation | Contributes message-&gt;linear.y; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 | command.vyaw = | Statement / continuation | Contributes command.vyaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | message-&gt;angular.z; | Statement / continuation | Contributes message-&gt;angular.z; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | auto decision = | Statement / continuation | Contributes auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | teleop_core_.AcceptCommand( | Call, signature or argument list | Uses teleop_core_.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop_core_.AcceptCommand |
| 395 | command); | Statement / continuation | Contributes command); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 398 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 399 | decision.valid && | Statement / continuation | Contributes decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 400 | !decision.stop_required) | Statement / continuation | Contributes !decision.stop_required) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 402 | booster_t2::WrapperOperationRequest | Statement / continuation | Contributes booster_t2::WrapperOperationRequest to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 | request; | Statement / continuation | Contributes request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 | request.operation = | Statement / continuation | Contributes request.operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 407 | booster_t2::WrapperOperation:: | Statement / continuation | Contributes booster_t2::WrapperOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 408 | LOCOMOTION; | Statement / continuation | Contributes LOCOMOTION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 | request.value_a = | Statement / continuation | Contributes request.value_a = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 412 | decision.command.vx; | Statement / continuation | Contributes decision.command.vx; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 415 | request.value_b = | Statement / continuation | Contributes request.value_b = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 416 | decision.command.vy; | Statement / continuation | Contributes decision.command.vy; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 417 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | request.value_c = | Statement / continuation | Contributes request.value_c = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | decision.command.vyaw; | Statement / continuation | Contributes decision.command.vyaw; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | request.duration_ms = | Statement / continuation | Contributes request.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 424 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 425 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 426 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 427 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 428 | * Physical execution authority is fail-closed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 429 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 430 | * Every condition below must be true before the wrapper may | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 431 | * dispatch this velocity command to B1LocoClient::MoveCommand(). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 432 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 433 | * The physical_execution_enabled parameter defaults to false. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 434 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 435 | request.execute = | Statement / continuation | Contributes request.execute = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 436 | physical_execution_enabled_ && | Statement / continuation | Contributes physical_execution_enabled_ && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 437 | sdk_backend_ready_ && | Statement / continuation | Contributes sdk_backend_ready_ && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | decision.valid && | Statement / continuation | Contributes decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | !decision.stop_required && | Statement / continuation | Contributes !decision.stop_required && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | decision.deadman && | Statement / continuation | Contributes decision.deadman && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 441 | decision.execute_requested && | Statement / continuation | Contributes decision.execute_requested && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | decision.watchdog_ok && | Statement / continuation | Contributes decision.watchdog_ok && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | decision.finite && | Statement / continuation | Contributes decision.finite && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 444 | decision.limits_ok; | Statement / continuation | Contributes decision.limits_ok; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 445 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 446 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 447 | const auto wrapper_result = | Statement / continuation | Contributes const auto wrapper_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | wrapper_.Request( | Call, signature or argument list | Uses wrapper_.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper_.Request |
| 449 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 452 | if(wrapper_result.executed) | Branch, loop or handler | Controls the following block with if(wrapper_result.executed). | Can change which calls and state updates execute. | Enclosing implementation |
| 453 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 454 | physical_motion_active_ = | Statement / continuation | Contributes physical_motion_active_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 456 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 457 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 458 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 459 | if(!wrapper_result.accepted) | Branch, loop or handler | Controls the following block with if(!wrapper_result.accepted). | Can change which calls and state updates execute. | Enclosing implementation |
| 460 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 461 | decision.valid = | Statement / continuation | Contributes decision.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 462 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 464 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 465 | decision.stop_required = | Statement / continuation | Contributes decision.stop_required = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 466 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 468 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 469 | decision.command = | Statement / continuation | Contributes decision.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 470 | RosTeleopCommand{}; | Statement / continuation | Contributes RosTeleopCommand{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 471 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 472 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 473 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 474 | std::string( | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 475 | "WRAPPER_REJECTED:") + | Statement / continuation | Contributes "WRAPPER_REJECTED:") + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 476 | wrapper_result.reason; | Statement / continuation | Contributes wrapper_result.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 477 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 478 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 479 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 480 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 481 | PublishDecision( | Call, signature or argument list | Uses PublishDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PublishDecision |
| 482 | decision); | Statement / continuation | Contributes decision); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 483 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 484 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 485 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 486 | void HandleDeadman( | Call, signature or argument list | Uses HandleDeadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandleDeadman |
| 487 | const std_msgs::msg::Bool::SharedPtr | Statement / continuation | Contributes const std_msgs::msg::Bool::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 488 | message | Statement / continuation | Contributes message to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 489 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 490 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 491 | teleop_core_.SetDeadman( | Call, signature or argument list | Uses teleop_core_.SetDeadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop_core_.SetDeadman |
| 492 | message-&gt;data); | Statement / continuation | Contributes message-&gt;data); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 493 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 494 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 495 | * AUTO_STOP_DEADMAN_RELEASE | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 496 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 497 | if(!message-&gt;data) | Branch, loop or handler | Controls the following block with if(!message-&gt;data). | Can change which calls and state updates execute. | Enclosing implementation |
| 498 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 499 | RequestPhysicalStop( | Call, signature or argument list | Uses RequestPhysicalStop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RequestPhysicalStop |
| 500 | "deadman release" | Statement / continuation | Contributes "deadman release" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 501 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 502 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 503 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 504 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 505 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 506 | PublishDecision( | Call, signature or argument list | Uses PublishDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PublishDecision |
| 507 | teleop_core_.CurrentDecision()); | Call, signature or argument list | Uses teleop_core_.CurrentDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop_core_.CurrentDecision |
| 508 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 509 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 510 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 511 | void HandleExecuteRequest( | Call, signature or argument list | Uses HandleExecuteRequest in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandleExecuteRequest |
| 512 | const std_msgs::msg::Bool::SharedPtr | Statement / continuation | Contributes const std_msgs::msg::Bool::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 513 | message | Statement / continuation | Contributes message to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 514 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 515 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 516 | teleop_core_.SetExecuteRequested( | Call, signature or argument list | Uses teleop_core_.SetExecuteRequested in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop_core_.SetExecuteRequested |
| 517 | message-&gt;data); | Statement / continuation | Contributes message-&gt;data); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 518 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 519 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 520 | * AUTO_STOP_EXECUTE_DISABLE | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 521 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 522 | if(!message-&gt;data) | Branch, loop or handler | Controls the following block with if(!message-&gt;data). | Can change which calls and state updates execute. | Enclosing implementation |
| 523 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 524 | RequestPhysicalStop( | Call, signature or argument list | Uses RequestPhysicalStop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RequestPhysicalStop |
| 525 | "execute request disabled" | Statement / continuation | Contributes "execute request disabled" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 526 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 527 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 528 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 529 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 530 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 531 | PublishDecision( | Call, signature or argument list | Uses PublishDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PublishDecision |
| 532 | teleop_core_.CurrentDecision()); | Call, signature or argument list | Uses teleop_core_.CurrentDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop_core_.CurrentDecision |
| 533 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 534 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 535 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 536 | void HandleWatchdog() | Call, signature or argument list | Uses HandleWatchdog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HandleWatchdog |
| 537 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 538 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 539 | * Evaluate the stale-command watchdog and always publish | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 540 | * the current decision. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 541 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 542 | * Continuous status publication is intentional: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 543 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 544 | * - late ROS subscribers immediately receive current state | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 545 | * - the dashboard can attach at any time | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 546 | * - status does not depend on subscribing before an event | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 547 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 548 | const auto current = | Statement / continuation | Contributes const auto current = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 549 | teleop_core_.EvaluateWatchdog(); | Call, signature or argument list | Uses teleop_core_.EvaluateWatchdog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop_core_.EvaluateWatchdog |
| 550 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 551 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 552 | * AUTO_STOP_WATCHDOG | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 553 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 554 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 555 | current.stop_required && | Statement / continuation | Contributes current.stop_required && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 556 | current.reason == "WATCHDOG_TIMEOUT" | Statement / continuation | Contributes current.reason == "WATCHDOG_TIMEOUT" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 557 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 558 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 559 | RequestPhysicalStop( | Call, signature or argument list | Uses RequestPhysicalStop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RequestPhysicalStop |
| 560 | "watchdog timeout" | Statement / continuation | Contributes "watchdog timeout" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 561 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 562 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 563 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 564 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 565 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 566 | PublishDecision( | Call, signature or argument list | Uses PublishDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PublishDecision |
| 567 | current); | Statement / continuation | Contributes current); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 568 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 569 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 570 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 571 | void PublishDecision( | Call, signature or argument list | Uses PublishDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PublishDecision |
| 572 | const RosTeleopDecision& decision | Statement / continuation | Contributes const RosTeleopDecision& decision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 573 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 574 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 575 | std_msgs::msg::String message; | Statement / continuation | Contributes std_msgs::msg::String message; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 576 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 577 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 578 | message.data = | Statement / continuation | Contributes message.data = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 579 | RosTeleopFormatter:: | Statement / continuation | Contributes RosTeleopFormatter:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 580 | FormatDecision( | Call, signature or argument list | Uses FormatDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatDecision |
| 581 | decision); | Statement / continuation | Contributes decision); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 582 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 583 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 584 | status_publisher_-&gt;publish( | Call, signature or argument list | Uses &gt;publish in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;publish |
| 585 | message); | Statement / continuation | Contributes message); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 586 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 587 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 588 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 589 | BoosterSdkLocomotionBackend | Statement / continuation | Contributes BoosterSdkLocomotionBackend to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 590 | sdk_locomotion_backend_; | Statement / continuation | Contributes sdk_locomotion_backend_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 591 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 592 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 593 | bool sdk_backend_ready_ = | Statement / continuation | Contributes bool sdk_backend_ready_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 594 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 595 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 596 | bool physical_execution_enabled_ = | Statement / continuation | Contributes bool physical_execution_enabled_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 597 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 598 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 599 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 600 | bool physical_motion_active_ = | Statement / continuation | Contributes bool physical_motion_active_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 601 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 602 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 603 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 604 | booster_t2::BoosterT2Wrapper | Statement / continuation | Contributes booster_t2::BoosterT2Wrapper to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 605 | wrapper_; | Statement / continuation | Contributes wrapper_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 606 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 607 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 608 | RosTeleopCore | Statement / continuation | Contributes RosTeleopCore to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 609 | teleop_core_; | Statement / continuation | Contributes teleop_core_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 610 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 611 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 612 | rclcpp::Subscription&lt; | Statement / continuation | Contributes rclcpp::Subscription&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 613 | geometry_msgs::msg::Twist&gt;::SharedPtr | Statement / continuation | Contributes geometry_msgs::msg::Twist&gt;::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 614 | cmd_vel_subscriber_; | Statement / continuation | Contributes cmd_vel_subscriber_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 615 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 616 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 617 | rclcpp::Subscription&lt; | Statement / continuation | Contributes rclcpp::Subscription&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 618 | std_msgs::msg::Bool&gt;::SharedPtr | Statement / continuation | Contributes std_msgs::msg::Bool&gt;::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 619 | deadman_subscriber_; | Statement / continuation | Contributes deadman_subscriber_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 620 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 621 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 622 | rclcpp::Subscription&lt; | Statement / continuation | Contributes rclcpp::Subscription&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 623 | std_msgs::msg::Bool&gt;::SharedPtr | Statement / continuation | Contributes std_msgs::msg::Bool&gt;::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 624 | execute_subscriber_; | Statement / continuation | Contributes execute_subscriber_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 625 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 626 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 627 | rclcpp::Publisher&lt; | Statement / continuation | Contributes rclcpp::Publisher&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 628 | std_msgs::msg::String&gt;::SharedPtr | Statement / continuation | Contributes std_msgs::msg::String&gt;::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 629 | status_publisher_; | Statement / continuation | Contributes status_publisher_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 630 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 631 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 632 | rclcpp::TimerBase::SharedPtr | Statement / continuation | Contributes rclcpp::TimerBase::SharedPtr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 633 | watchdog_timer_; | Statement / continuation | Contributes watchdog_timer_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 634 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 635 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 636 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 637 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 638 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 639 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 640 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 641 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 642 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 643 | char** argv | Statement / continuation | Contributes char** argv to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 644 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 645 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 646 | rclcpp::init( | Call, signature or argument list | Uses rclcpp::init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::init |
| 647 | argc, | Statement / continuation | Contributes argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 648 | argv); | Statement / continuation | Contributes argv); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 649 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 650 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 651 | auto node = | Statement / continuation | Contributes auto node = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 652 | std::make_shared&lt; | Statement / continuation | Contributes std::make_shared&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 653 | booster_t2_ros_bridge:: | Statement / continuation | Contributes booster_t2_ros_bridge:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 654 | BoosterT2TeleopNode&gt;(); | Call, signature or argument list | Uses BoosterT2TeleopNode&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoosterT2TeleopNode&gt; |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 657 | rclcpp::spin( | Call, signature or argument list | Uses rclcpp::spin in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::spin |
| 658 | node); | Statement / continuation | Contributes node); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 659 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 660 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 661 | rclcpp::shutdown(); | Call, signature or argument list | Uses rclcpp::shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rclcpp::shutdown |
| 662 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 663 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 664 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 665 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0a810cbd7da01f"></a>

#### 10.131 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_core.cpp

- Package and format booster_t2_ros_bridge · cpp · mode depends on caller. 321 lines.
- Role ros teleop core — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp](#f-dcc9d612853e01).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2_ros_bridge/ros_teleop_core.hpp"
    2  
    3  #include <cmath>
    4  
    5  
    6  namespace booster_t2_ros_bridge
    7  {
    8  
    9  
   10  RosTeleopCore::RosTeleopCore(
   11      std::uint32_t watchdog_ms
   12  )
   13      : watchdog_ms_(
   14            watchdog_ms == 0
   15                ? 1
   16                : watchdog_ms)
   17  {
   18      current_decision_ =
   19          MakeStopDecision(
   20              "NO_COMMAND",
   21              false);
   22  }
   23  
   24  
   25  void
   26  RosTeleopCore::SetDeadman(
   27      bool enabled
   28  )
   29  {
   30      deadman_ =
   31          enabled;
   32  
   33  
   34      if(!deadman_)
   35      {
   36          current_decision_ =
   37              MakeStopDecision(
   38                  "DEADMAN_RELEASED",
   39                  true);
   40      }
   41  }
   42  
   43  
   44  void
   45  RosTeleopCore::SetExecuteRequested(
   46      bool enabled
   47  )
   48  {
   49      execute_requested_ =
   50          enabled;
   51  
   52  
   53      current_decision_.execute_requested =
   54          execute_requested_;
   55  }
   56  
   57  
   58  RosTeleopDecision
   59  RosTeleopCore::AcceptCommand(
   60      const RosTeleopCommand& command
   61  )
   62  {
   63      last_command_time_ =
   64          std::chrono::steady_clock::now();
   65  
   66  
   67      has_command_ =
   68          true;
   69  
   70  
   71      RosTeleopDecision decision;
   72  
   73      decision.deadman =
   74          deadman_;
   75  
   76      decision.execute_requested =
   77          execute_requested_;
   78  
   79      decision.watchdog_ok =
   80          true;
   81  
   82      decision.command =
   83          command;
   84  
   85      decision.dry_run_only =
   86          true;
   87  
   88  
   89      decision.finite =
   90          IsFinite(
   91              command);
   92  
   93  
   94      if(!decision.finite)
   95      {
   96          decision.valid =
   97              false;
   98  
   99          decision.limits_ok =
  100              false;
  101  
  102          decision.stop_required =
  103              true;
  104  
  105          decision.command =
  106              RosTeleopCommand{};
  107  
  108          decision.reason =
  109              "NON_FINITE_COMMAND";
  110  
  111          current_decision_ =
  112              decision;
  113  
  114          return current_decision_;
  115      }
  116  
  117  
  118      decision.limits_ok =
  119          IsWithinLimits(
  120              command);
  121  
  122  
  123      if(!decision.limits_ok)
  124      {
  125          decision.valid =
  126              false;
  127  
  128          decision.stop_required =
  129              true;
  130  
  131          decision.command =
  132              RosTeleopCommand{};
  133  
  134          decision.reason =
  135              "COMPONENT_LIMIT_REJECTED";
  136  
  137          current_decision_ =
  138              decision;
  139  
  140          return current_decision_;
  141      }
  142  
  143  
  144      if(!deadman_)
  145      {
  146          current_decision_ =
  147              MakeStopDecision(
  148                  "DEADMAN_NOT_HELD",
  149                  true);
  150  
  151          return current_decision_;
  152      }
  153  
  154  
  155      decision.valid =
  156          true;
  157  
  158      decision.stop_required =
  159          false;
  160  
  161      decision.reason =
  162          execute_requested_
  163              ? "VALID_EXECUTION_REQUEST_DRY_RUN"
  164              : "VALID_DRY_RUN";
  165  
  166  
  167      current_decision_ =
  168          decision;
  169  
  170  
  171      return current_decision_;
  172  }
  173  
  174  
  175  RosTeleopDecision
  176  RosTeleopCore::EvaluateWatchdog()
  177  {
  178      if(!has_command_)
  179      {
  180          current_decision_ =
  181              MakeStopDecision(
  182                  "NO_COMMAND",
  183                  false);
  184  
  185          return current_decision_;
  186      }
  187  
  188  
  189      const auto now =
  190          std::chrono::steady_clock::now();
  191  
  192  
  193      const auto elapsed =
  194          std::chrono::duration_cast<
  195              std::chrono::milliseconds>(
  196                  now -
  197                  last_command_time_);
  198  
  199  
  200      if(
  201          elapsed.count() >
  202          static_cast<std::int64_t>(
  203              watchdog_ms_))
  204      {
  205          current_decision_ =
  206              MakeStopDecision(
  207                  "WATCHDOG_TIMEOUT",
  208                  false);
  209  
  210          return current_decision_;
  211      }
  212  
  213  
  214      current_decision_.watchdog_ok =
  215          true;
  216  
  217  
  218      return current_decision_;
  219  }
  220  
  221  
  222  RosTeleopDecision
  223  RosTeleopCore::CurrentDecision() const
  224  {
  225      return current_decision_;
  226  }
  227  
  228  
  229  bool
  230  RosTeleopCore::Deadman() const
  231  {
  232      return deadman_;
  233  }
  234  
  235  
  236  bool
  237  RosTeleopCore::ExecuteRequested() const
  238  {
  239      return execute_requested_;
  240  }
  241  
  242  
  243  std::uint32_t
  244  RosTeleopCore::WatchdogMs() const
  245  {
  246      return watchdog_ms_;
  247  }
  248  
  249  
  250  bool
  251  RosTeleopCore::IsFinite(
  252      const RosTeleopCommand& command
  253  )
  254  {
  255      return
  256          std::isfinite(command.vx) &&
  257          std::isfinite(command.vy) &&
  258          std::isfinite(command.vyaw);
  259  }
  260  
  261  
  262  bool
  263  RosTeleopCore::IsWithinLimits(
  264      const RosTeleopCommand& command
  265  )
  266  {
  267      return
  268          std::abs(command.vx) <=
  269              kMaxVx &&
  270          std::abs(command.vy) <=
  271              kMaxVy &&
  272          std::abs(command.vyaw) <=
  273              kMaxVyaw;
  274  }
  275  
  276  
  277  RosTeleopDecision
  278  RosTeleopCore::MakeStopDecision(
  279      const std::string& reason,
  280      bool watchdog_ok
  281  ) const
  282  {
  283      RosTeleopDecision decision;
  284  
  285  
  286      decision.valid =
  287          false;
  288  
  289      decision.deadman =
  290          deadman_;
  291  
  292      decision.execute_requested =
  293          execute_requested_;
  294  
  295      decision.watchdog_ok =
  296          watchdog_ok;
  297  
  298      decision.limits_ok =
  299          true;
  300  
  301      decision.finite =
  302          true;
  303  
  304      decision.stop_required =
  305          true;
  306  
  307      decision.dry_run_only =
  308          true;
  309  
  310      decision.command =
  311          RosTeleopCommand{};
  312  
  313      decision.reason =
  314          reason;
  315  
  316  
  317      return decision;
  318  }
  319  
  320  
  321  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2_ros_bridge/ros_teleop_core.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/ros_teleop_core.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2_ros_bridge | Type, namespace or function declaration | Introduces namespace booster_t2_ros_bridge. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | RosTeleopCore::RosTeleopCore( | Call, signature or argument list | Uses RosTeleopCore::RosTeleopCore in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::RosTeleopCore |
| 11 | std::uint32_t watchdog_ms | Statement / continuation | Contributes std::uint32_t watchdog_ms to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | : watchdog_ms_( | Call, signature or argument list | Uses watchdog_ms_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | watchdog_ms_ |
| 14 | watchdog_ms == 0 | Statement / continuation | Contributes watchdog_ms == 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | ? 1 | Statement / continuation | Contributes ? 1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | : watchdog_ms) | Statement / continuation | Contributes : watchdog_ms) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | current_decision_ = | Statement / continuation | Contributes current_decision_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | MakeStopDecision( | Call, signature or argument list | Uses MakeStopDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MakeStopDecision |
| 20 | "NO_COMMAND", | Statement / continuation | Contributes "NO_COMMAND", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | false); | Statement / continuation | Contributes false); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | RosTeleopCore::SetDeadman( | Call, signature or argument list | Uses RosTeleopCore::SetDeadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::SetDeadman |
| 27 | bool enabled | Statement / continuation | Contributes bool enabled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | deadman_ = | Statement / continuation | Contributes deadman_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | enabled; | Statement / continuation | Contributes enabled; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | if(!deadman_) | Branch, loop or handler | Controls the following block with if(!deadman_). | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | current_decision_ = | Statement / continuation | Contributes current_decision_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | MakeStopDecision( | Call, signature or argument list | Uses MakeStopDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MakeStopDecision |
| 38 | "DEADMAN_RELEASED", | Statement / continuation | Contributes "DEADMAN_RELEASED", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | true); | Statement / continuation | Contributes true); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | RosTeleopCore::SetExecuteRequested( | Call, signature or argument list | Uses RosTeleopCore::SetExecuteRequested in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::SetExecuteRequested |
| 46 | bool enabled | Statement / continuation | Contributes bool enabled to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | execute_requested_ = | Statement / continuation | Contributes execute_requested_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | enabled; | Statement / continuation | Contributes enabled; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | current_decision_.execute_requested = | Statement / continuation | Contributes current_decision_.execute_requested = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | execute_requested_; | Statement / continuation | Contributes execute_requested_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | RosTeleopDecision | Statement / continuation | Contributes RosTeleopDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | RosTeleopCore::AcceptCommand( | Call, signature or argument list | Uses RosTeleopCore::AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::AcceptCommand |
| 60 | const RosTeleopCommand& command | Statement / continuation | Contributes const RosTeleopCommand& command to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | last_command_time_ = | Statement / continuation | Contributes last_command_time_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | has_command_ = | Statement / continuation | Contributes has_command_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | RosTeleopDecision decision; | Statement / continuation | Contributes RosTeleopDecision decision; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | decision.deadman = | Statement / continuation | Contributes decision.deadman = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | deadman_; | Statement / continuation | Contributes deadman_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | decision.execute_requested = | Statement / continuation | Contributes decision.execute_requested = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | execute_requested_; | Statement / continuation | Contributes execute_requested_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | decision.watchdog_ok = | Statement / continuation | Contributes decision.watchdog_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | decision.command = | Statement / continuation | Contributes decision.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | command; | Statement / continuation | Contributes command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | decision.dry_run_only = | Statement / continuation | Contributes decision.dry_run_only = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | decision.finite = | Statement / continuation | Contributes decision.finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | IsFinite( | Call, signature or argument list | Uses IsFinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IsFinite |
| 91 | command); | Statement / continuation | Contributes command); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | if(!decision.finite) | Branch, loop or handler | Controls the following block with if(!decision.finite). | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | decision.valid = | Statement / continuation | Contributes decision.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | decision.limits_ok = | Statement / continuation | Contributes decision.limits_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | decision.stop_required = | Statement / continuation | Contributes decision.stop_required = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | decision.command = | Statement / continuation | Contributes decision.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | RosTeleopCommand{}; | Statement / continuation | Contributes RosTeleopCommand{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | "NON_FINITE_COMMAND"; | Statement / continuation | Contributes "NON_FINITE_COMMAND"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | current_decision_ = | Statement / continuation | Contributes current_decision_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | decision; | Statement / continuation | Contributes decision; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | return current_decision_; | Control transfer | Executes return current_decision_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | decision.limits_ok = | Statement / continuation | Contributes decision.limits_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | IsWithinLimits( | Call, signature or argument list | Uses IsWithinLimits in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IsWithinLimits |
| 120 | command); | Statement / continuation | Contributes command); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | if(!decision.limits_ok) | Branch, loop or handler | Controls the following block with if(!decision.limits_ok). | Can change which calls and state updates execute. | Enclosing implementation |
| 124 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | decision.valid = | Statement / continuation | Contributes decision.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | decision.stop_required = | Statement / continuation | Contributes decision.stop_required = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | decision.command = | Statement / continuation | Contributes decision.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | RosTeleopCommand{}; | Statement / continuation | Contributes RosTeleopCommand{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | "COMPONENT_LIMIT_REJECTED"; | Statement / continuation | Contributes "COMPONENT_LIMIT_REJECTED"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | current_decision_ = | Statement / continuation | Contributes current_decision_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | decision; | Statement / continuation | Contributes decision; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | return current_decision_; | Control transfer | Executes return current_decision_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | if(!deadman_) | Branch, loop or handler | Controls the following block with if(!deadman_). | Can change which calls and state updates execute. | Enclosing implementation |
| 145 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | current_decision_ = | Statement / continuation | Contributes current_decision_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | MakeStopDecision( | Call, signature or argument list | Uses MakeStopDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MakeStopDecision |
| 148 | "DEADMAN_NOT_HELD", | Statement / continuation | Contributes "DEADMAN_NOT_HELD", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | true); | Statement / continuation | Contributes true); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | return current_decision_; | Control transfer | Executes return current_decision_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | decision.valid = | Statement / continuation | Contributes decision.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | decision.stop_required = | Statement / continuation | Contributes decision.stop_required = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | execute_requested_ | Statement / continuation | Contributes execute_requested_ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | ? "VALID_EXECUTION_REQUEST_DRY_RUN" | Statement / continuation | Contributes ? "VALID_EXECUTION_REQUEST_DRY_RUN" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | : "VALID_DRY_RUN"; | Statement / continuation | Contributes : "VALID_DRY_RUN"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | current_decision_ = | Statement / continuation | Contributes current_decision_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | decision; | Statement / continuation | Contributes decision; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | return current_decision_; | Control transfer | Executes return current_decision_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 172 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | RosTeleopDecision | Statement / continuation | Contributes RosTeleopDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | RosTeleopCore::EvaluateWatchdog() | Call, signature or argument list | Uses RosTeleopCore::EvaluateWatchdog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::EvaluateWatchdog |
| 177 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | if(!has_command_) | Branch, loop or handler | Controls the following block with if(!has_command_). | Can change which calls and state updates execute. | Enclosing implementation |
| 179 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 | current_decision_ = | Statement / continuation | Contributes current_decision_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | MakeStopDecision( | Call, signature or argument list | Uses MakeStopDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MakeStopDecision |
| 182 | "NO_COMMAND", | Statement / continuation | Contributes "NO_COMMAND", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | false); | Statement / continuation | Contributes false); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | return current_decision_; | Control transfer | Executes return current_decision_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 186 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | const auto now = | Statement / continuation | Contributes const auto now = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | std::chrono::steady_clock::now(); | Call, signature or argument list | Uses std::chrono::steady_clock::now in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::steady_clock::now |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | const auto elapsed = | Statement / continuation | Contributes const auto elapsed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | std::chrono::duration_cast&lt; | Statement / continuation | Contributes std::chrono::duration_cast&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | std::chrono::milliseconds&gt;( | Call, signature or argument list | Uses std::chrono::milliseconds&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds&gt; |
| 196 | now - | Statement / continuation | Contributes now - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | last_command_time_); | Statement / continuation | Contributes last_command_time_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 201 | elapsed.count() &gt; | Call, signature or argument list | Uses elapsed.count in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | elapsed.count |
| 202 | static_cast&lt;std::int64_t&gt;( | Call, signature or argument list | Uses std::int64_t&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::int64_t&gt; |
| 203 | watchdog_ms_)) | Statement / continuation | Contributes watchdog_ms_)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | current_decision_ = | Statement / continuation | Contributes current_decision_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | MakeStopDecision( | Call, signature or argument list | Uses MakeStopDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MakeStopDecision |
| 207 | "WATCHDOG_TIMEOUT", | Statement / continuation | Contributes "WATCHDOG_TIMEOUT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | false); | Statement / continuation | Contributes false); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | return current_decision_; | Control transfer | Executes return current_decision_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | current_decision_.watchdog_ok = | Statement / continuation | Contributes current_decision_.watchdog_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | return current_decision_; | Control transfer | Executes return current_decision_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 219 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | RosTeleopDecision | Statement / continuation | Contributes RosTeleopDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | RosTeleopCore::CurrentDecision() const | Call, signature or argument list | Uses RosTeleopCore::CurrentDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::CurrentDecision |
| 224 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | return current_decision_; | Control transfer | Executes return current_decision_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 226 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | RosTeleopCore::Deadman() const | Call, signature or argument list | Uses RosTeleopCore::Deadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::Deadman |
| 231 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | return deadman_; | Control transfer | Executes return deadman_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 233 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | RosTeleopCore::ExecuteRequested() const | Call, signature or argument list | Uses RosTeleopCore::ExecuteRequested in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::ExecuteRequested |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | return execute_requested_; | Control transfer | Executes return execute_requested_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 240 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | std::uint32_t | Statement / continuation | Contributes std::uint32_t to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | RosTeleopCore::WatchdogMs() const | Call, signature or argument list | Uses RosTeleopCore::WatchdogMs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::WatchdogMs |
| 245 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 | return watchdog_ms_; | Control transfer | Executes return watchdog_ms_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 247 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | RosTeleopCore::IsFinite( | Call, signature or argument list | Uses RosTeleopCore::IsFinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::IsFinite |
| 252 | const RosTeleopCommand& command | Statement / continuation | Contributes const RosTeleopCommand& command to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | std::isfinite(command.vx) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 257 | std::isfinite(command.vy) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 258 | std::isfinite(command.vyaw); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 259 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | RosTeleopCore::IsWithinLimits( | Call, signature or argument list | Uses RosTeleopCore::IsWithinLimits in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::IsWithinLimits |
| 264 | const RosTeleopCommand& command | Statement / continuation | Contributes const RosTeleopCommand& command to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | std::abs(command.vx) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 269 | kMaxVx && | Statement / continuation | Contributes kMaxVx && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | std::abs(command.vy) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 271 | kMaxVy && | Statement / continuation | Contributes kMaxVy && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | std::abs(command.vyaw) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 273 | kMaxVyaw; | Statement / continuation | Contributes kMaxVyaw; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | RosTeleopDecision | Statement / continuation | Contributes RosTeleopDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | RosTeleopCore::MakeStopDecision( | Call, signature or argument list | Uses RosTeleopCore::MakeStopDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopCore::MakeStopDecision |
| 279 | const std::string& reason, | Statement / continuation | Contributes const std::string& reason, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | bool watchdog_ok | Statement / continuation | Contributes bool watchdog_ok to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | ) const | Statement / continuation | Contributes ) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 | RosTeleopDecision decision; | Statement / continuation | Contributes RosTeleopDecision decision; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | decision.valid = | Statement / continuation | Contributes decision.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | decision.deadman = | Statement / continuation | Contributes decision.deadman = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | deadman_; | Statement / continuation | Contributes deadman_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | decision.execute_requested = | Statement / continuation | Contributes decision.execute_requested = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | execute_requested_; | Statement / continuation | Contributes execute_requested_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | decision.watchdog_ok = | Statement / continuation | Contributes decision.watchdog_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | watchdog_ok; | Statement / continuation | Contributes watchdog_ok; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | decision.limits_ok = | Statement / continuation | Contributes decision.limits_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | decision.finite = | Statement / continuation | Contributes decision.finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | decision.stop_required = | Statement / continuation | Contributes decision.stop_required = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | decision.dry_run_only = | Statement / continuation | Contributes decision.dry_run_only = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | decision.command = | Statement / continuation | Contributes decision.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | RosTeleopCommand{}; | Statement / continuation | Contributes RosTeleopCommand{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | reason; | Statement / continuation | Contributes reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | return decision; | Control transfer | Executes return decision; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 318 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f185b7ff857977"></a>

#### 10.132 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/src/ros_teleop_formatter.cpp

- Package and format booster_t2_ros_bridge · cpp · mode depends on caller. 126 lines.
- Role ros teleop formatter — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp](#f-f938f3c6efdbf3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  
    6  namespace booster_t2_ros_bridge
    7  {
    8  
    9  
   10  namespace
   11  {
   12  
   13  
   14  const char*
   15  BoolText(
   16      bool value
   17  )
   18  {
   19      return value
   20          ? "true"
   21          : "false";
   22  }
   23  
   24  
   25  std::string
   26  EscapeJson(
   27      const std::string& input
   28  )
   29  {
   30      std::ostringstream out;
   31  
   32  
   33      for(const char c : input)
   34      {
   35          switch(c)
   36          {
   37              case '\\':
   38                  out << "\\\\";
   39                  break;
   40  
   41              case '"':
   42                  out << "\\\"";
   43                  break;
   44  
   45              case '\n':
   46                  out << "\\n";
   47                  break;
   48  
   49              case '\r':
   50                  out << "\\r";
   51                  break;
   52  
   53              case '\t':
   54                  out << "\\t";
   55                  break;
   56  
   57              default:
   58                  out << c;
   59                  break;
   60          }
   61      }
   62  
   63  
   64      return out.str();
   65  }
   66  
   67  
   68  }
   69  
   70  
   71  std::string
   72  RosTeleopFormatter::FormatDecision(
   73      const RosTeleopDecision& decision
   74  )
   75  {
   76      std::ostringstream out;
   77  
   78  
   79      out
   80          << "{"
   81          << "\"valid\":"
   82          << BoolText(decision.valid)
   83          << ","
   84          << "\"deadman\":"
   85          << BoolText(decision.deadman)
   86          << ","
   87          << "\"execute_requested\":"
   88          << BoolText(decision.execute_requested)
   89          << ","
   90          << "\"watchdog_ok\":"
   91          << BoolText(decision.watchdog_ok)
   92          << ","
   93          << "\"limits_ok\":"
   94          << BoolText(decision.limits_ok)
   95          << ","
   96          << "\"finite\":"
   97          << BoolText(decision.finite)
   98          << ","
   99          << "\"stop_required\":"
  100          << BoolText(decision.stop_required)
  101          << ","
  102          << "\"dry_run_only\":"
  103          << BoolText(decision.dry_run_only)
  104          << ","
  105          << "\"command\":{"
  106          << "\"vx\":"
  107          << decision.command.vx
  108          << ","
  109          << "\"vy\":"
  110          << decision.command.vy
  111          << ","
  112          << "\"vyaw\":"
  113          << decision.command.vyaw
  114          << "},"
  115          << "\"reason\":\""
  116          << EscapeJson(
  117                 decision.reason)
  118          << "\""
  119          << "}";
  120  
  121  
  122      return out.str();
  123  }
  124  
  125  
  126  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2_ros_bridge | Type, namespace or function declaration | Introduces namespace booster_t2_ros_bridge. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace | Statement / continuation | Contributes namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | BoolText( | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 16 | bool value | Statement / continuation | Contributes bool value to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | return value | Control transfer | Executes return value to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | : "false"; | Statement / continuation | Contributes : "false"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | EscapeJson( | Call, signature or argument list | Uses EscapeJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EscapeJson |
| 27 | const std::string& input | Statement / continuation | Contributes const std::string& input to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | for(const char c : input) | Branch, loop or handler | Controls the following block with for(const char c : input). | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | switch(c) | Branch, loop or handler | Controls the following block with switch(c). | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | case '\\\\': | Branch, loop or handler | Controls the following block with case '\\\\':. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | out &lt;&lt; "\\\\\\\\"; | Statement / continuation | Contributes out &lt;&lt; "\\\\\\\\"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | case '"': | Branch, loop or handler | Controls the following block with case '"':. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | out &lt;&lt; "\\\\\\""; | Statement / continuation | Contributes out &lt;&lt; "\\\\\\""; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | case '\\n': | Branch, loop or handler | Controls the following block with case '\\n':. | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | out &lt;&lt; "\\\\n"; | Statement / continuation | Contributes out &lt;&lt; "\\\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | case '\\r': | Branch, loop or handler | Controls the following block with case '\\r':. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | out &lt;&lt; "\\\\r"; | Statement / continuation | Contributes out &lt;&lt; "\\\\r"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | case '\\t': | Branch, loop or handler | Controls the following block with case '\\t':. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | out &lt;&lt; "\\\\t"; | Statement / continuation | Contributes out &lt;&lt; "\\\\t"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | out &lt;&lt; c; | Statement / continuation | Contributes out &lt;&lt; c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | RosTeleopFormatter::FormatDecision( | Call, signature or argument list | Uses RosTeleopFormatter::FormatDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | RosTeleopFormatter::FormatDecision |
| 73 | const RosTeleopDecision& decision | Statement / continuation | Contributes const RosTeleopDecision& decision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; BoolText(decision.valid) | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 83 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; "\\"deadman\\":" | JSX or markup | Contributes &lt;&lt; "\\"deadman\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; BoolText(decision.deadman) | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 86 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; "\\"execute_requested\\":" | JSX or markup | Contributes &lt;&lt; "\\"execute_requested\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; BoolText(decision.execute_requested) | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 89 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "\\"watchdog_ok\\":" | JSX or markup | Contributes &lt;&lt; "\\"watchdog_ok\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; BoolText(decision.watchdog_ok) | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 92 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; "\\"limits_ok\\":" | JSX or markup | Contributes &lt;&lt; "\\"limits_ok\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; BoolText(decision.limits_ok) | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 95 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; "\\"finite\\":" | JSX or markup | Contributes &lt;&lt; "\\"finite\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; BoolText(decision.finite) | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 98 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "\\"stop_required\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_required\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; BoolText(decision.stop_required) | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 101 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; "\\"dry_run_only\\":" | JSX or markup | Contributes &lt;&lt; "\\"dry_run_only\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; BoolText(decision.dry_run_only) | Call, signature or argument list | Uses BoolText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | BoolText |
| 104 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; "\\"command\\":{" | JSX or markup | Contributes &lt;&lt; "\\"command\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; "\\"vx\\":" | JSX or markup | Contributes &lt;&lt; "\\"vx\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; decision.command.vx | JSX or markup | Contributes &lt;&lt; decision.command.vx to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; "\\"vy\\":" | JSX or markup | Contributes &lt;&lt; "\\"vy\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; decision.command.vy | JSX or markup | Contributes &lt;&lt; decision.command.vy to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; "\\"vyaw\\":" | JSX or markup | Contributes &lt;&lt; "\\"vyaw\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; decision.command.vyaw | JSX or markup | Contributes &lt;&lt; decision.command.vyaw to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "\\"reason\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"reason\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; EscapeJson( | Call, signature or argument list | Uses EscapeJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | EscapeJson |
| 117 | decision.reason) | Statement / continuation | Contributes decision.reason) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-985c3bf61dd2a3"></a>

#### 10.133 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_action_payloads.cpp

- Package and format booster_t2_ros_bridge · cpp · test/development. 17 lines.
- Role test action payloads — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/action_payloads.hpp](part_013.md#f-66a3cb02d1e10a).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt](part_013.md#f-cc5d84dbd9a6df).

**Original source with line numbers**

```cpp
    1  #include "booster_t2_ros_bridge/action_payloads.hpp"
    2  #include <iostream>
    3  int main() {
    4      using booster_t2_ros_bridge::valid_action_payload;
    5      if (!valid_action_payload(2000, "{\"mode\":1}")) return 1;
    6      if (!valid_action_payload(2005, "{\"hand_index\":1,\"hand_action\":0}")) return 2;
    7      if (valid_action_payload(2000, "{\"mode\":3}")) return 3; // Soccer is not T2.
    8      if (valid_action_payload(2004, "{\"pitch\":10,\"yaw\":0}")) return 4;
    9      if (valid_action_payload(2001, "{\"vx\":1}")) return 5; // No velocity through motion RPC.
   10      auto hand = nlohmann::json::parse("{\"hand_index\":0,\"hand_type\":0,\"finger_params\":[]}");
   11      for (int i = 0; i < 6; ++i) hand["finger_params"].push_back({{"seq",i},{"angle",675},{"force",400},{"speed",800}});
   12      if (!valid_action_payload(2013, hand.dump())) return 6;
   13      hand["finger_params"][0]["angle"] = 2000;
   14      if (valid_action_payload(2013, hand.dump())) return 7;
   15      std::cout << "Action payload validation passed\n";
   16      return 0;
   17  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2_ros_bridge/action_payloads.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/action_payloads.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | int main() { | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 4 | using booster_t2_ros_bridge::valid_action_payload; | Type, namespace or function declaration | Introduces using booster_t2_ros_bridge::valid_action_payload;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | if (!valid_action_payload(2000, "{\\"mode\\":1}")) return 1; | Branch, loop or handler | Controls the following block with if (!valid_action_payload(2000, "{\\"mode\\":1}")) return 1;. | Can change which calls and state updates execute. | Enclosing implementation |
| 6 | if (!valid_action_payload(2005, "{\\"hand_index\\":1,\\"hand_action\\":0}")) return 2; | Branch, loop or handler | Controls the following block with if (!valid_action_payload(2005, "{\\"hand_index\\":1,\\"hand_action\\":0}")) return 2;. | Can change which calls and state updates execute. | Enclosing implementation |
| 7 | if (valid_action_payload(2000, "{\\"mode\\":3}")) return 3; // Soccer is not T2. | Branch, loop or handler | Controls the following block with if (valid_action_payload(2000, "{\\"mode\\":3}")) return 3; // Soccer is not T2.. | Can change which calls and state updates execute. | Enclosing implementation |
| 8 | if (valid_action_payload(2004, "{\\"pitch\\":10,\\"yaw\\":0}")) return 4; | Branch, loop or handler | Controls the following block with if (valid_action_payload(2004, "{\\"pitch\\":10,\\"yaw\\":0}")) return 4;. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | if (valid_action_payload(2001, "{\\"vx\\":1}")) return 5; // No velocity through motion RPC. | Branch, loop or handler | Controls the following block with if (valid_action_payload(2001, "{\\"vx\\":1}")) return 5; // No velocity through motion RPC.. | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | auto hand = nlohmann::json::parse("{\\"hand_index\\":0,\\"hand_type\\":0,\\"finger_params\\":[]}"); | Assignment / declaration | Sets or initializes state with auto hand = nlohmann::json::parse("{\\"hand_index\\":0,\\"hand_type\\":0,\\"finger_params\\":[]}");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | for (int i = 0; i &lt; 6; ++i) hand["finger_params"].push_back({{"seq",i},{"angle",675},{"force",400},{"speed",800}}); | Branch, loop or handler | Controls the following block with for (int i = 0; i &lt; 6; ++i) hand["finger_params"].push_back({{"seq",i},{"angle",675},{"force",400},{"speed",800}});. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | if (!valid_action_payload(2013, hand.dump())) return 6; | Branch, loop or handler | Controls the following block with if (!valid_action_payload(2013, hand.dump())) return 6;. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | hand["finger_params"][0]["angle"] = 2000; | Assignment / declaration | Sets or initializes state with hand["finger_params"][0]["angle"] = 2000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | if (valid_action_payload(2013, hand.dump())) return 7; | Branch, loop or handler | Controls the following block with if (valid_action_payload(2013, hand.dump())) return 7;. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | std::cout &lt;&lt; "Action payload validation passed\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "Action payload validation passed\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-37deee88de2a28"></a>

#### 10.134 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_battery_relay.cpp

- Package and format booster_t2_ros_bridge · cpp · test/development. 16 lines.
- Role test battery relay — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/battery.hpp](part_013.md#f-2aae19e677d39b).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/CMakeLists.txt](part_013.md#f-cc5d84dbd9a6df).

**Original source with line numbers**

```cpp
    1  #include "booster_t2_ros_bridge/battery.hpp"
    2  #include <cmath>
    3  #include <iostream>
    4  int main() {
    5      using booster_t2_ros_bridge::battery_to_ros;
    6      using sensor_msgs::msg::BatteryState;
    7      auto m = battery_to_ros(48.6f, -5.5f, 82.0f);
    8      if (std::fabs(m.voltage - 48.6f) > 1e-4 || std::fabs(m.current + 5.5f) > 1e-4) return 1;
    9      if (std::fabs(m.percentage - 0.82f) > 1e-4) return 2;  // SDK soc is percent, ROS is 0..1
   10      if (m.power_supply_status != BatteryState::POWER_SUPPLY_STATUS_UNKNOWN) return 3;  // never inferred
   11      if (!std::isnan(m.temperature) || !m.present) return 4;
   12      if (!std::isnan(battery_to_ros(48.0f, 0.0f, 140.0f).percentage)) return 5;  // out of range: unknown, not clamped
   13      if (!std::isnan(battery_to_ros(NAN, NAN, NAN).voltage)) return 6;
   14      std::cout << "Battery relay conversion passed\n";
   15      return 0;
   16  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2_ros_bridge/battery.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/battery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | int main() { | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 5 | using booster_t2_ros_bridge::battery_to_ros; | Type, namespace or function declaration | Introduces using booster_t2_ros_bridge::battery_to_ros;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 | using sensor_msgs::msg::BatteryState; | Type, namespace or function declaration | Introduces using sensor_msgs::msg::BatteryState;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | auto m = battery_to_ros(48.6f, -5.5f, 82.0f); | Assignment / declaration | Sets or initializes state with auto m = battery_to_ros(48.6f, -5.5f, 82.0f);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 8 | if (std::fabs(m.voltage - 48.6f) &gt; 1e-4 \|\| std::fabs(m.current + 5.5f) &gt; 1e-4) return 1; | Branch, loop or handler | Controls the following block with if (std::fabs(m.voltage - 48.6f) &gt; 1e-4 \|\| std::fabs(m.current + 5.5f) &gt; 1e-4) return 1;. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | if (std::fabs(m.percentage - 0.82f) &gt; 1e-4) return 2;  // SDK soc is percent, ROS is 0..1 | Branch, loop or handler | Controls the following block with if (std::fabs(m.percentage - 0.82f) &gt; 1e-4) return 2; // SDK soc is percent, ROS is 0..1. | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | if (m.power_supply_status != BatteryState::POWER_SUPPLY_STATUS_UNKNOWN) return 3;  // never inferred | Branch, loop or handler | Controls the following block with if (m.power_supply_status != BatteryState::POWER_SUPPLY_STATUS_UNKNOWN) return 3; // never inferred. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | if (!std::isnan(m.temperature) \|\| !m.present) return 4; | Branch, loop or handler | Controls the following block with if (!std::isnan(m.temperature) \|\| !m.present) return 4;. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | if (!std::isnan(battery_to_ros(48.0f, 0.0f, 140.0f).percentage)) return 5;  // out of range: unknown, not clamped | Branch, loop or handler | Controls the following block with if (!std::isnan(battery_to_ros(48.0f, 0.0f, 140.0f).percentage)) return 5; // out of range: unknown, not clamped. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | if (!std::isnan(battery_to_ros(NAN, NAN, NAN).voltage)) return 6; | Branch, loop or handler | Controls the following block with if (!std::isnan(battery_to_ros(NAN, NAN, NAN).voltage)) return 6;. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | std::cout &lt;&lt; "Battery relay conversion passed\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "Battery relay conversion passed\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b630a72c1d1c15"></a>

#### 10.135 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_bridge_contract.py

- Package and format booster_t2_ros_bridge · python · test/development. 119 lines.
- Role test bridge contract — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  from pathlib import Path
    4  import sys
    5  
    6  
    7  root = (
    8      Path(__file__)
    9      .resolve()
   10      .parents[4]
   11  )
   12  
   13  package = (
   14      root
   15      / "ros2_ws"
   16      / "src"
   17      / "booster_t2_ros_bridge"
   18  )
   19  
   20  node = (
   21      package
   22      / "src"
   23      / "booster_t2_bridge_node.cpp"
   24  )
   25  
   26  text = node.read_text()
   27  
   28  
   29  required = [
   30      '/booster_t2/bridge/status',
   31      '/booster_t2/bridge/capabilities',
   32      '/booster_t2/bridge/get_status',
   33      'SetExecutionEnabled(',
   34      'false',
   35      'create_publisher',
   36      'create_service',
   37  ]
   38  
   39  
   40  failed = 0
   41  
   42  
   43  for token in required:
   44  
   45      if token in text:
   46  
   47          print(
   48              f"[PASS] required contract: {token}"
   49          )
   50  
   51      else:
   52  
   53          print(
   54              f"[FAIL] missing contract: {token}"
   55          )
   56  
   57          failed += 1
   58  
   59  
   60  forbidden = [
   61      "B1LocoClient",
   62      "LowCmd",
   63      "rt/joint_ctrl",
   64      "ArmController",
   65      "ChannelPublisher",
   66      "CreateSendChannel",
   67      "MoveCommand(",
   68      "ChangeMode(",
   69      "ControlGripper(",
   70      "ControlDexterousHand(",
   71  ]
   72  
   73  
   74  for token in forbidden:
   75  
   76      if token in text:
   77  
   78          print(
   79              f"[FAIL] prohibited API: {token}"
   80          )
   81  
   82          failed += 1
   83  
   84      else:
   85  
   86          print(
   87              f"[PASS] prohibited API absent: {token}"
   88          )
   89  
   90  
   91  if "create_subscription" in text:
   92  
   93      print(
   94          "[FAIL] Section 34 must not expose command subscription"
   95      )
   96  
   97      failed += 1
   98  
   99  else:
  100  
  101      print(
  102          "[PASS] no command subscription"
  103      )
  104  
  105  
  106  if failed == 0:
  107  
  108      print(
  109          "[PASS] Section 34 ROS 2 bridge contract"
  110      )
  111  
  112      sys.exit(0)
  113  
  114  
  115  print(
  116      f"[FAIL] Section 34 contract failures={failed}"
  117  )
  118  
  119  sys.exit(1)
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import sys | Python import | import sys | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | root = ( | Assignment / annotation | Updates root from Path(__file__).resolve().parents[4]. | Evaluated in module / file scope; state changes may affect later calls. | root |
| 8 | Path(__file__) | Function or method call | Applies Path(__file__).resolve to the configured arguments. | Runs when module / file scope reaches the expression. | Path(__file__).resolve |
| 9 | .resolve() | Statement / continuation | Contributes .resolve() to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | .parents[4] | Statement / continuation | Contributes .parents[4] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | package = ( | Assignment / annotation | Updates package from root / 'ros2_ws' / 'src' / 'booster_t2_ros_bridge'. | Evaluated in module / file scope; state changes may affect later calls. | package |
| 14 | root | Statement / continuation | Contributes root to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | / "ros2_ws" | Statement / continuation | Contributes / "ros2_ws" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | / "src" | Statement / continuation | Contributes / "src" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | / "booster_t2_ros_bridge" | Statement / continuation | Contributes / "booster_t2_ros_bridge" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | node = ( | Assignment / annotation | Updates node from package / 'src' / 'booster_t2_bridge_node.cpp'. | Evaluated in module / file scope; state changes may affect later calls. | node |
| 21 | package | Statement / continuation | Contributes package to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | / "src" | Statement / continuation | Contributes / "src" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | / "booster_t2_bridge_node.cpp" | Statement / continuation | Contributes / "booster_t2_bridge_node.cpp" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | text = node.read_text() | API call | Invokes node.read_text with the resolved arguments. | node.read_text. Runs in module / file scope. | node.read_text |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | required = [ | Assignment / annotation | Updates required from ['/booster_t2/bridge/status', '/booster_t2/bridge/capabilities', '/booster_t2/bridge/get_status', 'SetExecutionEnabled(', 'false', 'create_publisher', 'create_…. | Evaluated in module / file scope; state changes may affect later calls. | required |
| 30 | '/booster_t2/bridge/status', | Statement / continuation | Contributes '/booster_t2/bridge/status', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | '/booster_t2/bridge/capabilities', | Statement / continuation | Contributes '/booster_t2/bridge/capabilities', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | '/booster_t2/bridge/get_status', | Statement / continuation | Contributes '/booster_t2/bridge/get_status', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | 'SetExecutionEnabled(', | Statement / continuation | Contributes 'SetExecutionEnabled(', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | 'false', | Statement / continuation | Contributes 'false', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | 'create_publisher', | Statement / continuation | Contributes 'create_publisher', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | 'create_service', | Statement / continuation | Contributes 'create_service', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | failed = 0 | Assignment / annotation | Updates failed from 0. | Evaluated in module / file scope; state changes may affect later calls. | failed |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | for token in required: | Iteration | Binds token for members of required. | Repeats the enclosed operations in module / file scope. | Loop body |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | if token in text: | Conditional | Checks token in text. | Only the matching branch executes in module / file scope. | Branch body |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | print( | Function or method call | Applies print to f'[PASS] required contract: {token}'. | Runs when module / file scope reaches the expression. | print |
| 48 | f"[PASS] required contract: {token}" | Statement / continuation | Contributes f"[PASS] required contract: {token}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | print( | Function or method call | Applies print to f'[FAIL] missing contract: {token}'. | Runs when module / file scope reaches the expression. | print |
| 54 | f"[FAIL] missing contract: {token}" | Statement / continuation | Contributes f"[FAIL] missing contract: {token}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | failed += 1 | Assignment / annotation | Updates failed from 1. | Evaluated in module / file scope; state changes may affect later calls. | failed |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | forbidden = [ | Assignment / annotation | Updates forbidden from ['B1LocoClient', 'LowCmd', 'rt/joint_ctrl', 'ArmController', 'ChannelPublisher', 'CreateSendChannel', 'MoveCommand(', 'ChangeMode(', 'ControlGripper(', 'Contro…. | Evaluated in module / file scope; state changes may affect later calls. | forbidden |
| 61 | "B1LocoClient", | Statement / continuation | Contributes "B1LocoClient", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | "LowCmd", | Statement / continuation | Contributes "LowCmd", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | "rt/joint_ctrl", | Statement / continuation | Contributes "rt/joint_ctrl", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "ArmController", | Statement / continuation | Contributes "ArmController", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "ChannelPublisher", | Statement / continuation | Contributes "ChannelPublisher", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "CreateSendChannel", | Statement / continuation | Contributes "CreateSendChannel", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | "MoveCommand(", | Statement / continuation | Contributes "MoveCommand(", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "ChangeMode(", | Statement / continuation | Contributes "ChangeMode(", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | "ControlGripper(", | Statement / continuation | Contributes "ControlGripper(", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | "ControlDexterousHand(", | Statement / continuation | Contributes "ControlDexterousHand(", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | for token in forbidden: | Iteration | Binds token for members of forbidden. | Repeats the enclosed operations in module / file scope. | Loop body |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | if token in text: | Conditional | Checks token in text. | Only the matching branch executes in module / file scope. | Branch body |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | print( | Function or method call | Applies print to f'[FAIL] prohibited API: {token}'. | Runs when module / file scope reaches the expression. | print |
| 79 | f"[FAIL] prohibited API: {token}" | Statement / continuation | Contributes f"[FAIL] prohibited API: {token}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | failed += 1 | Assignment / annotation | Updates failed from 1. | Evaluated in module / file scope; state changes may affect later calls. | failed |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | print( | Function or method call | Applies print to f'[PASS] prohibited API absent: {token}'. | Runs when module / file scope reaches the expression. | print |
| 87 | f"[PASS] prohibited API absent: {token}" | Statement / continuation | Contributes f"[PASS] prohibited API absent: {token}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | if "create_subscription" in text: | Conditional | Checks 'create_subscription' in text. | Only the matching branch executes in module / file scope. | Branch body |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | print( | Function or method call | Applies print to '[FAIL] Section 34 must not expose command subscription'. | Runs when module / file scope reaches the expression. | print |
| 94 | "[FAIL] Section 34 must not expose command subscription" | Statement / continuation | Contributes "[FAIL] Section 34 must not expose command subscription" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | failed += 1 | Assignment / annotation | Updates failed from 1. | Evaluated in module / file scope; state changes may affect later calls. | failed |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | print( | Function or method call | Applies print to '[PASS] no command subscription'. | Runs when module / file scope reaches the expression. | print |
| 102 | "[PASS] no command subscription" | Statement / continuation | Contributes "[PASS] no command subscription" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | if failed == 0: | Conditional | Checks failed == 0. | Only the matching branch executes in module / file scope. | Branch body |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | print( | Function or method call | Applies print to '[PASS] Section 34 ROS 2 bridge contract'. | Runs when module / file scope reaches the expression. | print |
| 109 | "[PASS] Section 34 ROS 2 bridge contract" | Statement / continuation | Contributes "[PASS] Section 34 ROS 2 bridge contract" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | sys.exit(0) | Function or method call | Applies sys.exit to 0. | Runs when module / file scope reaches the expression. | sys.exit |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | print( | Function or method call | Applies print to f'[FAIL] Section 34 contract failures={failed}'. | Runs when module / file scope reaches the expression. | print |
| 116 | f"[FAIL] Section 34 contract failures={failed}" | Statement / continuation | Contributes f"[FAIL] Section 34 contract failures={failed}" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | sys.exit(1) | Function or method call | Applies sys.exit to 1. | Runs when module / file scope reaches the expression. | sys.exit |

<a id="f-88c06a33e9724d"></a>

#### 10.136 Booster_T2/ros2_ws/src/booster_t2_ros_bridge/test/test_ros_teleop_core.cpp

- Package and format booster_t2_ros_bridge · cpp · test/development. 338 lines.
- Role test ros teleop core — ROS 2 node, interface, configuration or launch support.
- Entry CMake compilation unit.
- References [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_core.hpp](#f-dcc9d612853e01), [Booster_T2/ros2_ws/src/booster_t2_ros_bridge/include/booster_t2_ros_bridge/ros_teleop_formatter.hpp](#f-f938f3c6efdbf3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <chrono>
    2  #include <iostream>
    3  #include <limits>
    4  #include <string>
    5  #include <thread>
    6  
    7  #include "booster_t2_ros_bridge/ros_teleop_core.hpp"
    8  #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp"
    9  
   10  
   11  using namespace booster_t2_ros_bridge;
   12  
   13  
   14  namespace
   15  {
   16  
   17  
   18  bool Expect(
   19      bool condition,
   20      const std::string& name
   21  )
   22  {
   23      if(condition)
   24      {
   25          std::cout
   26              << "[PASS] "
   27              << name
   28              << std::endl;
   29  
   30          return true;
   31      }
   32  
   33  
   34      std::cout
   35          << "[FAIL] "
   36          << name
   37          << std::endl;
   38  
   39  
   40      return false;
   41  }
   42  
   43  
   44  }
   45  
   46  
   47  int main()
   48  {
   49      int failures = 0;
   50  
   51  
   52      RosTeleopCore teleop(
   53          80);
   54  
   55  
   56      RosTeleopCommand command;
   57  
   58      command.vx =
   59          0.08;
   60  
   61      command.vy =
   62          0.06;
   63  
   64      command.vyaw =
   65          0.15;
   66  
   67  
   68      auto decision =
   69          teleop.AcceptCommand(
   70              command);
   71  
   72  
   73      if(
   74          !Expect(
   75              !decision.valid &&
   76              decision.stop_required &&
   77              decision.reason ==
   78                  "DEADMAN_NOT_HELD",
   79              "deadman required"))
   80      {
   81          ++failures;
   82      }
   83  
   84  
   85      teleop.SetDeadman(
   86          true);
   87  
   88  
   89      decision =
   90          teleop.AcceptCommand(
   91              command);
   92  
   93  
   94      if(
   95          !Expect(
   96              decision.valid &&
   97              !decision.stop_required,
   98              "valid development command"))
   99      {
  100          ++failures;
  101      }
  102  
  103  
  104      if(
  105          !Expect(
  106              decision.dry_run_only,
  107              "dry-run only"))
  108      {
  109          ++failures;
  110      }
  111  
  112  
  113      RosTeleopCommand boundary;
  114  
  115      boundary.vx =
  116          RosTeleopCore::kMaxVx;
  117  
  118      boundary.vy =
  119          -0.50;
  120  
  121      boundary.vyaw =
  122          1.00;
  123  
  124  
  125      decision =
  126          teleop.AcceptCommand(
  127              boundary);
  128  
  129  
  130      if(
  131          !Expect(
  132              decision.valid &&
  133              decision.limits_ok,
  134              "limits accepted at exact boundary"))
  135      {
  136          ++failures;
  137      }
  138  
  139  
  140      RosTeleopCommand limit_test;
  141  
  142      limit_test.vx =
  143          RosTeleopCore::kMaxVx + 0.01;
  144  
  145  
  146      decision =
  147          teleop.AcceptCommand(
  148              limit_test);
  149  
  150  
  151      if(
  152          !Expect(
  153              !decision.valid &&
  154              decision.stop_required &&
  155              decision.reason ==
  156                  "COMPONENT_LIMIT_REJECTED",
  157              "vx limit rejection"))
  158      {
  159          ++failures;
  160      }
  161  
  162  
  163      limit_test =
  164          RosTeleopCommand{};
  165  
  166      limit_test.vy =
  167          -0.51;
  168  
  169  
  170      decision =
  171          teleop.AcceptCommand(
  172              limit_test);
  173  
  174  
  175      if(
  176          !Expect(
  177              !decision.valid &&
  178              decision.stop_required,
  179              "vy limit rejection"))
  180      {
  181          ++failures;
  182      }
  183  
  184  
  185      limit_test =
  186          RosTeleopCommand{};
  187  
  188      limit_test.vyaw =
  189          1.01;
  190  
  191  
  192      decision =
  193          teleop.AcceptCommand(
  194              limit_test);
  195  
  196  
  197      if(
  198          !Expect(
  199              !decision.valid &&
  200              decision.stop_required,
  201              "vyaw limit rejection"))
  202      {
  203          ++failures;
  204      }
  205  
  206  
  207      RosTeleopCommand invalid;
  208  
  209      invalid.vx =
  210          std::numeric_limits<double>::
  211              quiet_NaN();
  212  
  213  
  214      decision =
  215          teleop.AcceptCommand(
  216              invalid);
  217  
  218  
  219      if(
  220          !Expect(
  221              !decision.valid &&
  222              decision.stop_required &&
  223              decision.reason ==
  224                  "NON_FINITE_COMMAND",
  225              "non-finite rejection"))
  226      {
  227          ++failures;
  228      }
  229  
  230  
  231      teleop.SetExecuteRequested(
  232          true);
  233  
  234  
  235      decision =
  236          teleop.AcceptCommand(
  237              command);
  238  
  239  
  240      if(
  241          !Expect(
  242              decision.valid &&
  243              decision.execute_requested &&
  244              decision.dry_run_only,
  245              "execute request remains dry-run"))
  246      {
  247          ++failures;
  248      }
  249  
  250  
  251      teleop.SetDeadman(
  252          false);
  253  
  254  
  255      decision =
  256          teleop.CurrentDecision();
  257  
  258  
  259      if(
  260          !Expect(
  261              decision.stop_required &&
  262              decision.reason ==
  263                  "DEADMAN_RELEASED",
  264              "deadman release stop"))
  265      {
  266          ++failures;
  267      }
  268  
  269  
  270      teleop.SetDeadman(
  271          true);
  272  
  273  
  274      teleop.AcceptCommand(
  275          command);
  276  
  277  
  278      std::this_thread::sleep_for(
  279          std::chrono::milliseconds(
  280              120));
  281  
  282  
  283      decision =
  284          teleop.EvaluateWatchdog();
  285  
  286  
  287      if(
  288          !Expect(
  289              decision.stop_required &&
  290              !decision.watchdog_ok &&
  291              decision.reason ==
  292                  "WATCHDOG_TIMEOUT",
  293              "watchdog timeout stop"))
  294      {
  295          ++failures;
  296      }
  297  
  298  
  299      const auto json =
  300          RosTeleopFormatter::
  301              FormatDecision(
  302                  decision);
  303  
  304  
  305      std::cout
  306          << json
  307          << std::endl;
  308  
  309  
  310      if(
  311          !Expect(
  312              json.find(
  313                  "\"stop_required\":true") !=
  314                  std::string::npos,
  315              "teleop JSON"))
  316      {
  317          ++failures;
  318      }
  319  
  320  
  321      if(failures == 0)
  322      {
  323          std::cout
  324              << "[PASS] Section 35 ROS 2 teleop core"
  325              << std::endl;
  326  
  327          return 0;
  328      }
  329  
  330  
  331      std::cout
  332          << "[FAIL] Section 35 failures="
  333          << failures
  334          << std::endl;
  335  
  336  
  337      return 1;
  338  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include "booster_t2_ros_bridge/ros_teleop_core.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/ros_teleop_core.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2_ros_bridge/ros_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | using namespace booster_t2_ros_bridge; | Type, namespace or function declaration | Introduces using namespace booster_t2_ros_bridge;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | namespace | Statement / continuation | Contributes namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | bool Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 19 | bool condition, | Statement / continuation | Contributes bool condition, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | const std::string& name | Statement / continuation | Contributes const std::string& name to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | if(condition) | Branch, loop or handler | Controls the following block with if(condition). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | &lt;&lt; "[PASS] " | JSX or markup | Contributes &lt;&lt; "[PASS] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; name | JSX or markup | Contributes &lt;&lt; name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | &lt;&lt; "[FAIL] " | JSX or markup | Contributes &lt;&lt; "[FAIL] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; name | JSX or markup | Contributes &lt;&lt; name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | int failures = 0; | Assignment / declaration | Sets or initializes state with int failures = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | RosTeleopCore teleop( | Call, signature or argument list | Uses teleop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop |
| 53 | 80); | Statement / continuation | Contributes 80); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | RosTeleopCommand command; | Statement / continuation | Contributes RosTeleopCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | command.vx = | Statement / continuation | Contributes command.vx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | 0.08; | Statement / continuation | Contributes 0.08; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | command.vy = | Statement / continuation | Contributes command.vy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | 0.06; | Statement / continuation | Contributes 0.06; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | command.vyaw = | Statement / continuation | Contributes command.vyaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | 0.15; | Statement / continuation | Contributes 0.15; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | auto decision = | Statement / continuation | Contributes auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 70 | command); | Statement / continuation | Contributes command); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 75 | !decision.valid && | Statement / continuation | Contributes !decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | decision.stop_required && | Statement / continuation | Contributes decision.stop_required && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | decision.reason == | Statement / continuation | Contributes decision.reason == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | "DEADMAN_NOT_HELD", | Statement / continuation | Contributes "DEADMAN_NOT_HELD", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | "deadman required")) | Statement / continuation | Contributes "deadman required")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | teleop.SetDeadman( | Call, signature or argument list | Uses teleop.SetDeadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.SetDeadman |
| 86 | true); | Statement / continuation | Contributes true); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 91 | command); | Statement / continuation | Contributes command); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 96 | decision.valid && | Statement / continuation | Contributes decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | !decision.stop_required, | Statement / continuation | Contributes !decision.stop_required, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | "valid development command")) | Statement / continuation | Contributes "valid development command")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 105 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 106 | decision.dry_run_only, | Statement / continuation | Contributes decision.dry_run_only, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | "dry-run only")) | Statement / continuation | Contributes "dry-run only")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | RosTeleopCommand boundary; | Statement / continuation | Contributes RosTeleopCommand boundary; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | boundary.vx = | Statement / continuation | Contributes boundary.vx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | RosTeleopCore::kMaxVx; | Statement / continuation | Contributes RosTeleopCore::kMaxVx; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | boundary.vy = | Statement / continuation | Contributes boundary.vy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | -0.50; | Statement / continuation | Contributes -0.50; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | boundary.vyaw = | Statement / continuation | Contributes boundary.vyaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | 1.00; | Statement / continuation | Contributes 1.00; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 127 | boundary); | Statement / continuation | Contributes boundary); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 131 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 132 | decision.valid && | Statement / continuation | Contributes decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | decision.limits_ok, | Statement / continuation | Contributes decision.limits_ok, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | "limits accepted at exact boundary")) | Statement / continuation | Contributes "limits accepted at exact boundary")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | RosTeleopCommand limit_test; | Statement / continuation | Contributes RosTeleopCommand limit_test; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | limit_test.vx = | Statement / continuation | Contributes limit_test.vx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | RosTeleopCore::kMaxVx + 0.01; | Statement / continuation | Contributes RosTeleopCore::kMaxVx + 0.01; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 148 | limit_test); | Statement / continuation | Contributes limit_test); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 152 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 153 | !decision.valid && | Statement / continuation | Contributes !decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | decision.stop_required && | Statement / continuation | Contributes decision.stop_required && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | decision.reason == | Statement / continuation | Contributes decision.reason == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | "COMPONENT_LIMIT_REJECTED", | Statement / continuation | Contributes "COMPONENT_LIMIT_REJECTED", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | "vx limit rejection")) | Statement / continuation | Contributes "vx limit rejection")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | limit_test = | Statement / continuation | Contributes limit_test = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | RosTeleopCommand{}; | Statement / continuation | Contributes RosTeleopCommand{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | limit_test.vy = | Statement / continuation | Contributes limit_test.vy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | -0.51; | Statement / continuation | Contributes -0.51; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 172 | limit_test); | Statement / continuation | Contributes limit_test); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 176 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 177 | !decision.valid && | Statement / continuation | Contributes !decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | decision.stop_required, | Statement / continuation | Contributes decision.stop_required, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | "vy limit rejection")) | Statement / continuation | Contributes "vy limit rejection")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | limit_test = | Statement / continuation | Contributes limit_test = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | RosTeleopCommand{}; | Statement / continuation | Contributes RosTeleopCommand{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | limit_test.vyaw = | Statement / continuation | Contributes limit_test.vyaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | 1.01; | Statement / continuation | Contributes 1.01; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 194 | limit_test); | Statement / continuation | Contributes limit_test); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 198 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 199 | !decision.valid && | Statement / continuation | Contributes !decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | decision.stop_required, | Statement / continuation | Contributes decision.stop_required, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | "vyaw limit rejection")) | Statement / continuation | Contributes "vyaw limit rejection")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | RosTeleopCommand invalid; | Statement / continuation | Contributes RosTeleopCommand invalid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | invalid.vx = | Statement / continuation | Contributes invalid.vx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | std::numeric_limits&lt;double&gt;:: | Statement / continuation | Contributes std::numeric_limits&lt;double&gt;:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | quiet_NaN(); | Call, signature or argument list | Uses quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | quiet_NaN |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 216 | invalid); | Statement / continuation | Contributes invalid); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 220 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 221 | !decision.valid && | Statement / continuation | Contributes !decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | decision.stop_required && | Statement / continuation | Contributes decision.stop_required && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | decision.reason == | Statement / continuation | Contributes decision.reason == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | "NON_FINITE_COMMAND", | Statement / continuation | Contributes "NON_FINITE_COMMAND", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | "non-finite rejection")) | Statement / continuation | Contributes "non-finite rejection")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | teleop.SetExecuteRequested( | Call, signature or argument list | Uses teleop.SetExecuteRequested in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.SetExecuteRequested |
| 232 | true); | Statement / continuation | Contributes true); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 237 | command); | Statement / continuation | Contributes command); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 241 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 242 | decision.valid && | Statement / continuation | Contributes decision.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | decision.execute_requested && | Statement / continuation | Contributes decision.execute_requested && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | decision.dry_run_only, | Statement / continuation | Contributes decision.dry_run_only, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | "execute request remains dry-run")) | Statement / continuation | Contributes "execute request remains dry-run")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | teleop.SetDeadman( | Call, signature or argument list | Uses teleop.SetDeadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.SetDeadman |
| 252 | false); | Statement / continuation | Contributes false); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | teleop.CurrentDecision(); | Call, signature or argument list | Uses teleop.CurrentDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.CurrentDecision |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 260 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 261 | decision.stop_required && | Statement / continuation | Contributes decision.stop_required && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | decision.reason == | Statement / continuation | Contributes decision.reason == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | "DEADMAN_RELEASED", | Statement / continuation | Contributes "DEADMAN_RELEASED", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | "deadman release stop")) | Statement / continuation | Contributes "deadman release stop")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | teleop.SetDeadman( | Call, signature or argument list | Uses teleop.SetDeadman in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.SetDeadman |
| 271 | true); | Statement / continuation | Contributes true); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | teleop.AcceptCommand( | Call, signature or argument list | Uses teleop.AcceptCommand in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.AcceptCommand |
| 275 | command); | Statement / continuation | Contributes command); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 279 | std::chrono::milliseconds( | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 280 | 120)); | Statement / continuation | Contributes 120)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | decision = | Statement / continuation | Contributes decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | teleop.EvaluateWatchdog(); | Call, signature or argument list | Uses teleop.EvaluateWatchdog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | teleop.EvaluateWatchdog |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 288 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 289 | decision.stop_required && | Statement / continuation | Contributes decision.stop_required && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | !decision.watchdog_ok && | Statement / continuation | Contributes !decision.watchdog_ok && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | decision.reason == | Statement / continuation | Contributes decision.reason == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | "WATCHDOG_TIMEOUT", | Statement / continuation | Contributes "WATCHDOG_TIMEOUT", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | "watchdog timeout stop")) | Statement / continuation | Contributes "watchdog timeout stop")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | RosTeleopFormatter:: | Statement / continuation | Contributes RosTeleopFormatter:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | FormatDecision( | Call, signature or argument list | Uses FormatDecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatDecision |
| 302 | decision); | Statement / continuation | Contributes decision); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 307 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 311 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 312 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 313 | "\\"stop_required\\":true") != | Statement / continuation | Contributes "\\"stop_required\\":true") != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | std::string::npos, | Statement / continuation | Contributes std::string::npos, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | "teleop JSON")) | Statement / continuation | Contributes "teleop JSON")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | if(failures == 0) | Branch, loop or handler | Controls the following block with if(failures == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 322 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | &lt;&lt; "[PASS] Section 35 ROS 2 teleop core" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 35 ROS 2 teleop core" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 325 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 328 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | &lt;&lt; "[FAIL] Section 35 failures=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "[FAIL] Section 35 failures=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 333 | &lt;&lt; failures | JSX or markup | Contributes &lt;&lt; failures to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 334 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 338 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |


### Source group booster_t2_sim2real

<a id="f-6c8dabd54010e9"></a>

#### 10.137 Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/__init__.py

- Package and format booster_t2_sim2real · python · mode depends on caller. 0 lines.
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

<a id="f-82f767c47b85c2"></a>

#### 10.138 Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py

- Package and format booster_t2_sim2real · python · mode depends on caller. 141 lines.
- Role Record simulation feedback and preview observations beside live shadow feedback..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/motion_file.py](#f-8af5f25e140e84).
- Referenced by No incoming static filename match.
- Definitions Capture L20, main L133, __init__ L21, observe L43, start L59, finish L72, load L85, tick L104, cancel L125.

**Original source with line numbers**

```python
    1  """Record simulation feedback and preview observations beside live shadow feedback."""
    2  
    3  import json
    4  import math
    5  from pathlib import Path
    6  import time
    7  
    8  import rclpy
    9  from rclpy.clock import Clock, ClockType
   10  from rclpy.executors import ExternalShutdownException
   11  from rclpy.node import Node
   12  from rclpy.qos import qos_profile_sensor_data
   13  from sensor_msgs.msg import JointState
   14  from std_msgs.msg import String
   15  from std_srvs.srv import Trigger
   16  
   17  from .motion_file import save, validate
   18  
   19  
   20  class Capture(Node):
   21      def __init__(self):
   22          super().__init__("sim2real_motion_capture")
   23          self.mode = self.declare_parameter("mode", "SIM").value
   24          if self.mode not in ("SIM", "SHADOW", "REAL"):
   25              raise ValueError("Select SIM, SHADOW, or REAL")
   26          self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser()
   27          self.declare_parameter("preview_file", "")
   28          self.last_comparison = 0.0
   29          self.latest = None
   30          self.recording = None
   31          self.preview = []
   32          self.preview_origin = 0
   33          self.create_subscription(JointState, self.declare_parameter("joint_topic", "/joint_states").value,
   34                                   self.observe, qos_profile_sensor_data)
   35          self.status = self.create_publisher(String, "/sim2real/motion_status", 10)
   36          self.view = self.create_publisher(JointState, "/sim2real/preview/joint_states", 10)
   37          for name, handler in (("start_recording", self.start), ("save_recording", self.finish),
   38                                ("preview", self.load), ("cancel", self.cancel)):
   39              self.create_service(Trigger, f"/sim2real/{name}", handler)
   40          self.steady = Clock(clock_type=ClockType.STEADY_TIME)
   41          self.create_timer(.02, self.tick, clock=self.steady)
   42  
   43      def observe(self, msg):
   44          stamp = msg.header.stamp.sec * 1_000_000_000 + msg.header.stamp.nanosec
   45          if (stamp <= 0 or not msg.name or len(msg.position) != len(msg.name)
   46                  or len(set(msg.name)) != len(msg.name) or not all(map(math.isfinite, msg.position))):
   47              return
   48          self.latest = (msg, time.monotonic())
   49          if self.recording is None:
   50              return
   51          if msg.name != self.recording["joints"] or len(self.recording["samples"]) >= 30000:
   52              self.recording = None
   53              self.status.publish(String(data="Recording cancelled after joint layout change or sample limit"))
   54              return
   55          samples = self.recording["samples"]
   56          if not samples or stamp > samples[-1]["time_ns"]:
   57              samples.append({"time_ns": stamp, "positions": list(msg.position), "velocities": list(msg.velocity)})
   58  
   59      def start(self, _, response):
   60          if self.mode != "SIM" or self.recording is not None or not self.latest or time.monotonic() - self.latest[1] > 1:
   61              response.message = "Recording requires SIM mode and fresh joint feedback"
   62              return response
   63          msg = self.latest[0]
   64          self.recording = {"schema": 1, "model": "Booster T2", "type": "observed_joint_states",
   65                            "units": {"angular": "rad", "angular_velocity": "rad/s"},
   66                            "hardware_execution": "unsupported", "frame": msg.header.frame_id,
   67                            "joints": list(msg.name), "samples": []}
   68          response.success = True
   69          response.message = "Recording simulation observations"
   70          return response
   71  
   72      def finish(self, _, response):
   73          if self.recording is None:
   74              response.message = "No recording"
   75              return response
   76          try:
   77              response.message = str(save(self.directory, f"sim-{time.time_ns()}", self.recording))
   78          except (OSError, ValueError) as error:
   79              response.message = str(error)
   80              return response
   81          self.recording = None
   82          response.success = True
   83          return response
   84  
   85      def load(self, _, response):
   86          try:
   87              if self.mode != "SIM" and (not self.latest or time.monotonic() - self.latest[1] > 1):
   88                  raise ValueError("Preview requires fresh physical joint feedback in SHADOW and REAL")
   89              expected = None if self.mode == "SIM" else self.latest[0].name
   90              path = Path(self.get_parameter("preview_file").value).expanduser()
   91              if path.stat().st_size > 64_000_000:
   92                  raise ValueError("Motion file exceeds 64 MB")
   93              motion = validate(json.loads(path.read_text()), expected)
   94          except (OSError, ValueError, KeyError, TypeError) as error:
   95              response.message = str(error)
   96              return response
   97          self.preview = list(reversed(motion["samples"]))
   98          self.preview_names = motion["joints"]
   99          self.preview_origin = time.monotonic_ns() - self.preview[-1]["time_ns"]
  100          response.success = True
  101          response.message = "Publishing visualization-only joint preview"
  102          return response
  103  
  104      def tick(self):
  105          if self.preview and self.mode != "SIM":
  106              actual, received = self.latest
  107              if time.monotonic() - received > 1 or actual.name != self.preview_names:
  108                  self.preview.clear()
  109                  self.status.publish(String(data="Preview cancelled: physical joint feedback is stale or changed"))
  110  
  111          sample = None
  112          stamp = time.monotonic_ns() - self.preview_origin
  113          while self.preview and self.preview[-1]["time_ns"] <= stamp:
  114              sample = self.preview.pop()
  115          if sample:
  116              msg = JointState(name=self.preview_names, position=sample["positions"], velocity=sample["velocities"])
  117              msg.header.stamp = self.get_clock().now().to_msg()
  118              self.view.publish(msg)
  119              now = time.monotonic()
  120              if self.mode != "SIM" and now - self.last_comparison >= .5:
  121                  error = max(abs(a - b) for a, b in zip(sample["positions"], actual.position, strict=True))
  122                  self.status.publish(String(data=f"SHADOW maximum joint difference: {error:.3f} rad"))
  123                  self.last_comparison = now
  124  
  125      def cancel(self, _, response):
  126          self.recording = None
  127          self.preview.clear()
  128          response.success = True
  129          response.message = "Cancelled mapping-independent motion recording and preview"
  130          return response
  131  
  132  
  133  def main():
  134      with rclpy.init():
  135          node = Capture()
  136          try:
  137              rclpy.spin(node)
  138          except (KeyboardInterrupt, ExternalShutdownException):
  139              pass
  140          finally:
  141              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Record simulation feedback and preview observations beside live shadow feedback.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.clock import Clock, ClockType | Python import | from rclpy.clock import Clock, ClockType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from sensor_msgs.msg import JointState | Python import | from sensor_msgs.msg import JointState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from std_srvs.srv import Trigger | Python import | from std_srvs.srv import Trigger | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from .motion_file import save, validate | Python import | from .motion_file import save, validate | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | class Capture(Node): | Class definition | Binds Capture with bases Node. | Class body is evaluated when the definition is reached. | Capture |
| 21 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 22 | super().__init__("sim2real_motion_capture") | Function or method call | Applies super().__init__ to 'sim2real_motion_capture'. | Runs when Capture.__init__ reaches the expression. | super().__init__ |
| 23 | self.mode = self.declare_parameter("mode", "SIM").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'mode', 'SIM'. Runs in Capture.__init__. | self.declare_parameter |
| 24 | if self.mode not in ("SIM", "SHADOW", "REAL"): | Conditional | Checks self.mode not in ('SIM', 'SHADOW', 'REAL'). | Only the matching branch executes in Capture.__init__. | Branch body |
| 25 | raise ValueError("Select SIM, SHADOW, or REAL") | Exception | Raises ValueError('Select SIM, SHADOW, or REAL'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 26 | self.directory = Path(self.declare_parameter("motion_directory", "~/.ros/booster_motions").value).expanduser() | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'motion_directory', '~/.ros/booster_motions'. Runs in Capture.__init__. | self.declare_parameter |
| 27 | self.declare_parameter("preview_file", "") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'preview_file', ''. Runs in Capture.__init__. | self.declare_parameter |
| 28 | self.last_comparison = 0.0 | Assignment / annotation | Updates self.last_comparison from 0.0. | Evaluated in Capture.__init__; state changes may affect later calls. | self.last_comparison |
| 29 | self.latest = None | Assignment / annotation | Updates self.latest from None. | Evaluated in Capture.__init__; state changes may affect later calls. | self.latest |
| 30 | self.recording = None | Assignment / annotation | Updates self.recording from None. | Evaluated in Capture.__init__; state changes may affect later calls. | self.recording |
| 31 | self.preview = [] | Assignment / annotation | Updates self.preview from []. | Evaluated in Capture.__init__; state changes may affect later calls. | self.preview |
| 32 | self.preview_origin = 0 | Assignment / annotation | Updates self.preview_origin from 0. | Evaluated in Capture.__init__; state changes may affect later calls. | self.preview_origin |
| 33 | self.create_subscription(JointState, self.declare_parameter("joint_topic", "/joint_states").value, | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | JointState, self.declare_parameter('joint_topic', '/joint_states').value, self.observe, qos_profile_sensor_data. Runs in Capture.__init__. | self.create_subscription |
| 34 | self.observe, qos_profile_sensor_data) | Statement / continuation | Contributes self.observe, qos_profile_sensor_data) to the surrounding expression, declaration or configuration. | Interpreted in Capture.__init__; effects depend on adjacent lines. | Enclosing construct |
| 35 | self.status = self.create_publisher(String, "/sim2real/motion_status", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, '/sim2real/motion_status', 10. Runs in Capture.__init__. | self.create_publisher |
| 36 | self.view = self.create_publisher(JointState, "/sim2real/preview/joint_states", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | JointState, '/sim2real/preview/joint_states', 10. Runs in Capture.__init__. | self.create_publisher |
| 37 | for name, handler in (("start_recording", self.start), ("save_recording", self.finish), | Iteration | Binds (name, handler) for members of (('start_recording', self.start), ('save_recording', self.finish), ('preview', self.load), ('cancel', self.cancel)). | Repeats the enclosed operations in Capture.__init__. | Loop body |
| 38 | ("preview", self.load), ("cancel", self.cancel)): | Statement / continuation | Contributes ("preview", self.load), ("cancel", self.cancel)): to the surrounding expression, declaration or configuration. | Interpreted in Capture.__init__; effects depend on adjacent lines. | Enclosing construct |
| 39 | self.create_service(Trigger, f"/sim2real/{name}", handler) | Service server registration | Registers a request handler returning a typed response. | Trigger, f'/sim2real/{name}', handler. Runs in Capture.__init__. | self.create_service |
| 40 | self.steady = Clock(clock_type=ClockType.STEADY_TIME) | Assignment / annotation | Updates self.steady from Clock(clock_type=ClockType.STEADY_TIME). | Evaluated in Capture.__init__; state changes may affect later calls. | self.steady |
| 41 | self.create_timer(.02, self.tick, clock=self.steady) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.02, self.tick, clock=self.steady. Runs in Capture.__init__. | self.create_timer |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def observe(self, msg): | Function definition | Binds observe with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | observe |
| 44 | stamp = msg.header.stamp.sec * 1_000_000_000 + msg.header.stamp.nanosec | Assignment / annotation | Updates stamp from msg.header.stamp.sec * 1000000000 + msg.header.stamp.nanosec. | Evaluated in Capture.observe; state changes may affect later calls. | stamp |
| 45 | if (stamp &lt;= 0 or not msg.name or len(msg.position) != len(msg.name) | Conditional | Checks stamp &lt;= 0 or not msg.name or len(msg.position) != len(msg.name) or (len(set(msg.name)) != len(msg.name)) or (not all(map(math.isfinite, msg.position))). | Only the matching branch executes in Capture.observe. | Branch body |
| 46 | or len(set(msg.name)) != len(msg.name) or not all(map(math.isfinite, msg.position))): | Function or method call | Applies len to set(msg.name). | Runs when Capture.observe reaches the expression. | len |
| 47 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 48 | self.latest = (msg, time.monotonic()) | Assignment / annotation | Updates self.latest from (msg, time.monotonic()). | Evaluated in Capture.observe; state changes may affect later calls. | self.latest |
| 49 | if self.recording is None: | Conditional | Checks self.recording is None. | Only the matching branch executes in Capture.observe. | Branch body |
| 50 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 51 | if msg.name != self.recording["joints"] or len(self.recording["samples"]) &gt;= 30000: | Conditional | Checks msg.name != self.recording['joints'] or len(self.recording['samples']) &gt;= 30000. | Only the matching branch executes in Capture.observe. | Branch body |
| 52 | self.recording = None | Assignment / annotation | Updates self.recording from None. | Evaluated in Capture.observe; state changes may affect later calls. | self.recording |
| 53 | self.status.publish(String(data="Recording cancelled after joint layout change or sample limit")) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data='Recording cancelled after joint layout change or sample limit'). Runs in Capture.observe. | self.status.publish |
| 54 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 55 | samples = self.recording["samples"] | Assignment / annotation | Updates samples from self.recording['samples']. | Evaluated in Capture.observe; state changes may affect later calls. | samples |
| 56 | if not samples or stamp &gt; samples[-1]["time_ns"]: | Conditional | Checks not samples or stamp &gt; samples[-1]['time_ns']. | Only the matching branch executes in Capture.observe. | Branch body |
| 57 | samples.append({"time_ns": stamp, "positions": list(msg.position), "velocities": list(msg.velocity)}) | Function or method call | Applies samples.append to {'time_ns': stamp, 'positions': list(msg.position), 'velocities': list(msg.velocity)}. | Runs when Capture.observe reaches the expression. | samples.append |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | def start(self, _, response): | Function definition | Binds start with arguments self, _, response . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 60 | if self.mode != "SIM" or self.recording is not None or not self.latest or time.monotonic() - self.latest[1] &gt; 1: | Conditional | Checks self.mode != 'SIM' or self.recording is not None or (not self.latest) or (time.monotonic() - self.latest[1] &gt; 1). | Only the matching branch executes in Capture.start. | Branch body |
| 61 | response.message = "Recording requires SIM mode and fresh joint feedback" | Assignment / annotation | Updates response.message from 'Recording requires SIM mode and fresh joint feedback'. | Evaluated in Capture.start; state changes may affect later calls. | response.message |
| 62 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 63 | msg = self.latest[0] | Assignment / annotation | Updates msg from self.latest[0]. | Evaluated in Capture.start; state changes may affect later calls. | msg |
| 64 | self.recording = {"schema": 1, "model": "Booster T2", "type": "observed_joint_states", | Assignment / annotation | Updates self.recording from {'schema': 1, 'model': 'Booster T2', 'type': 'observed_joint_states', 'units': {'angular': 'rad', 'angular_velocity': 'rad/s'}, 'hardware_execution': 'unsuppor…. | Evaluated in Capture.start; state changes may affect later calls. | self.recording |
| 65 | "units": {"angular": "rad", "angular_velocity": "rad/s"}, | Statement / continuation | Contributes "units": {"angular": "rad", "angular_velocity": "rad/s"}, to the surrounding expression, declaration or configuration. | Interpreted in Capture.start; effects depend on adjacent lines. | Enclosing construct |
| 66 | "hardware_execution": "unsupported", "frame": msg.header.frame_id, | Statement / continuation | Contributes "hardware_execution": "unsupported", "frame": msg.header.frame_id, to the surrounding expression, declaration or configuration. | Interpreted in Capture.start; effects depend on adjacent lines. | Enclosing construct |
| 67 | "joints": list(msg.name), "samples": []} | Function or method call | Applies list to msg.name. | Runs when Capture.start reaches the expression. | list |
| 68 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in Capture.start; state changes may affect later calls. | response.success |
| 69 | response.message = "Recording simulation observations" | Assignment / annotation | Updates response.message from 'Recording simulation observations'. | Evaluated in Capture.start; state changes may affect later calls. | response.message |
| 70 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | def finish(self, _, response): | Function definition | Binds finish with arguments self, _, response . | Defines the callable during module or class initialization; body runs on invocation. | finish |
| 73 | if self.recording is None: | Conditional | Checks self.recording is None. | Only the matching branch executes in Capture.finish. | Branch body |
| 74 | response.message = "No recording" | Assignment / annotation | Updates response.message from 'No recording'. | Evaluated in Capture.finish; state changes may affect later calls. | response.message |
| 75 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 76 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Capture.finish; effects depend on adjacent lines. | Enclosing construct |
| 77 | response.message = str(save(self.directory, f"sim-{time.time_ns()}", self.recording)) | Assignment / annotation | Updates response.message from str(save(self.directory, f'sim-{time.time_ns()}', self.recording)). | Evaluated in Capture.finish; state changes may affect later calls. | response.message |
| 78 | except (OSError, ValueError) as error: | Statement / continuation | Contributes except (OSError, ValueError) as error: to the surrounding expression, declaration or configuration. | Interpreted in Capture.finish; effects depend on adjacent lines. | Enclosing construct |
| 79 | response.message = str(error) | Assignment / annotation | Updates response.message from str(error). | Evaluated in Capture.finish; state changes may affect later calls. | response.message |
| 80 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 81 | self.recording = None | Assignment / annotation | Updates self.recording from None. | Evaluated in Capture.finish; state changes may affect later calls. | self.recording |
| 82 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in Capture.finish; state changes may affect later calls. | response.success |
| 83 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def load(self, _, response): | Function definition | Binds load with arguments self, _, response . | Defines the callable during module or class initialization; body runs on invocation. | load |
| 86 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in Capture.load; effects depend on adjacent lines. | Enclosing construct |
| 87 | if self.mode != "SIM" and (not self.latest or time.monotonic() - self.latest[1] &gt; 1): | Conditional | Checks self.mode != 'SIM' and (not self.latest or time.monotonic() - self.latest[1] &gt; 1). | Only the matching branch executes in Capture.load. | Branch body |
| 88 | raise ValueError("Preview requires fresh physical joint feedback in SHADOW and REAL") | Exception | Raises ValueError('Preview requires fresh physical joint feedback in SHADOW and REAL'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 89 | expected = None if self.mode == "SIM" else self.latest[0].name | Assignment / annotation | Updates expected from None if self.mode == 'SIM' else self.latest[0].name. | Evaluated in Capture.load; state changes may affect later calls. | expected |
| 90 | path = Path(self.get_parameter("preview_file").value).expanduser() | ROS parameter lookup | Reads the current configured value. | 'preview_file'. Runs in Capture.load. | self.get_parameter |
| 91 | if path.stat().st_size &gt; 64_000_000: | Conditional | Checks path.stat().st_size &gt; 64000000. | Only the matching branch executes in Capture.load. | Branch body |
| 92 | raise ValueError("Motion file exceeds 64 MB") | Exception | Raises ValueError('Motion file exceeds 64 MB'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 93 | motion = validate(json.loads(path.read_text()), expected) | API call | Invokes path.read_text with the resolved arguments. | path.read_text. Runs in Capture.load. | path.read_text |
| 94 | except (OSError, ValueError, KeyError, TypeError) as error: | Statement / continuation | Contributes except (OSError, ValueError, KeyError, TypeError) as error: to the surrounding expression, declaration or configuration. | Interpreted in Capture.load; effects depend on adjacent lines. | Enclosing construct |
| 95 | response.message = str(error) | Assignment / annotation | Updates response.message from str(error). | Evaluated in Capture.load; state changes may affect later calls. | response.message |
| 96 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 97 | self.preview = list(reversed(motion["samples"])) | Assignment / annotation | Updates self.preview from list(reversed(motion['samples'])). | Evaluated in Capture.load; state changes may affect later calls. | self.preview |
| 98 | self.preview_names = motion["joints"] | Assignment / annotation | Updates self.preview_names from motion['joints']. | Evaluated in Capture.load; state changes may affect later calls. | self.preview_names |
| 99 | self.preview_origin = time.monotonic_ns() - self.preview[-1]["time_ns"] | Assignment / annotation | Updates self.preview_origin from time.monotonic_ns() - self.preview[-1]['time_ns']. | Evaluated in Capture.load; state changes may affect later calls. | self.preview_origin |
| 100 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in Capture.load; state changes may affect later calls. | response.success |
| 101 | response.message = "Publishing visualization-only joint preview" | Assignment / annotation | Updates response.message from 'Publishing visualization-only joint preview'. | Evaluated in Capture.load; state changes may affect later calls. | response.message |
| 102 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def tick(self): | Function definition | Binds tick with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | tick |
| 105 | if self.preview and self.mode != "SIM": | Conditional | Checks self.preview and self.mode != 'SIM'. | Only the matching branch executes in Capture.tick. | Branch body |
| 106 | actual, received = self.latest | Assignment / annotation | Updates (actual, received) from self.latest. | Evaluated in Capture.tick; state changes may affect later calls. | (actual, received) |
| 107 | if time.monotonic() - received &gt; 1 or actual.name != self.preview_names: | Conditional | Checks time.monotonic() - received &gt; 1 or actual.name != self.preview_names. | Only the matching branch executes in Capture.tick. | Branch body |
| 108 | self.preview.clear() | Function or method call | Applies self.preview.clear to the configured arguments. | Runs when Capture.tick reaches the expression. | self.preview.clear |
| 109 | self.status.publish(String(data="Preview cancelled: physical joint feedback is stale or changed")) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data='Preview cancelled: physical joint feedback is stale or changed'). Runs in Capture.tick. | self.status.publish |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | sample = None | Assignment / annotation | Updates sample from None. | Evaluated in Capture.tick; state changes may affect later calls. | sample |
| 112 | stamp = time.monotonic_ns() - self.preview_origin | Assignment / annotation | Updates stamp from time.monotonic_ns() - self.preview_origin. | Evaluated in Capture.tick; state changes may affect later calls. | stamp |
| 113 | while self.preview and self.preview[-1]["time_ns"] &lt;= stamp: | Conditional loop | Repeats while self.preview and self.preview[-1]['time_ns'] &lt;= stamp is true. | Runs until the guard changes or control exits. | Loop body |
| 114 | sample = self.preview.pop() | Assignment / annotation | Updates sample from self.preview.pop(). | Evaluated in Capture.tick; state changes may affect later calls. | sample |
| 115 | if sample: | Conditional | Checks sample. | Only the matching branch executes in Capture.tick. | Branch body |
| 116 | msg = JointState(name=self.preview_names, position=sample["positions"], velocity=sample["velocities"]) | Assignment / annotation | Updates msg from JointState(name=self.preview_names, position=sample['positions'], velocity=sample['velocities']). | Evaluated in Capture.tick; state changes may affect later calls. | msg |
| 117 | msg.header.stamp = self.get_clock().now().to_msg() | Assignment / annotation | Updates msg.header.stamp from self.get_clock().now().to_msg(). | Evaluated in Capture.tick; state changes may affect later calls. | msg.header.stamp |
| 118 | self.view.publish(msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | msg. Runs in Capture.tick. | self.view.publish |
| 119 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in Capture.tick; state changes may affect later calls. | now |
| 120 | if self.mode != "SIM" and now - self.last_comparison &gt;= .5: | Conditional | Checks self.mode != 'SIM' and now - self.last_comparison &gt;= 0.5. | Only the matching branch executes in Capture.tick. | Branch body |
| 121 | error = max(abs(a - b) for a, b in zip(sample["positions"], actual.position, strict=True)) | Assignment / annotation | Updates error from max((abs(a - b) for a, b in zip(sample['positions'], actual.position, strict=True))). | Evaluated in Capture.tick; state changes may affect later calls. | error |
| 122 | self.status.publish(String(data=f"SHADOW maximum joint difference: {error:.3f} rad")) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=f'SHADOW maximum joint difference: {error:.3f} rad'). Runs in Capture.tick. | self.status.publish |
| 123 | self.last_comparison = now | Assignment / annotation | Updates self.last_comparison from now. | Evaluated in Capture.tick; state changes may affect later calls. | self.last_comparison |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | def cancel(self, _, response): | Function definition | Binds cancel with arguments self, _, response . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 126 | self.recording = None | Assignment / annotation | Updates self.recording from None. | Evaluated in Capture.cancel; state changes may affect later calls. | self.recording |
| 127 | self.preview.clear() | Function or method call | Applies self.preview.clear to the configured arguments. | Runs when Capture.cancel reaches the expression. | self.preview.clear |
| 128 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in Capture.cancel; state changes may affect later calls. | response.success |
| 129 | response.message = "Cancelled mapping-independent motion recording and preview" | Assignment / annotation | Updates response.message from 'Cancelled mapping-independent motion recording and preview'. | Evaluated in Capture.cancel; state changes may affect later calls. | response.message |
| 130 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 134 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 135 | node = Capture() | Assignment / annotation | Updates node from Capture(). | Evaluated in main; state changes may affect later calls. | node |
| 136 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 137 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 138 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 139 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 141 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-8af5f25e140e84"></a>

#### 10.139 Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/motion_file.py

- Package and format booster_t2_sim2real · python · mode depends on caller. 51 lines.
- Role Validate and store observed joint motion without authorizing execution..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/capture.py](#f-82f767c47b85c2).
- Definitions validate L10, save L36.

**Original source with line numbers**

```python
    1  """Validate and store observed joint motion without authorizing execution."""
    2  
    3  import json
    4  import math
    5  from pathlib import Path
    6  import re
    7  from tempfile import NamedTemporaryFile
    8  
    9  
   10  def validate(motion, expected_joints=None):
   11      if motion["schema"] != 1 or motion["model"] != "Booster T2" or motion["type"] != "observed_joint_states":
   12          raise ValueError("Unsupported robot model or motion type")
   13      names = motion["joints"]
   14      if (not isinstance(names, list) or not names
   15              or not all(isinstance(name, str) and name for name in names) or len(set(names)) != len(names)):
   16          raise ValueError("Invalid joint names")
   17      if expected_joints is not None and names != list(expected_joints):
   18          raise ValueError("Joint names or ordering differ from current feedback")
   19      previous = -1
   20      if not motion["samples"]:
   21          raise ValueError("Motion has no samples")
   22      for sample in motion["samples"]:
   23          stamp = sample["time_ns"]
   24          if type(stamp) is not int or stamp <= previous:
   25              raise ValueError("Motion timestamps must strictly increase")
   26          previous = stamp
   27          for field in ("positions", "velocities"):
   28              values = sample[field]
   29              if field == "velocities" and not values:
   30                  continue
   31              if len(values) != len(names) or not all(type(v) in (int, float) and math.isfinite(v) for v in values):
   32                  raise ValueError(f"Invalid joint {field}")
   33      return motion
   34  
   35  
   36  def save(directory, name, motion):
   37      validate(motion)
   38      if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", name):
   39          raise ValueError("Use a simple motion name")
   40      directory = Path(directory)
   41      directory.mkdir(parents=True, exist_ok=True)
   42      with NamedTemporaryFile(dir=directory, mode="w", delete=False) as output:
   43          temporary = Path(output.name)
   44          try:
   45              json.dump(motion, output, allow_nan=False)
   46              output.close()
   47              destination = directory / f"{name}.json"
   48              temporary.replace(destination)
   49          finally:
   50              temporary.unlink(missing_ok=True)
   51      return destination
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Validate and store observed joint motion without authorizing execution.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import re | Python import | import re | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from tempfile import NamedTemporaryFile | Python import | from tempfile import NamedTemporaryFile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | def validate(motion, expected_joints=None): | Function definition | Binds validate with arguments motion, expected_joints=None . | Defines the callable during module or class initialization; body runs on invocation. | validate |
| 11 | if motion["schema"] != 1 or motion["model"] != "Booster T2" or motion["type"] != "observed_joint_states": | Conditional | Checks motion['schema'] != 1 or motion['model'] != 'Booster T2' or motion['type'] != 'observed_joint_states'. | Only the matching branch executes in validate. | Branch body |
| 12 | raise ValueError("Unsupported robot model or motion type") | Exception | Raises ValueError('Unsupported robot model or motion type'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 13 | names = motion["joints"] | Assignment / annotation | Updates names from motion['joints']. | Evaluated in validate; state changes may affect later calls. | names |
| 14 | if (not isinstance(names, list) or not names | Conditional | Checks not isinstance(names, list) or not names or (not all((isinstance(name, str) and name for name in names))) or (len(set(names)) != len(names)). | Only the matching branch executes in validate. | Branch body |
| 15 | or not all(isinstance(name, str) and name for name in names) or len(set(names)) != len(names)): | Function or method call | Applies all to (isinstance(name, str) and name for name in names). | Runs when validate reaches the expression. | all |
| 16 | raise ValueError("Invalid joint names") | Exception | Raises ValueError('Invalid joint names'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 17 | if expected_joints is not None and names != list(expected_joints): | Conditional | Checks expected_joints is not None and names != list(expected_joints). | Only the matching branch executes in validate. | Branch body |
| 18 | raise ValueError("Joint names or ordering differ from current feedback") | Exception | Raises ValueError('Joint names or ordering differ from current feedback'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 19 | previous = -1 | Assignment / annotation | Updates previous from -1. | Evaluated in validate; state changes may affect later calls. | previous |
| 20 | if not motion["samples"]: | Conditional | Checks not motion['samples']. | Only the matching branch executes in validate. | Branch body |
| 21 | raise ValueError("Motion has no samples") | Exception | Raises ValueError('Motion has no samples'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 22 | for sample in motion["samples"]: | Iteration | Binds sample for members of motion['samples']. | Repeats the enclosed operations in validate. | Loop body |
| 23 | stamp = sample["time_ns"] | Assignment / annotation | Updates stamp from sample['time_ns']. | Evaluated in validate; state changes may affect later calls. | stamp |
| 24 | if type(stamp) is not int or stamp &lt;= previous: | Conditional | Checks type(stamp) is not int or stamp &lt;= previous. | Only the matching branch executes in validate. | Branch body |
| 25 | raise ValueError("Motion timestamps must strictly increase") | Exception | Raises ValueError('Motion timestamps must strictly increase'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 26 | previous = stamp | Assignment / annotation | Updates previous from stamp. | Evaluated in validate; state changes may affect later calls. | previous |
| 27 | for field in ("positions", "velocities"): | Iteration | Binds field for members of ('positions', 'velocities'). | Repeats the enclosed operations in validate. | Loop body |
| 28 | values = sample[field] | Assignment / annotation | Updates values from sample[field]. | Evaluated in validate; state changes may affect later calls. | values |
| 29 | if field == "velocities" and not values: | Conditional | Checks field == 'velocities' and (not values). | Only the matching branch executes in validate. | Branch body |
| 30 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in validate; effects depend on adjacent lines. | Enclosing construct |
| 31 | if len(values) != len(names) or not all(type(v) in (int, float) and math.isfinite(v) for v in values): | Conditional | Checks len(values) != len(names) or not all((type(v) in (int, float) and math.isfinite(v) for v in values)). | Only the matching branch executes in validate. | Branch body |
| 32 | raise ValueError(f"Invalid joint {field}") | Exception | Raises ValueError(f'Invalid joint {field}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 33 | return motion | Return | Exits with motion. | Control and any result return to the caller. | Caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def save(directory, name, motion): | Function definition | Binds save with arguments directory, name, motion . | Defines the callable during module or class initialization; body runs on invocation. | save |
| 37 | validate(motion) | Function or method call | Applies validate to motion. | Runs when save reaches the expression. | validate |
| 38 | if not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", name): | Conditional | Checks not re.fullmatch('[A-Za-z0-9_-]{1,80}', name). | Only the matching branch executes in save. | Branch body |
| 39 | raise ValueError("Use a simple motion name") | Exception | Raises ValueError('Use a simple motion name'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 40 | directory = Path(directory) | Assignment / annotation | Updates directory from Path(directory). | Evaluated in save; state changes may affect later calls. | directory |
| 41 | directory.mkdir(parents=True, exist_ok=True) | Function or method call | Applies directory.mkdir to the configured arguments. | Runs when save reaches the expression. | directory.mkdir |
| 42 | with NamedTemporaryFile(dir=directory, mode="w", delete=False) as output: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 43 | temporary = Path(output.name) | Assignment / annotation | Updates temporary from Path(output.name). | Evaluated in save; state changes may affect later calls. | temporary |
| 44 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in save; effects depend on adjacent lines. | Enclosing construct |
| 45 | json.dump(motion, output, allow_nan=False) | Function or method call | Applies json.dump to motion, output. | Runs when save reaches the expression. | json.dump |
| 46 | output.close() | Function or method call | Applies output.close to the configured arguments. | Runs when save reaches the expression. | output.close |
| 47 | destination = directory / f"{name}.json" | Assignment / annotation | Updates destination from directory / f'{name}.json'. | Evaluated in save; state changes may affect later calls. | destination |
| 48 | temporary.replace(destination) | Function or method call | Applies temporary.replace to destination. | Runs when save reaches the expression. | temporary.replace |
| 49 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in save; effects depend on adjacent lines. | Enclosing construct |
| 50 | temporary.unlink(missing_ok=True) | Function or method call | Applies temporary.unlink to the configured arguments. | Runs when save reaches the expression. | temporary.unlink |
| 51 | return destination | Return | Exits with destination. | Control and any result return to the caller. | Caller |

<a id="f-626036cf7b7eba"></a>

#### 10.140 Booster_T2/ros2_ws/src/booster_t2_sim2real/booster_t2_sim2real/stationary_scan.py

- Package and format booster_t2_sim2real · python · mode depends on caller. 107 lines.
- Role Sweep the simulated head and hand synchronized observations to SLAM..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions Scan L16, main L99, __init__ L17, camera L37, joints L40, sensors_ready L46, start L52, begin L62, end L68, cancel L73, tick L80.

**Original source with line numbers**

```python
    1  """Sweep the simulated head and hand synchronized observations to SLAM."""
    2  
    3  import math
    4  import time
    5  
    6  import rclpy
    7  from rclpy.clock import Clock, ClockType
    8  from rclpy.executors import ExternalShutdownException
    9  from rclpy.node import Node
   10  from rclpy.qos import qos_profile_sensor_data
   11  from sensor_msgs.msg import CameraInfo, Image, JointState
   12  from std_msgs.msg import Float64, String
   13  from std_srvs.srv import Trigger
   14  
   15  
   16  class Scan(Node):
   17      def __init__(self):
   18          super().__init__("simulated_stationary_scan")
   19          self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value
   20          if not self.angles or not all(math.isfinite(x) and abs(x) <= .7 for x in self.angles):
   21              raise ValueError("Use simulated yaw viewpoints within ±0.7 rad")
   22          self.yaw = None
   23          self.frames = {}
   24          self.index = None
   25          self.settled = None
   26          self.yaw_pub = self.create_publisher(Float64, "/slam_validation/head/aa_head_yaw_joint", 1)
   27          self.status = self.create_publisher(String, "/auto_scan/status", 10)
   28          self.create_subscription(JointState, "/joint_states", self.joints, qos_profile_sensor_data)
   29          for kind, suffix in [(Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info")]:
   30              self.create_subscription(kind, f"/boostercamera/head/{suffix}",
   31                                       lambda msg, key=suffix: self.camera(msg, key), qos_profile_sensor_data)
   32          self.create_service(Trigger, "/auto_scan/start", self.start)
   33          self.create_service(Trigger, "/auto_scan/cancel", self.cancel)
   34          self.steady = Clock(clock_type=ClockType.STEADY_TIME)
   35          self.create_timer(.1, self.tick, clock=self.steady)
   36  
   37      def camera(self, msg, key):
   38          self.frames[key] = (time.monotonic(), msg.header.stamp.sec + msg.header.stamp.nanosec / 1e9)
   39  
   40      def joints(self, msg):
   41          if "aa_head_yaw_joint" in msg.name:
   42              index = msg.name.index("aa_head_yaw_joint")
   43              if index < len(msg.position) and math.isfinite(msg.position[index]):
   44                  self.yaw = (time.monotonic(), msg.position[index])
   45  
   46      def sensors_ready(self, now):
   47          if self.yaw is None or now - self.yaw[0] > 1 or len(self.frames) != 3:
   48              return False
   49          received, stamps = zip(*self.frames.values())
   50          return now - min(received) < 1 and min(stamps) > 0 and max(stamps) - min(stamps) < .25
   51  
   52      def start(self, _, response):
   53          if self.index is not None or not self.sensors_ready(time.monotonic()):
   54              response.message = "Wait for simulated head feedback and RGB-D before starting"
   55              return response
   56          self.index = 0
   57          self.begin()
   58          response.success = True
   59          response.message = "Simulated stationary scan started"
   60          return response
   61  
   62      def begin(self):
   63          self.deadline = time.monotonic() + 8
   64          self.settled = None
   65          self.yaw_pub.publish(Float64(data=self.angles[self.index]))
   66          self.status.publish(String(data=f"SCANNING {self.index + 1}/{len(self.angles)}"))
   67  
   68      def end(self, status):
   69          self.index = None
   70          self.yaw_pub.publish(Float64(data=0.))
   71          self.status.publish(String(data=status))
   72  
   73      def cancel(self, _, response):
   74          if self.index is not None:
   75              self.end("CANCELLED")
   76          response.success = True
   77          response.message = "Scan cancelled"
   78          return response
   79  
   80      def tick(self):
   81          if self.index is None:
   82              return
   83          now = time.monotonic()
   84          if now > self.deadline or not self.sensors_ready(now):
   85              self.end("FAULT: simulated head or RGB-D feedback unavailable")
   86          elif abs(self.yaw[1] - self.angles[self.index]) < .06:
   87              if self.settled is None:
   88                  self.settled = now
   89              elif now - self.settled > 1.25 and all(received > self.settled for received, _ in self.frames.values()):
   90                  self.index += 1
   91                  if self.index == len(self.angles):
   92                      self.end("COMPLETED")
   93                  else:
   94                      self.begin()
   95          else:
   96              self.settled = None
   97  
   98  
   99  def main():
  100      with rclpy.init():
  101          node = Scan()
  102          try:
  103              rclpy.spin(node)
  104          except (KeyboardInterrupt, ExternalShutdownException):
  105              pass
  106          finally:
  107              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Sweep the simulated head and hand synchronized observations to SLAM.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from rclpy.clock import Clock, ClockType | Python import | from rclpy.clock import Clock, ClockType | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from sensor_msgs.msg import CameraInfo, Image, JointState | Python import | from sensor_msgs.msg import CameraInfo, Image, JointState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from std_msgs.msg import Float64, String | Python import | from std_msgs.msg import Float64, String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from std_srvs.srv import Trigger | Python import | from std_srvs.srv import Trigger | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class Scan(Node): | Class definition | Binds Scan with bases Node. | Class body is evaluated when the definition is reached. | Scan |
| 17 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 18 | super().__init__("simulated_stationary_scan") | Function or method call | Applies super().__init__ to 'simulated_stationary_scan'. | Runs when Scan.__init__ reaches the expression. | super().__init__ |
| 19 | self.angles = self.declare_parameter("viewpoints_rad", [-.45, 0., .45, 0.]).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'viewpoints_rad', [-0.45, 0.0, 0.45, 0.0]. Runs in Scan.__init__. | self.declare_parameter |
| 20 | if not self.angles or not all(math.isfinite(x) and abs(x) &lt;= .7 for x in self.angles): | Conditional | Checks not self.angles or not all((math.isfinite(x) and abs(x) &lt;= 0.7 for x in self.angles)). | Only the matching branch executes in Scan.__init__. | Branch body |
| 21 | raise ValueError("Use simulated yaw viewpoints within ±0.7 rad") | Exception | Raises ValueError('Use simulated yaw viewpoints within ±0.7 rad'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 22 | self.yaw = None | Assignment / annotation | Updates self.yaw from None. | Evaluated in Scan.__init__; state changes may affect later calls. | self.yaw |
| 23 | self.frames = {} | Assignment / annotation | Updates self.frames from {}. | Evaluated in Scan.__init__; state changes may affect later calls. | self.frames |
| 24 | self.index = None | Assignment / annotation | Updates self.index from None. | Evaluated in Scan.__init__; state changes may affect later calls. | self.index |
| 25 | self.settled = None | Assignment / annotation | Updates self.settled from None. | Evaluated in Scan.__init__; state changes may affect later calls. | self.settled |
| 26 | self.yaw_pub = self.create_publisher(Float64, "/slam_validation/head/aa_head_yaw_joint", 1) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Float64, '/slam_validation/head/aa_head_yaw_joint', 1. Runs in Scan.__init__. | self.create_publisher |
| 27 | self.status = self.create_publisher(String, "/auto_scan/status", 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, '/auto_scan/status', 10. Runs in Scan.__init__. | self.create_publisher |
| 28 | self.create_subscription(JointState, "/joint_states", self.joints, qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | JointState, '/joint_states', self.joints, qos_profile_sensor_data. Runs in Scan.__init__. | self.create_subscription |
| 29 | for kind, suffix in [(Image, "rgb"), (Image, "depth"), (CameraInfo, "rgb/camera_info")]: | Iteration | Binds (kind, suffix) for members of [(Image, 'rgb'), (Image, 'depth'), (CameraInfo, 'rgb/camera_info')]. | Repeats the enclosed operations in Scan.__init__. | Loop body |
| 30 | self.create_subscription(kind, f"/boostercamera/head/{suffix}", | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | kind, f'/boostercamera/head/{suffix}', lambda msg, key=suffix: self.camera(msg, key), qos_profile_sensor_data. Runs in Scan.__init__. | self.create_subscription |
| 31 | lambda msg, key=suffix: self.camera(msg, key), qos_profile_sensor_data) | Function or method call | Applies self.camera to msg, key. | Runs when Scan.__init__ reaches the expression. | self.camera |
| 32 | self.create_service(Trigger, "/auto_scan/start", self.start) | Service server registration | Registers a request handler returning a typed response. | Trigger, '/auto_scan/start', self.start. Runs in Scan.__init__. | self.create_service |
| 33 | self.create_service(Trigger, "/auto_scan/cancel", self.cancel) | Service server registration | Registers a request handler returning a typed response. | Trigger, '/auto_scan/cancel', self.cancel. Runs in Scan.__init__. | self.create_service |
| 34 | self.steady = Clock(clock_type=ClockType.STEADY_TIME) | Assignment / annotation | Updates self.steady from Clock(clock_type=ClockType.STEADY_TIME). | Evaluated in Scan.__init__; state changes may affect later calls. | self.steady |
| 35 | self.create_timer(.1, self.tick, clock=self.steady) | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 0.1, self.tick, clock=self.steady. Runs in Scan.__init__. | self.create_timer |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | def camera(self, msg, key): | Function definition | Binds camera with arguments self, msg, key . | Defines the callable during module or class initialization; body runs on invocation. | camera |
| 38 | self.frames[key] = (time.monotonic(), msg.header.stamp.sec + msg.header.stamp.nanosec / 1e9) | Assignment / annotation | Updates self.frames[key] from (time.monotonic(), msg.header.stamp.sec + msg.header.stamp.nanosec / 1000000000.0). | Evaluated in Scan.camera; state changes may affect later calls. | self.frames[key] |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | def joints(self, msg): | Function definition | Binds joints with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | joints |
| 41 | if "aa_head_yaw_joint" in msg.name: | Conditional | Checks 'aa_head_yaw_joint' in msg.name. | Only the matching branch executes in Scan.joints. | Branch body |
| 42 | index = msg.name.index("aa_head_yaw_joint") | Assignment / annotation | Updates index from msg.name.index('aa_head_yaw_joint'). | Evaluated in Scan.joints; state changes may affect later calls. | index |
| 43 | if index &lt; len(msg.position) and math.isfinite(msg.position[index]): | Conditional | Checks index &lt; len(msg.position) and math.isfinite(msg.position[index]). | Only the matching branch executes in Scan.joints. | Branch body |
| 44 | self.yaw = (time.monotonic(), msg.position[index]) | Assignment / annotation | Updates self.yaw from (time.monotonic(), msg.position[index]). | Evaluated in Scan.joints; state changes may affect later calls. | self.yaw |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | def sensors_ready(self, now): | Function definition | Binds sensors_ready with arguments self, now . | Defines the callable during module or class initialization; body runs on invocation. | sensors_ready |
| 47 | if self.yaw is None or now - self.yaw[0] &gt; 1 or len(self.frames) != 3: | Conditional | Checks self.yaw is None or now - self.yaw[0] &gt; 1 or len(self.frames) != 3. | Only the matching branch executes in Scan.sensors_ready. | Branch body |
| 48 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 49 | received, stamps = zip(*self.frames.values()) | Assignment / annotation | Updates (received, stamps) from zip(*self.frames.values()). | Evaluated in Scan.sensors_ready; state changes may affect later calls. | (received, stamps) |
| 50 | return now - min(received) &lt; 1 and min(stamps) &gt; 0 and max(stamps) - min(stamps) &lt; .25 | Return | Exits with now - min(received) &lt; 1 and min(stamps) &gt; 0 and (max(stamps) - min(stamps) &lt; 0.25). | Control and any result return to the caller. | Caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def start(self, _, response): | Function definition | Binds start with arguments self, _, response . | Defines the callable during module or class initialization; body runs on invocation. | start |
| 53 | if self.index is not None or not self.sensors_ready(time.monotonic()): | Conditional | Checks self.index is not None or not self.sensors_ready(time.monotonic()). | Only the matching branch executes in Scan.start. | Branch body |
| 54 | response.message = "Wait for simulated head feedback and RGB-D before starting" | Assignment / annotation | Updates response.message from 'Wait for simulated head feedback and RGB-D before starting'. | Evaluated in Scan.start; state changes may affect later calls. | response.message |
| 55 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 56 | self.index = 0 | Assignment / annotation | Updates self.index from 0. | Evaluated in Scan.start; state changes may affect later calls. | self.index |
| 57 | self.begin() | Function or method call | Applies self.begin to the configured arguments. | Runs when Scan.start reaches the expression. | self.begin |
| 58 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in Scan.start; state changes may affect later calls. | response.success |
| 59 | response.message = "Simulated stationary scan started" | Assignment / annotation | Updates response.message from 'Simulated stationary scan started'. | Evaluated in Scan.start; state changes may affect later calls. | response.message |
| 60 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | def begin(self): | Function definition | Binds begin with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | begin |
| 63 | self.deadline = time.monotonic() + 8 | Assignment / annotation | Updates self.deadline from time.monotonic() + 8. | Evaluated in Scan.begin; state changes may affect later calls. | self.deadline |
| 64 | self.settled = None | Assignment / annotation | Updates self.settled from None. | Evaluated in Scan.begin; state changes may affect later calls. | self.settled |
| 65 | self.yaw_pub.publish(Float64(data=self.angles[self.index])) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Float64(data=self.angles[self.index]). Runs in Scan.begin. | self.yaw_pub.publish |
| 66 | self.status.publish(String(data=f"SCANNING {self.index + 1}/{len(self.angles)}")) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=f'SCANNING {self.index + 1}/{len(self.angles)}'). Runs in Scan.begin. | self.status.publish |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | def end(self, status): | Function definition | Binds end with arguments self, status . | Defines the callable during module or class initialization; body runs on invocation. | end |
| 69 | self.index = None | Assignment / annotation | Updates self.index from None. | Evaluated in Scan.end; state changes may affect later calls. | self.index |
| 70 | self.yaw_pub.publish(Float64(data=0.)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Float64(data=0.0). Runs in Scan.end. | self.yaw_pub.publish |
| 71 | self.status.publish(String(data=status)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=status). Runs in Scan.end. | self.status.publish |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def cancel(self, _, response): | Function definition | Binds cancel with arguments self, _, response . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 74 | if self.index is not None: | Conditional | Checks self.index is not None. | Only the matching branch executes in Scan.cancel. | Branch body |
| 75 | self.end("CANCELLED") | Function or method call | Applies self.end to 'CANCELLED'. | Runs when Scan.cancel reaches the expression. | self.end |
| 76 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in Scan.cancel; state changes may affect later calls. | response.success |
| 77 | response.message = "Scan cancelled" | Assignment / annotation | Updates response.message from 'Scan cancelled'. | Evaluated in Scan.cancel; state changes may affect later calls. | response.message |
| 78 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def tick(self): | Function definition | Binds tick with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | tick |
| 81 | if self.index is None: | Conditional | Checks self.index is None. | Only the matching branch executes in Scan.tick. | Branch body |
| 82 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 83 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in Scan.tick; state changes may affect later calls. | now |
| 84 | if now &gt; self.deadline or not self.sensors_ready(now): | Conditional | Checks now &gt; self.deadline or not self.sensors_ready(now). | Only the matching branch executes in Scan.tick. | Branch body |
| 85 | self.end("FAULT: simulated head or RGB-D feedback unavailable") | Function or method call | Applies self.end to 'FAULT: simulated head or RGB-D feedback unavailable'. | Runs when Scan.tick reaches the expression. | self.end |
| 86 | elif abs(self.yaw[1] - self.angles[self.index]) &lt; .06: | Conditional | Checks abs(self.yaw[1] - self.angles[self.index]) &lt; 0.06. | Only the matching branch executes in Scan.tick. | Branch body |
| 87 | if self.settled is None: | Conditional | Checks self.settled is None. | Only the matching branch executes in Scan.tick. | Branch body |
| 88 | self.settled = now | Assignment / annotation | Updates self.settled from now. | Evaluated in Scan.tick; state changes may affect later calls. | self.settled |
| 89 | elif now - self.settled &gt; 1.25 and all(received &gt; self.settled for received, _ in self.frames.values()): | Conditional | Checks now - self.settled &gt; 1.25 and all((received &gt; self.settled for received, _ in self.frames.values())). | Only the matching branch executes in Scan.tick. | Branch body |
| 90 | self.index += 1 | Assignment / annotation | Updates self.index from 1. | Evaluated in Scan.tick; state changes may affect later calls. | self.index |
| 91 | if self.index == len(self.angles): | Conditional | Checks self.index == len(self.angles). | Only the matching branch executes in Scan.tick. | Branch body |
| 92 | self.end("COMPLETED") | Function or method call | Applies self.end to 'COMPLETED'. | Runs when Scan.tick reaches the expression. | self.end |
| 93 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in Scan.tick; effects depend on adjacent lines. | Enclosing construct |
| 94 | self.begin() | Function or method call | Applies self.begin to the configured arguments. | Runs when Scan.tick reaches the expression. | self.begin |
| 95 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in Scan.tick; effects depend on adjacent lines. | Enclosing construct |
| 96 | self.settled = None | Assignment / annotation | Updates self.settled from None. | Evaluated in Scan.tick; state changes may affect later calls. | self.settled |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 100 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 101 | node = Scan() | Assignment / annotation | Updates node from Scan(). | Evaluated in main; state changes may affect later calls. | node |
| 102 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 103 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 104 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 105 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 107 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-b33fffa0e89400"></a>

#### 10.141 Booster_T2/ros2_ws/src/booster_t2_sim2real/package.xml

- Package and format booster_t2_sim2real · xml · mode depends on caller. 14 lines.
- Role ROS package metadata and dependency declaration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```xml
    1  <?xml version="1.0"?>
    2  <package format="3">
    3    <name>booster_t2_sim2real</name>
    4    <version>0.1.0</version>
    5    <description>Motion recording and stationary RGB-D capture</description>
    6    <maintainer email="robot-development-team@example.com">Booster T2 development</maintainer>
    7    <license>Apache-2.0</license>
    8    <buildtool_depend>ament_python</buildtool_depend>
    9    <exec_depend>sensor_msgs</exec_depend>
   10    <exec_depend>std_msgs</exec_depend>
   11    <exec_depend>std_srvs</exec_depend>
   12    <exec_depend>rclpy</exec_depend>
   13    <export><build_type>ament_python</build_type></export>
   14  </package>
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | &lt;?xml version="1.0"?&gt; | Statement / continuation | Contributes &lt;?xml version="1.0"?&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | &lt;package format="3"&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |
| 3 | &lt;name&gt;booster_t2_sim2real&lt;/name&gt; | Markup element | Defines or closes the name element. | Parsed by the owning manifest, model or markup loader. | name |
| 4 | &lt;version&gt;0.1.0&lt;/version&gt; | Markup element | Defines or closes the version element. | Parsed by the owning manifest, model or markup loader. | version |
| 5 | &lt;description&gt;Motion recording and stationary RGB-D capture&lt;/description&gt; | Markup element | Defines or closes the description element. | Parsed by the owning manifest, model or markup loader. | description |
| 6 | &lt;maintainer email="robot-development-team@example.com"&gt;Booster T2 development&lt;/maintainer&gt; | Markup element | Defines or closes the maintainer element. | Parsed by the owning manifest, model or markup loader. | maintainer |
| 7 | &lt;license&gt;Apache-2.0&lt;/license&gt; | Markup element | Defines or closes the license element. | Parsed by the owning manifest, model or markup loader. | license |
| 8 | &lt;buildtool_depend&gt;ament_python&lt;/buildtool_depend&gt; | Markup element | Defines or closes the buildtool_depend element. | Parsed by the owning manifest, model or markup loader. | buildtool_depend |
| 9 | &lt;exec_depend&gt;sensor_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 10 | &lt;exec_depend&gt;std_msgs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 11 | &lt;exec_depend&gt;std_srvs&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 12 | &lt;exec_depend&gt;rclpy&lt;/exec_depend&gt; | Markup element | Defines or closes the exec_depend element. | Parsed by the owning manifest, model or markup loader. | exec_depend |
| 13 | &lt;export&gt;&lt;build_type&gt;ament_python&lt;/build_type&gt;&lt;/export&gt; | Markup element | Defines or closes the export element. | Parsed by the owning manifest, model or markup loader. | export |
| 14 | &lt;/package&gt; | Markup element | Defines or closes the package element. | Parsed by the owning manifest, model or markup loader. | package |

<a id="f-fa055d473a5cff"></a>

#### 10.142 Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.cfg

- Package and format booster_t2_sim2real · ini · mode depends on caller. 4 lines.
- Role Package build, installation or entry-point configuration.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```ini
    1  [develop]
    2  script_dir=$base/lib/booster_t2_sim2real
    3  [install]
    4  install_scripts=$base/lib/booster_t2_sim2real
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | [develop] | Statement / continuation | Contributes [develop] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | script_dir=$base/lib/booster_t2_sim2real | Configuration field | Sets script_dir to $base/lib/booster_t2_sim2real. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | [install] | Statement / continuation | Contributes [install] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | install_scripts=$base/lib/booster_t2_sim2real | Configuration field | Sets install_scripts to $base/lib/booster_t2_sim2real. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-54224d84f746a7"></a>

#### 10.143 Booster_T2/ros2_ws/src/booster_t2_sim2real/setup.py

- Package and format booster_t2_sim2real · python · mode depends on caller. 16 lines.
- Role Package build, installation or entry-point configuration.
- Entry Python package build.
- References [Booster_T2/ros2_ws/src/booster_t2_bringup/setup.py](part_001.md#f-a5f80dd1cb652b), [Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py](part_001.md#f-24d7b710c5dfc6), [Booster_T2/ros2_ws/src/booster_t2_perception/setup.py](part_013.md#f-58d49e9773c1a4), [Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py](part_013.md#f-785a879426ea7a), [Booster_T2/ros2_ws/src/booster_t2_slam/setup.py](part_016.md#f-c9ba31604b9e47).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_bringup/setup.py](part_001.md#f-a5f80dd1cb652b), [Booster_T2/ros2_ws/src/booster_t2_native_adapter/setup.py](part_001.md#f-24d7b710c5dfc6), [Booster_T2/ros2_ws/src/booster_t2_perception/setup.py](part_013.md#f-58d49e9773c1a4), [Booster_T2/ros2_ws/src/booster_t2_retarget/setup.py](part_013.md#f-785a879426ea7a), [Booster_T2/ros2_ws/src/booster_t2_slam/setup.py](part_016.md#f-c9ba31604b9e47).

**Original source with line numbers**

```python
    1  from glob import glob
    2  
    3  from setuptools import setup
    4  
    5  
    6  setup(
    7      name="booster_t2_sim2real",
    8      version="0.1.0",
    9      packages=["booster_t2_sim2real"],
   10      data_files=[
   11          ("share/ament_index/resource_index/packages", ["resource/booster_t2_sim2real"]),
   12          ("share/booster_t2_sim2real", ["package.xml"]),
   13          ("share/booster_t2_sim2real/launch", glob("launch/*.launch.py")),
   14      ],
   15      entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']},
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
| 7 | name="booster_t2_sim2real", | Statement / continuation | Contributes name="booster_t2_sim2real", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | version="0.1.0", | Statement / continuation | Contributes version="0.1.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | packages=["booster_t2_sim2real"], | Statement / continuation | Contributes packages=["booster_t2_sim2real"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | data_files=[ | Statement / continuation | Contributes data_files=[ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ("share/ament_index/resource_index/packages", ["resource/booster_t2_sim2real"]), | Statement / continuation | Contributes ("share/ament_index/resource_index/packages", ["resource/booster_t2_sim2real"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ("share/booster_t2_sim2real", ["package.xml"]), | Statement / continuation | Contributes ("share/booster_t2_sim2real", ["package.xml"]), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ("share/booster_t2_sim2real/launch", glob("launch/*.launch.py")), | Function or method call | Applies glob to 'launch/*.launch.py'. | Runs when module / file scope reaches the expression. | glob |
| 14 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']}, | Statement / continuation | Contributes entry_points={"console_scripts": ['capture = booster_t2_sim2real.capture:main', 'stationary_scan = booster_t2_sim2real.stationary_scan:main']}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |


### Source group booster_t2_slam

<a id="f-e37da9492b70c2"></a>

#### 10.144 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/__init__.py

- Package and format booster_t2_slam · python · mode depends on caller. 0 lines.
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

<a id="f-aa63424dc2a47a"></a>

#### 10.145 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/autonomy_permit.py

- Package and format booster_t2_slam · python · mode depends on caller. 54 lines.
- Role Hold a local mouse button to authorize the fitted SDK motion bridge..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions main L9, publish L21, stop L25, press L30, tick L35.

**Original source with line numbers**

```python
    1  """Hold a local mouse button to authorize the fitted SDK motion bridge."""
    2  
    3  import tkinter as tk
    4  
    5  import rclpy
    6  from std_msgs.msg import Bool
    7  
    8  
    9  def main():
   10      with rclpy.init():
   11          node = rclpy.create_node("autonomy_permit")
   12          topics = ("/booster_t2/teleop/deadman", "/booster_t2/teleop/execute_enable",
   13                    "/booster_t2/autonomy/permit")
   14          publishers = [node.create_publisher(Bool, topic, 1) for topic in topics]
   15          window = tk.Tk()
   16          window.title("Booster T2 autonomy permit")
   17          button = tk.Button(window, text="Hold to permit autonomous motion", padx=24, pady=18)
   18          button.pack()
   19          held = False
   20  
   21          def publish(value):
   22              for publisher in publishers:
   23                  publisher.publish(Bool(data=value))
   24  
   25          def stop(_event=None):
   26              nonlocal held
   27              held = False
   28              publish(False)
   29  
   30          def press(_event):
   31              nonlocal held
   32              held = True
   33              publish(True)
   34  
   35          def tick():
   36              if not rclpy.ok():
   37                  window.quit()
   38                  return
   39              if held:
   40                  publish(True)
   41              window.after(100, tick)
   42  
   43          button.bind("<ButtonPress-1>", press)
   44          window.bind("<ButtonRelease-1>", stop)
   45          button.bind("<Leave>", stop)
   46          window.bind("<FocusOut>", stop)
   47          window.bind("<Escape>", stop)
   48          window.after(100, tick)
   49          try:
   50              window.mainloop()
   51          finally:
   52              if rclpy.ok():
   53                  stop()
   54              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Hold a local mouse button to authorize the fitted SDK motion bridge.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import tkinter as tk | Python import | import tkinter as tk | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from std_msgs.msg import Bool | Python import | from std_msgs.msg import Bool | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 10 | with rclpy.init(): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 11 | node = rclpy.create_node("autonomy_permit") | API call | Invokes rclpy.create_node with the resolved arguments. | 'autonomy_permit'. Runs in main. | rclpy.create_node |
| 12 | topics = ("/booster_t2/teleop/deadman", "/booster_t2/teleop/execute_enable", | Assignment / annotation | Updates topics from ('/booster_t2/teleop/deadman', '/booster_t2/teleop/execute_enable', '/booster_t2/autonomy/permit'). | Evaluated in main; state changes may affect later calls. | topics |
| 13 | "/booster_t2/autonomy/permit") | Statement / continuation | Contributes "/booster_t2/autonomy/permit") to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 14 | publishers = [node.create_publisher(Bool, topic, 1) for topic in topics] | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Bool, topic, 1. Runs in main. | node.create_publisher |
| 15 | window = tk.Tk() | Assignment / annotation | Updates window from tk.Tk(). | Evaluated in main; state changes may affect later calls. | window |
| 16 | window.title("Booster T2 autonomy permit") | Function or method call | Applies window.title to 'Booster T2 autonomy permit'. | Runs when main reaches the expression. | window.title |
| 17 | button = tk.Button(window, text="Hold to permit autonomous motion", padx=24, pady=18) | Assignment / annotation | Updates button from tk.Button(window, text='Hold to permit autonomous motion', padx=24, pady=18). | Evaluated in main; state changes may affect later calls. | button |
| 18 | button.pack() | Function or method call | Applies button.pack to the configured arguments. | Runs when main reaches the expression. | button.pack |
| 19 | held = False | Assignment / annotation | Updates held from False. | Evaluated in main; state changes may affect later calls. | held |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | def publish(value): | Function definition | Binds publish with arguments value . | Defines the callable during module or class initialization; body runs on invocation. | publish |
| 22 | for publisher in publishers: | Iteration | Binds publisher for members of publishers. | Repeats the enclosed operations in main.publish. | Loop body |
| 23 | publisher.publish(Bool(data=value)) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | Bool(data=value). Runs in main.publish. | publisher.publish |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | def stop(_event=None): | Function definition | Binds stop with arguments _event=None . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 26 | nonlocal held | Statement / continuation | Contributes nonlocal held to the surrounding expression, declaration or configuration. | Interpreted in main.stop; effects depend on adjacent lines. | Enclosing construct |
| 27 | held = False | Assignment / annotation | Updates held from False. | Evaluated in main.stop; state changes may affect later calls. | held |
| 28 | publish(False) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | False. Runs in main.stop. | publish |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def press(_event): | Function definition | Binds press with arguments _event . | Defines the callable during module or class initialization; body runs on invocation. | press |
| 31 | nonlocal held | Statement / continuation | Contributes nonlocal held to the surrounding expression, declaration or configuration. | Interpreted in main.press; effects depend on adjacent lines. | Enclosing construct |
| 32 | held = True | Assignment / annotation | Updates held from True. | Evaluated in main.press; state changes may affect later calls. | held |
| 33 | publish(True) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | True. Runs in main.press. | publish |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def tick(): | Function definition | Binds tick with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | tick |
| 36 | if not rclpy.ok(): | Conditional | Checks not rclpy.ok(). | Only the matching branch executes in main.tick. | Branch body |
| 37 | window.quit() | Function or method call | Applies window.quit to the configured arguments. | Runs when main.tick reaches the expression. | window.quit |
| 38 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 39 | if held: | Conditional | Checks held. | Only the matching branch executes in main.tick. | Branch body |
| 40 | publish(True) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | True. Runs in main.tick. | publish |
| 41 | window.after(100, tick) | Function or method call | Applies window.after to 100, tick. | Runs when main.tick reaches the expression. | window.after |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | button.bind("&lt;ButtonPress-1&gt;", press) | Function or method call | Applies button.bind to '&lt;ButtonPress-1&gt;', press. | Runs when main reaches the expression. | button.bind |
| 44 | window.bind("&lt;ButtonRelease-1&gt;", stop) | Function or method call | Applies window.bind to '&lt;ButtonRelease-1&gt;', stop. | Runs when main reaches the expression. | window.bind |
| 45 | button.bind("&lt;Leave&gt;", stop) | Function or method call | Applies button.bind to '&lt;Leave&gt;', stop. | Runs when main reaches the expression. | button.bind |
| 46 | window.bind("&lt;FocusOut&gt;", stop) | Function or method call | Applies window.bind to '&lt;FocusOut&gt;', stop. | Runs when main reaches the expression. | window.bind |
| 47 | window.bind("&lt;Escape&gt;", stop) | Function or method call | Applies window.bind to '&lt;Escape&gt;', stop. | Runs when main reaches the expression. | window.bind |
| 48 | window.after(100, tick) | Function or method call | Applies window.after to 100, tick. | Runs when main reaches the expression. | window.after |
| 49 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 50 | window.mainloop() | Function or method call | Applies window.mainloop to the configured arguments. | Runs when main reaches the expression. | window.mainloop |
| 51 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 52 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 53 | stop() | Function or method call | Applies stop to the configured arguments. | Runs when main reaches the expression. | stop |
| 54 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-78ab9c6e8c1021"></a>

#### 10.146 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/benchmark_slam.py

- Package and format booster_t2_slam · python · mode depends on caller. 216 lines.
- Role Exercise only the native Gazebo SLAM sensor carrier and compare pose tracks..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions angle L22, wrap L27, coordinates L31, errors L36, main L80, relative_start L51, relative_increments L65, gz_publish L88, clock_update L98, truth_update L104, joint_update L110, read_estimate L113, step L123, velocity L138.

**Original source with line numbers**

```python
    1  """Exercise only the native Gazebo SLAM sensor carrier and compare pose tracks."""
    2  
    3  import argparse
    4  import json
    5  import math
    6  import os
    7  from pathlib import Path
    8  import subprocess
    9  import time
   10  
   11  import numpy as np
   12  import rclpy
   13  from rclpy.qos import qos_profile_sensor_data
   14  from rclpy.time import Time
   15  from rosgraph_msgs.msg import Clock
   16  from rtabmap_msgs.msg import Info
   17  from sensor_msgs.msg import JointState
   18  from tf2_msgs.msg import TFMessage
   19  from tf2_ros import Buffer, TransformException, TransformListener
   20  
   21  
   22  def angle(rotation):
   23      x, y, z, w = rotation.x, rotation.y, rotation.z, rotation.w
   24      return math.atan2(2 * (w*z + x*y), 1 - 2 * (y*y + z*z))
   25  
   26  
   27  def wrap(value):
   28      return np.arctan2(np.sin(value), np.cos(value))
   29  
   30  
   31  def coordinates(transform):
   32      p, q = transform.translation, transform.rotation
   33      return [p.x, p.y, angle(q)]
   34  
   35  
   36  def errors(truth, estimated):
   37      if len(truth) < 3 or len(estimated) < 3:
   38          return None
   39      reference = np.asarray(truth)
   40      estimate = np.asarray(estimated)
   41      times = estimate[:, 0]
   42      indices = np.clip(np.searchsorted(reference[:, 0], times), 1, len(reference)-1)
   43      previous = indices - 1
   44      indices = np.where(abs(reference[previous, 0] - times) < abs(reference[indices, 0] - times),
   45                         previous, indices)
   46      valid = abs(reference[indices, 0] - times) <= 0.12
   47      ref, est = reference[indices[valid]], estimate[valid]
   48      if len(ref) < 3:
   49          return None
   50  
   51      def relative_start(track):
   52          # Match only the initial frame, with no fitted scale or trajectory alignment.
   53          yaw = track[0, 3]
   54          rotation = np.array([[math.cos(yaw), -math.sin(yaw)], [math.sin(yaw), math.cos(yaw)]])
   55          xy = (track[:, 1:3] - track[0, 1:3]) @ rotation
   56          return np.column_stack((xy, wrap(track[:, 3] - yaw)))
   57  
   58      ref_local, est_local = relative_start(ref), relative_start(est)
   59      position = np.linalg.norm(ref_local[:, :2] - est_local[:, :2], axis=1)
   60      yaw_error = wrap(ref_local[:, 2] - est_local[:, 2])
   61      lag = np.searchsorted(est[:, 0], est[:, 0] + 1.)
   62      idx = np.flatnonzero(lag < len(est))
   63      end = lag[idx]
   64  
   65      def relative_increments(track):
   66          delta = track[end, :2] - track[idx, :2]
   67          cosine, sine = np.cos(track[idx, 2]), np.sin(track[idx, 2])
   68          return np.column_stack((cosine*delta[:, 0] + sine*delta[:, 1],
   69                                  -sine*delta[:, 0] + cosine*delta[:, 1]))
   70  
   71      rpe = np.linalg.norm(relative_increments(ref_local)-relative_increments(est_local), axis=1)
   72      return {
   73          "matched_samples": int(len(ref)), "ate_xy_rmse_m": float(np.sqrt(np.mean(position**2))),
   74          "yaw_rmse_deg": float(np.rad2deg(np.sqrt(np.mean(yaw_error**2)))),
   75          "rpe_xy_1s_rmse_m": float(np.sqrt(np.mean(rpe**2))) if len(rpe) else None,
   76          "ground_truth_displacement_m": float(np.linalg.norm(ref_local[-1, :2])),
   77      }
   78  
   79  
   80  def main():
   81      parser = argparse.ArgumentParser(description=__doc__)
   82      parser.add_argument("--output", type=Path, required=True)
   83      parser.add_argument("--rtabmap-pid", type=int, help="Sample CPU and memory for this local PID")
   84      args = parser.parse_args()
   85      if not os.getenv("GZ_PARTITION"):
   86          parser.error("Set GZ_PARTITION to the running, isolated Gazebo validation simulation.")
   87  
   88      def gz_publish(topic, msg_type, payload):
   89          subprocess.run(["gz", "topic", "-t", topic, "-m", f"gz.msgs.{msg_type}", "-p", payload],
   90                         check=True, timeout=6, capture_output=True)
   91  
   92      true_path, estimated_path, updates = [], [], []
   93      sim = [None]
   94      advanced_at = [None]
   95      joints = {}
   96      results = {}
   97  
   98      def clock_update(message):
   99          stamp = message.clock.sec + 1e-9 * message.clock.nanosec
  100          if sim[0] != stamp:
  101              sim[0] = stamp
  102              advanced_at[0] = time.monotonic()
  103  
  104      def truth_update(message):
  105          for transform in message.transforms:
  106              if transform.child_frame_id.split("::")[-1] == "booster_rgbd_rig":
  107                  stamp = transform.header.stamp
  108                  true_path.append([stamp.sec + stamp.nanosec * 1e-9, *coordinates(transform.transform)])
  109  
  110      def joint_update(message):
  111          joints.update(zip(message.name, message.position, strict=True))
  112  
  113      def read_estimate():
  114          try:
  115              tf = buffer.lookup_transform("map", "base_footprint", Time())
  116              stamp = tf.header.stamp
  117              seconds = stamp.sec + stamp.nanosec * 1e-9
  118              if not estimated_path or seconds > estimated_path[-1][0] + 0.095:
  119                  estimated_path.append([seconds, *coordinates(tf.transform)])
  120          except TransformException:
  121              pass
  122  
  123      def step(duration):
  124          limit = sim[0] + duration
  125          deadline = time.monotonic() + max(25., 6. * duration)
  126          while sim[0] < limit:
  127              now = time.monotonic()
  128              if now - advanced_at[0] > 8.0:
  129                  raise RuntimeError(
  130                      f"ROS /clock last advanced to {sim[0]:.3f}s over 8s ago. "
  131                      "Check that Gazebo is playing and the slam_clock_bridge is running."
  132                  )
  133              if now >= deadline:
  134                  raise RuntimeError("Gazebo clock is advancing too slowly to complete this benchmark step.")
  135              rclpy.spin_once(node, timeout_sec=0.04)
  136              read_estimate()
  137  
  138      def velocity(x, yaw):
  139          gz_publish("/booster_corridor/cmd_vel", "Twist", f"linear: {{x: {x}}} angular: {{z: {yaw}}}")
  140  
  141      with rclpy.init(args=[]):
  142          node = rclpy.create_node("benchmark_booster_t2_slam")
  143          buffer = Buffer()
  144          listener = TransformListener(buffer, node)
  145          node.create_subscription(Clock, "/clock", clock_update, qos_profile_sensor_data)
  146          node.create_subscription(TFMessage, "/booster_rgbd/ground_truth", truth_update, qos_profile_sensor_data)
  147          node.create_subscription(JointState, "/joint_states", joint_update, qos_profile_sensor_data)
  148          node.create_subscription(Info, "/rtabmap/info", lambda msg: updates.append(
  149              msg.header.stamp.sec + 1e-9 * msg.header.stamp.nanosec), qos_profile_sensor_data)
  150          started = False
  151          try:
  152              deadline = time.monotonic() + 25.
  153              while sim[0] is None and time.monotonic() < deadline:
  154                  rclpy.spin_once(node, timeout_sec=0.2)
  155              if sim[0] is None:
  156                  raise RuntimeError(
  157                      "No ROS /clock samples in 25s. Verify both shells use the same "
  158                      "ROS_DOMAIN_ID and that the Gazebo SLAM launch is running."
  159                  )
  160              started = True
  161              step(2)
  162              start = true_path[-1] if true_path else None
  163              step(2)
  164              results["stationary_ground_truth_xy_drift_m"] = (
  165                  float(np.linalg.norm(np.subtract(true_path[-1][1:3], start[1:3]))) if start else None)
  166              for joint, target in (("aa_head_yaw_joint", 0.40), ("head_pitch_joint", -0.20)):
  167                  initial = buffer.lookup_transform("base_footprint", "head_booster_stereo_rgb_link", Time())
  168                  gz_publish(f"/slam_validation/head/{joint}", "Double", f"data: {target}")
  169                  step(2)
  170                  moved = buffer.lookup_transform("base_footprint", "head_booster_stereo_rgb_link", Time())
  171                  q0, q1 = initial.transform.rotation, moved.transform.rotation
  172                  dot = q0.x*q1.x + q0.y*q1.y + q0.z*q1.z + q0.w*q1.w
  173                  results[joint] = {"measured_rad": joints.get(joint),
  174                                    "camera_tf_change_rad": 2*math.acos(min(1., abs(dot)))}
  175                  gz_publish(f"/slam_validation/head/{joint}", "Double", "data: 0")
  176                  step(1)
  177              for index in range(4):
  178                  before = true_path[-1] if true_path else None
  179                  velocity(0.26, 0.)
  180                  step(3)
  181                  velocity(0., 0.)
  182                  step(0.45)
  183                  straight = true_path[-1] if true_path else None
  184                  velocity(0., 0.65)
  185                  step(math.pi / (2 * 0.65))
  186                  velocity(0., 0.)
  187                  step(0.45)
  188                  turned = true_path[-1] if true_path else None
  189                  if index == 0 and before and straight and turned:
  190                      results["first_straight_xy_m"] = float(np.linalg.norm(np.subtract(straight[1:3], before[1:3])))
  191                      results["first_turn_rad"] = float(wrap(turned[3] - straight[3]))
  192              step(3)
  193          finally:
  194              try:
  195                  if started:
  196                      velocity(0., 0.)
  197              finally:
  198                  del listener
  199                  node.destroy_node()
  200      results["trajectory"] = errors(true_path, estimated_path)
  201      results["recorded_ground_truth_samples"] = len(true_path)
  202      results["recorded_estimate_samples"] = len(estimated_path)
  203      results["rtabmap_updates_hz"] = (len(updates)-1)/(updates[-1]-updates[0]) if len(updates)>1 else None
  204      if args.rtabmap_pid:
  205          ps = subprocess.run(["ps", "-p", str(args.rtabmap_pid), "-o", "pcpu=,rss="],
  206                              capture_output=True, text=True, check=True, timeout=3)
  207          cpu, rss = map(float, ps.stdout.split())
  208          results["rtabmap_cpu_percent_process_average"] = cpu
  209          results["rtabmap_rss_mib"] = rss / 1024
  210      args.output.write_text(json.dumps(results, indent=2) + "\n")
  211      print(json.dumps(results, indent=2))
  212      return 0
  213  
  214  
  215  if __name__ == "__main__":
  216      raise SystemExit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Exercise only the native Gazebo SLAM sensor carrier and compare pose tracks.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from rosgraph_msgs.msg import Clock | Python import | from rosgraph_msgs.msg import Clock | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from rtabmap_msgs.msg import Info | Python import | from rtabmap_msgs.msg import Info | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from sensor_msgs.msg import JointState | Python import | from sensor_msgs.msg import JointState | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from tf2_msgs.msg import TFMessage | Python import | from tf2_msgs.msg import TFMessage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def angle(rotation): | Function definition | Binds angle with arguments rotation . | Defines the callable during module or class initialization; body runs on invocation. | angle |
| 23 | x, y, z, w = rotation.x, rotation.y, rotation.z, rotation.w | Assignment / annotation | Updates (x, y, z, w) from (rotation.x, rotation.y, rotation.z, rotation.w). | Evaluated in angle; state changes may affect later calls. | (x, y, z, w) |
| 24 | return math.atan2(2 * (w*z + x*y), 1 - 2 * (y*y + z*z)) | Return | Exits with math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z)). | Control and any result return to the caller. | Caller |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | def wrap(value): | Function definition | Binds wrap with arguments value . | Defines the callable during module or class initialization; body runs on invocation. | wrap |
| 28 | return np.arctan2(np.sin(value), np.cos(value)) | Return | Exits with np.arctan2(np.sin(value), np.cos(value)). | Control and any result return to the caller. | Caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | def coordinates(transform): | Function definition | Binds coordinates with arguments transform . | Defines the callable during module or class initialization; body runs on invocation. | coordinates |
| 32 | p, q = transform.translation, transform.rotation | Assignment / annotation | Updates (p, q) from (transform.translation, transform.rotation). | Evaluated in coordinates; state changes may affect later calls. | (p, q) |
| 33 | return [p.x, p.y, angle(q)] | Return | Exits with [p.x, p.y, angle(q)]. | Control and any result return to the caller. | Caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def errors(truth, estimated): | Function definition | Binds errors with arguments truth, estimated . | Defines the callable during module or class initialization; body runs on invocation. | errors |
| 37 | if len(truth) &lt; 3 or len(estimated) &lt; 3: | Conditional | Checks len(truth) &lt; 3 or len(estimated) &lt; 3. | Only the matching branch executes in errors. | Branch body |
| 38 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 39 | reference = np.asarray(truth) | Assignment / annotation | Updates reference from np.asarray(truth). | Evaluated in errors; state changes may affect later calls. | reference |
| 40 | estimate = np.asarray(estimated) | Assignment / annotation | Updates estimate from np.asarray(estimated). | Evaluated in errors; state changes may affect later calls. | estimate |
| 41 | times = estimate[:, 0] | Assignment / annotation | Updates times from estimate[:, 0]. | Evaluated in errors; state changes may affect later calls. | times |
| 42 | indices = np.clip(np.searchsorted(reference[:, 0], times), 1, len(reference)-1) | Assignment / annotation | Updates indices from np.clip(np.searchsorted(reference[:, 0], times), 1, len(reference) - 1). | Evaluated in errors; state changes may affect later calls. | indices |
| 43 | previous = indices - 1 | Assignment / annotation | Updates previous from indices - 1. | Evaluated in errors; state changes may affect later calls. | previous |
| 44 | indices = np.where(abs(reference[previous, 0] - times) &lt; abs(reference[indices, 0] - times), | Assignment / annotation | Updates indices from np.where(abs(reference[previous, 0] - times) &lt; abs(reference[indices, 0] - times), previous, indices). | Evaluated in errors; state changes may affect later calls. | indices |
| 45 | previous, indices) | Statement / continuation | Contributes previous, indices) to the surrounding expression, declaration or configuration. | Interpreted in errors; effects depend on adjacent lines. | Enclosing construct |
| 46 | valid = abs(reference[indices, 0] - times) &lt;= 0.12 | Assignment / annotation | Updates valid from abs(reference[indices, 0] - times) &lt;= 0.12. | Evaluated in errors; state changes may affect later calls. | valid |
| 47 | ref, est = reference[indices[valid]], estimate[valid] | Assignment / annotation | Updates (ref, est) from (reference[indices[valid]], estimate[valid]). | Evaluated in errors; state changes may affect later calls. | (ref, est) |
| 48 | if len(ref) &lt; 3: | Conditional | Checks len(ref) &lt; 3. | Only the matching branch executes in errors. | Branch body |
| 49 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def relative_start(track): | Function definition | Binds relative_start with arguments track . | Defines the callable during module or class initialization; body runs on invocation. | relative_start |
| 52 | # Match only the initial frame, with no fitted scale or trajectory alignment. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | yaw = track[0, 3] | Assignment / annotation | Updates yaw from track[0, 3]. | Evaluated in errors.relative_start; state changes may affect later calls. | yaw |
| 54 | rotation = np.array([[math.cos(yaw), -math.sin(yaw)], [math.sin(yaw), math.cos(yaw)]]) | Assignment / annotation | Updates rotation from np.array([[math.cos(yaw), -math.sin(yaw)], [math.sin(yaw), math.cos(yaw)]]). | Evaluated in errors.relative_start; state changes may affect later calls. | rotation |
| 55 | xy = (track[:, 1:3] - track[0, 1:3]) @ rotation | Assignment / annotation | Updates xy from (track[:, 1:3] - track[0, 1:3]) @ rotation. | Evaluated in errors.relative_start; state changes may affect later calls. | xy |
| 56 | return np.column_stack((xy, wrap(track[:, 3] - yaw))) | Return | Exits with np.column_stack((xy, wrap(track[:, 3] - yaw))). | Control and any result return to the caller. | Caller |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | ref_local, est_local = relative_start(ref), relative_start(est) | Assignment / annotation | Updates (ref_local, est_local) from (relative_start(ref), relative_start(est)). | Evaluated in errors; state changes may affect later calls. | (ref_local, est_local) |
| 59 | position = np.linalg.norm(ref_local[:, :2] - est_local[:, :2], axis=1) | Assignment / annotation | Updates position from np.linalg.norm(ref_local[:, :2] - est_local[:, :2], axis=1). | Evaluated in errors; state changes may affect later calls. | position |
| 60 | yaw_error = wrap(ref_local[:, 2] - est_local[:, 2]) | Assignment / annotation | Updates yaw_error from wrap(ref_local[:, 2] - est_local[:, 2]). | Evaluated in errors; state changes may affect later calls. | yaw_error |
| 61 | lag = np.searchsorted(est[:, 0], est[:, 0] + 1.) | Assignment / annotation | Updates lag from np.searchsorted(est[:, 0], est[:, 0] + 1.0). | Evaluated in errors; state changes may affect later calls. | lag |
| 62 | idx = np.flatnonzero(lag &lt; len(est)) | Assignment / annotation | Updates idx from np.flatnonzero(lag &lt; len(est)). | Evaluated in errors; state changes may affect later calls. | idx |
| 63 | end = lag[idx] | Assignment / annotation | Updates end from lag[idx]. | Evaluated in errors; state changes may affect later calls. | end |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | def relative_increments(track): | Function definition | Binds relative_increments with arguments track . | Defines the callable during module or class initialization; body runs on invocation. | relative_increments |
| 66 | delta = track[end, :2] - track[idx, :2] | Assignment / annotation | Updates delta from track[end, :2] - track[idx, :2]. | Evaluated in errors.relative_increments; state changes may affect later calls. | delta |
| 67 | cosine, sine = np.cos(track[idx, 2]), np.sin(track[idx, 2]) | Assignment / annotation | Updates (cosine, sine) from (np.cos(track[idx, 2]), np.sin(track[idx, 2])). | Evaluated in errors.relative_increments; state changes may affect later calls. | (cosine, sine) |
| 68 | return np.column_stack((cosine*delta[:, 0] + sine*delta[:, 1], | Return | Exits with np.column_stack((cosine * delta[:, 0] + sine * delta[:, 1], -sine * delta[:, 0] + cosine * delta[:, 1])). | Control and any result return to the caller. | Caller |
| 69 | -sine*delta[:, 0] + cosine*delta[:, 1])) | Statement / continuation | Contributes -sine*delta[:, 0] + cosine*delta[:, 1])) to the surrounding expression, declaration or configuration. | Interpreted in errors.relative_increments; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | rpe = np.linalg.norm(relative_increments(ref_local)-relative_increments(est_local), axis=1) | Assignment / annotation | Updates rpe from np.linalg.norm(relative_increments(ref_local) - relative_increments(est_local), axis=1). | Evaluated in errors; state changes may affect later calls. | rpe |
| 72 | return { | Return | Exits with {'matched_samples': int(len(ref)), 'ate_xy_rmse_m': float(np.sqrt(np.mean(position ** 2))), 'yaw_rmse_deg': float(np.rad2deg(np.sqrt(np.mean(yaw…. | Control and any result return to the caller. | Caller |
| 73 | "matched_samples": int(len(ref)), "ate_xy_rmse_m": float(np.sqrt(np.mean(position**2))), | Function or method call | Applies int to len(ref). | Runs when errors reaches the expression. | int |
| 74 | "yaw_rmse_deg": float(np.rad2deg(np.sqrt(np.mean(yaw_error**2)))), | Function or method call | Applies float to np.rad2deg(np.sqrt(np.mean(yaw_error ** 2))). | Runs when errors reaches the expression. | float |
| 75 | "rpe_xy_1s_rmse_m": float(np.sqrt(np.mean(rpe**2))) if len(rpe) else None, | Function or method call | Applies len to rpe. | Runs when errors reaches the expression. | len |
| 76 | "ground_truth_displacement_m": float(np.linalg.norm(ref_local[-1, :2])), | Function or method call | Applies float to np.linalg.norm(ref_local[-1, :2]). | Runs when errors reaches the expression. | float |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 81 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 82 | parser.add_argument("--output", type=Path, required=True) | Function or method call | Applies parser.add_argument to '--output'. | Runs when main reaches the expression. | parser.add_argument |
| 83 | parser.add_argument("--rtabmap-pid", type=int, help="Sample CPU and memory for this local PID") | Function or method call | Applies parser.add_argument to '--rtabmap-pid'. | Runs when main reaches the expression. | parser.add_argument |
| 84 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 85 | if not os.getenv("GZ_PARTITION"): | Conditional | Checks not os.getenv('GZ_PARTITION'). | Only the matching branch executes in main. | Branch body |
| 86 | parser.error("Set GZ_PARTITION to the running, isolated Gazebo validation simulation.") | Function or method call | Applies parser.error to 'Set GZ_PARTITION to the running, isolated Gazebo validation simulation.'. | Runs when main reaches the expression. | parser.error |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def gz_publish(topic, msg_type, payload): | Function definition | Binds gz_publish with arguments topic, msg_type, payload . | Defines the callable during module or class initialization; body runs on invocation. | gz_publish |
| 89 | subprocess.run(["gz", "topic", "-t", topic, "-m", f"gz.msgs.{msg_type}", "-p", payload], | API call | Invokes subprocess.run with the resolved arguments. | ['gz', 'topic', '-t', topic, '-m', f'gz.msgs.{msg_type}', '-p', payload], check=True, timeout=6, capture_output=True. Runs in main.gz_publish. | subprocess.run |
| 90 | check=True, timeout=6, capture_output=True) | Statement / continuation | Contributes check=True, timeout=6, capture_output=True) to the surrounding expression, declaration or configuration. | Interpreted in main.gz_publish; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | true_path, estimated_path, updates = [], [], [] | Assignment / annotation | Updates (true_path, estimated_path, updates) from ([], [], []). | Evaluated in main; state changes may affect later calls. | (true_path, estimated_path, updates) |
| 93 | sim = [None] | Assignment / annotation | Updates sim from [None]. | Evaluated in main; state changes may affect later calls. | sim |
| 94 | advanced_at = [None] | Assignment / annotation | Updates advanced_at from [None]. | Evaluated in main; state changes may affect later calls. | advanced_at |
| 95 | joints = {} | Assignment / annotation | Updates joints from {}. | Evaluated in main; state changes may affect later calls. | joints |
| 96 | results = {} | Assignment / annotation | Updates results from {}. | Evaluated in main; state changes may affect later calls. | results |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | def clock_update(message): | Function definition | Binds clock_update with arguments message . | Defines the callable during module or class initialization; body runs on invocation. | clock_update |
| 99 | stamp = message.clock.sec + 1e-9 * message.clock.nanosec | Assignment / annotation | Updates stamp from message.clock.sec + 1e-09 * message.clock.nanosec. | Evaluated in main.clock_update; state changes may affect later calls. | stamp |
| 100 | if sim[0] != stamp: | Conditional | Checks sim[0] != stamp. | Only the matching branch executes in main.clock_update. | Branch body |
| 101 | sim[0] = stamp | Assignment / annotation | Updates sim[0] from stamp. | Evaluated in main.clock_update; state changes may affect later calls. | sim[0] |
| 102 | advanced_at[0] = time.monotonic() | Assignment / annotation | Updates advanced_at[0] from time.monotonic(). | Evaluated in main.clock_update; state changes may affect later calls. | advanced_at[0] |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def truth_update(message): | Function definition | Binds truth_update with arguments message . | Defines the callable during module or class initialization; body runs on invocation. | truth_update |
| 105 | for transform in message.transforms: | Iteration | Binds transform for members of message.transforms. | Repeats the enclosed operations in main.truth_update. | Loop body |
| 106 | if transform.child_frame_id.split("::")[-1] == "booster_rgbd_rig": | Conditional | Checks transform.child_frame_id.split('::')[-1] == 'booster_rgbd_rig'. | Only the matching branch executes in main.truth_update. | Branch body |
| 107 | stamp = transform.header.stamp | Assignment / annotation | Updates stamp from transform.header.stamp. | Evaluated in main.truth_update; state changes may affect later calls. | stamp |
| 108 | true_path.append([stamp.sec + stamp.nanosec * 1e-9, *coordinates(transform.transform)]) | Function or method call | Applies true_path.append to [stamp.sec + stamp.nanosec * 1e-09, *coordinates(transform.transform)]. | Runs when main.truth_update reaches the expression. | true_path.append |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | def joint_update(message): | Function definition | Binds joint_update with arguments message . | Defines the callable during module or class initialization; body runs on invocation. | joint_update |
| 111 | joints.update(zip(message.name, message.position, strict=True)) | Function or method call | Applies joints.update to zip(message.name, message.position, strict=True). | Runs when main.joint_update reaches the expression. | joints.update |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def read_estimate(): | Function definition | Binds read_estimate with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | read_estimate |
| 114 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main.read_estimate; effects depend on adjacent lines. | Enclosing construct |
| 115 | tf = buffer.lookup_transform("map", "base_footprint", Time()) | Assignment / annotation | Updates tf from buffer.lookup_transform('map', 'base_footprint', Time()). | Evaluated in main.read_estimate; state changes may affect later calls. | tf |
| 116 | stamp = tf.header.stamp | Assignment / annotation | Updates stamp from tf.header.stamp. | Evaluated in main.read_estimate; state changes may affect later calls. | stamp |
| 117 | seconds = stamp.sec + stamp.nanosec * 1e-9 | Assignment / annotation | Updates seconds from stamp.sec + stamp.nanosec * 1e-09. | Evaluated in main.read_estimate; state changes may affect later calls. | seconds |
| 118 | if not estimated_path or seconds &gt; estimated_path[-1][0] + 0.095: | Conditional | Checks not estimated_path or seconds &gt; estimated_path[-1][0] + 0.095. | Only the matching branch executes in main.read_estimate. | Branch body |
| 119 | estimated_path.append([seconds, *coordinates(tf.transform)]) | Function or method call | Applies estimated_path.append to [seconds, *coordinates(tf.transform)]. | Runs when main.read_estimate reaches the expression. | estimated_path.append |
| 120 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in main.read_estimate; effects depend on adjacent lines. | Enclosing construct |
| 121 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | def step(duration): | Function definition | Binds step with arguments duration . | Defines the callable during module or class initialization; body runs on invocation. | step |
| 124 | limit = sim[0] + duration | Assignment / annotation | Updates limit from sim[0] + duration. | Evaluated in main.step; state changes may affect later calls. | limit |
| 125 | deadline = time.monotonic() + max(25., 6. * duration) | Assignment / annotation | Updates deadline from time.monotonic() + max(25.0, 6.0 * duration). | Evaluated in main.step; state changes may affect later calls. | deadline |
| 126 | while sim[0] &lt; limit: | Conditional loop | Repeats while sim[0] &lt; limit is true. | Runs until the guard changes or control exits. | Loop body |
| 127 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in main.step; state changes may affect later calls. | now |
| 128 | if now - advanced_at[0] &gt; 8.0: | Conditional | Checks now - advanced_at[0] &gt; 8.0. | Only the matching branch executes in main.step. | Branch body |
| 129 | raise RuntimeError( | Exception | Raises RuntimeError(f'ROS /clock last advanced to {sim[0]:.3f}s over 8s ago. Check that Gazebo is playing and the slam_clock_bridge is running.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 130 | f"ROS /clock last advanced to {sim[0]:.3f}s over 8s ago. " | Statement / continuation | Contributes f"ROS /clock last advanced to {sim[0]:.3f}s over 8s ago. " to the surrounding expression, declaration or configuration. | Interpreted in main.step; effects depend on adjacent lines. | Enclosing construct |
| 131 | "Check that Gazebo is playing and the slam_clock_bridge is running." | Statement / continuation | Contributes "Check that Gazebo is playing and the slam_clock_bridge is running." to the surrounding expression, declaration or configuration. | Interpreted in main.step; effects depend on adjacent lines. | Enclosing construct |
| 132 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | if now &gt;= deadline: | Conditional | Checks now &gt;= deadline. | Only the matching branch executes in main.step. | Branch body |
| 134 | raise RuntimeError("Gazebo clock is advancing too slowly to complete this benchmark step.") | Exception | Raises RuntimeError('Gazebo clock is advancing too slowly to complete this benchmark step.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 135 | rclpy.spin_once(node, timeout_sec=0.04) | API call | Invokes rclpy.spin_once with the resolved arguments. | node, timeout_sec=0.04. Runs in main.step. | rclpy.spin_once |
| 136 | read_estimate() | Function or method call | Applies read_estimate to the configured arguments. | Runs when main.step reaches the expression. | read_estimate |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | def velocity(x, yaw): | Function definition | Binds velocity with arguments x, yaw . | Defines the callable during module or class initialization; body runs on invocation. | velocity |
| 139 | gz_publish("/booster_corridor/cmd_vel", "Twist", f"linear: {{x: {x}}} angular: {{z: {yaw}}}") | Function or method call | Applies gz_publish to '/booster_corridor/cmd_vel', 'Twist', f'linear: {{x: {x}}} angular: {{z: {yaw}}}'. | Runs when main.velocity reaches the expression. | gz_publish |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | with rclpy.init(args=[]): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 142 | node = rclpy.create_node("benchmark_booster_t2_slam") | API call | Invokes rclpy.create_node with the resolved arguments. | 'benchmark_booster_t2_slam'. Runs in main. | rclpy.create_node |
| 143 | buffer = Buffer() | Assignment / annotation | Updates buffer from Buffer(). | Evaluated in main; state changes may affect later calls. | buffer |
| 144 | listener = TransformListener(buffer, node) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | buffer, node. Runs in main. | TransformListener |
| 145 | node.create_subscription(Clock, "/clock", clock_update, qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Clock, '/clock', clock_update, qos_profile_sensor_data. Runs in main. | node.create_subscription |
| 146 | node.create_subscription(TFMessage, "/booster_rgbd/ground_truth", truth_update, qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | TFMessage, '/booster_rgbd/ground_truth', truth_update, qos_profile_sensor_data. Runs in main. | node.create_subscription |
| 147 | node.create_subscription(JointState, "/joint_states", joint_update, qos_profile_sensor_data) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | JointState, '/joint_states', joint_update, qos_profile_sensor_data. Runs in main. | node.create_subscription |
| 148 | node.create_subscription(Info, "/rtabmap/info", lambda msg: updates.append( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Info, '/rtabmap/info', lambda msg: updates.append(msg.header.stamp.sec + 1e-09 * msg.header.stamp.nanosec), qos_profile_sensor_data. Runs in main. | node.create_subscription |
| 149 | msg.header.stamp.sec + 1e-9 * msg.header.stamp.nanosec), qos_profile_sensor_data) | Statement / continuation | Contributes msg.header.stamp.sec + 1e-9 * msg.header.stamp.nanosec), qos_profile_sensor_data) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 150 | started = False | Assignment / annotation | Updates started from False. | Evaluated in main; state changes may affect later calls. | started |
| 151 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 152 | deadline = time.monotonic() + 25. | Assignment / annotation | Updates deadline from time.monotonic() + 25.0. | Evaluated in main; state changes may affect later calls. | deadline |
| 153 | while sim[0] is None and time.monotonic() &lt; deadline: | Conditional loop | Repeats while sim[0] is None and time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 154 | rclpy.spin_once(node, timeout_sec=0.2) | API call | Invokes rclpy.spin_once with the resolved arguments. | node, timeout_sec=0.2. Runs in main. | rclpy.spin_once |
| 155 | if sim[0] is None: | Conditional | Checks sim[0] is None. | Only the matching branch executes in main. | Branch body |
| 156 | raise RuntimeError( | Exception | Raises RuntimeError('No ROS /clock samples in 25s. Verify both shells use the same ROS_DOMAIN_ID and that the Gazebo SLAM launch is running.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 157 | "No ROS /clock samples in 25s. Verify both shells use the same " | Statement / continuation | Contributes "No ROS /clock samples in 25s. Verify both shells use the same " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 158 | "ROS_DOMAIN_ID and that the Gazebo SLAM launch is running." | Statement / continuation | Contributes "ROS_DOMAIN_ID and that the Gazebo SLAM launch is running." to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 159 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | started = True | Assignment / annotation | Updates started from True. | Evaluated in main; state changes may affect later calls. | started |
| 161 | step(2) | Function or method call | Applies step to 2. | Runs when main reaches the expression. | step |
| 162 | start = true_path[-1] if true_path else None | Assignment / annotation | Updates start from true_path[-1] if true_path else None. | Evaluated in main; state changes may affect later calls. | start |
| 163 | step(2) | Function or method call | Applies step to 2. | Runs when main reaches the expression. | step |
| 164 | results["stationary_ground_truth_xy_drift_m"] = ( | Assignment / annotation | Updates results['stationary_ground_truth_xy_drift_m'] from float(np.linalg.norm(np.subtract(true_path[-1][1:3], start[1:3]))) if start else None. | Evaluated in main; state changes may affect later calls. | results['stationary_ground_truth_xy_drift_m'] |
| 165 | float(np.linalg.norm(np.subtract(true_path[-1][1:3], start[1:3]))) if start else None) | Function or method call | Applies float to np.linalg.norm(np.subtract(true_path[-1][1:3], start[1:3])). | Runs when main reaches the expression. | float |
| 166 | for joint, target in (("aa_head_yaw_joint", 0.40), ("head_pitch_joint", -0.20)): | Iteration | Binds (joint, target) for members of (('aa_head_yaw_joint', 0.4), ('head_pitch_joint', -0.2)). | Repeats the enclosed operations in main. | Loop body |
| 167 | initial = buffer.lookup_transform("base_footprint", "head_booster_stereo_rgb_link", Time()) | Assignment / annotation | Updates initial from buffer.lookup_transform('base_footprint', 'head_booster_stereo_rgb_link', Time()). | Evaluated in main; state changes may affect later calls. | initial |
| 168 | gz_publish(f"/slam_validation/head/{joint}", "Double", f"data: {target}") | Function or method call | Applies gz_publish to f'/slam_validation/head/{joint}', 'Double', f'data: {target}'. | Runs when main reaches the expression. | gz_publish |
| 169 | step(2) | Function or method call | Applies step to 2. | Runs when main reaches the expression. | step |
| 170 | moved = buffer.lookup_transform("base_footprint", "head_booster_stereo_rgb_link", Time()) | Assignment / annotation | Updates moved from buffer.lookup_transform('base_footprint', 'head_booster_stereo_rgb_link', Time()). | Evaluated in main; state changes may affect later calls. | moved |
| 171 | q0, q1 = initial.transform.rotation, moved.transform.rotation | Assignment / annotation | Updates (q0, q1) from (initial.transform.rotation, moved.transform.rotation). | Evaluated in main; state changes may affect later calls. | (q0, q1) |
| 172 | dot = q0.x*q1.x + q0.y*q1.y + q0.z*q1.z + q0.w*q1.w | Assignment / annotation | Updates dot from q0.x * q1.x + q0.y * q1.y + q0.z * q1.z + q0.w * q1.w. | Evaluated in main; state changes may affect later calls. | dot |
| 173 | results[joint] = {"measured_rad": joints.get(joint), | Assignment / annotation | Updates results[joint] from {'measured_rad': joints.get(joint), 'camera_tf_change_rad': 2 * math.acos(min(1.0, abs(dot)))}. | Evaluated in main; state changes may affect later calls. | results[joint] |
| 174 | "camera_tf_change_rad": 2*math.acos(min(1., abs(dot)))} | Function or method call | Applies math.acos to min(1.0, abs(dot)). | Runs when main reaches the expression. | math.acos |
| 175 | gz_publish(f"/slam_validation/head/{joint}", "Double", "data: 0") | Function or method call | Applies gz_publish to f'/slam_validation/head/{joint}', 'Double', 'data: 0'. | Runs when main reaches the expression. | gz_publish |
| 176 | step(1) | Function or method call | Applies step to 1. | Runs when main reaches the expression. | step |
| 177 | for index in range(4): | Iteration | Binds index for members of range(4). | Repeats the enclosed operations in main. | Loop body |
| 178 | before = true_path[-1] if true_path else None | Assignment / annotation | Updates before from true_path[-1] if true_path else None. | Evaluated in main; state changes may affect later calls. | before |
| 179 | velocity(0.26, 0.) | Function or method call | Applies velocity to 0.26, 0.0. | Runs when main reaches the expression. | velocity |
| 180 | step(3) | Function or method call | Applies step to 3. | Runs when main reaches the expression. | step |
| 181 | velocity(0., 0.) | Function or method call | Applies velocity to 0.0, 0.0. | Runs when main reaches the expression. | velocity |
| 182 | step(0.45) | Function or method call | Applies step to 0.45. | Runs when main reaches the expression. | step |
| 183 | straight = true_path[-1] if true_path else None | Assignment / annotation | Updates straight from true_path[-1] if true_path else None. | Evaluated in main; state changes may affect later calls. | straight |
| 184 | velocity(0., 0.65) | Function or method call | Applies velocity to 0.0, 0.65. | Runs when main reaches the expression. | velocity |
| 185 | step(math.pi / (2 * 0.65)) | Function or method call | Applies step to math.pi / (2 * 0.65). | Runs when main reaches the expression. | step |
| 186 | velocity(0., 0.) | Function or method call | Applies velocity to 0.0, 0.0. | Runs when main reaches the expression. | velocity |
| 187 | step(0.45) | Function or method call | Applies step to 0.45. | Runs when main reaches the expression. | step |
| 188 | turned = true_path[-1] if true_path else None | Assignment / annotation | Updates turned from true_path[-1] if true_path else None. | Evaluated in main; state changes may affect later calls. | turned |
| 189 | if index == 0 and before and straight and turned: | Conditional | Checks index == 0 and before and straight and turned. | Only the matching branch executes in main. | Branch body |
| 190 | results["first_straight_xy_m"] = float(np.linalg.norm(np.subtract(straight[1:3], before[1:3]))) | Assignment / annotation | Updates results['first_straight_xy_m'] from float(np.linalg.norm(np.subtract(straight[1:3], before[1:3]))). | Evaluated in main; state changes may affect later calls. | results['first_straight_xy_m'] |
| 191 | results["first_turn_rad"] = float(wrap(turned[3] - straight[3])) | Assignment / annotation | Updates results['first_turn_rad'] from float(wrap(turned[3] - straight[3])). | Evaluated in main; state changes may affect later calls. | results['first_turn_rad'] |
| 192 | step(3) | Function or method call | Applies step to 3. | Runs when main reaches the expression. | step |
| 193 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 194 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 195 | if started: | Conditional | Checks started. | Only the matching branch executes in main. | Branch body |
| 196 | velocity(0., 0.) | Function or method call | Applies velocity to 0.0, 0.0. | Runs when main reaches the expression. | velocity |
| 197 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 198 | del listener | Statement / continuation | Contributes del listener to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 199 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 200 | results["trajectory"] = errors(true_path, estimated_path) | Assignment / annotation | Updates results['trajectory'] from errors(true_path, estimated_path). | Evaluated in main; state changes may affect later calls. | results['trajectory'] |
| 201 | results["recorded_ground_truth_samples"] = len(true_path) | Assignment / annotation | Updates results['recorded_ground_truth_samples'] from len(true_path). | Evaluated in main; state changes may affect later calls. | results['recorded_ground_truth_samples'] |
| 202 | results["recorded_estimate_samples"] = len(estimated_path) | Assignment / annotation | Updates results['recorded_estimate_samples'] from len(estimated_path). | Evaluated in main; state changes may affect later calls. | results['recorded_estimate_samples'] |
| 203 | results["rtabmap_updates_hz"] = (len(updates)-1)/(updates[-1]-updates[0]) if len(updates)&gt;1 else None | Assignment / annotation | Updates results['rtabmap_updates_hz'] from (len(updates) - 1) / (updates[-1] - updates[0]) if len(updates) &gt; 1 else None. | Evaluated in main; state changes may affect later calls. | results['rtabmap_updates_hz'] |
| 204 | if args.rtabmap_pid: | Conditional | Checks args.rtabmap_pid. | Only the matching branch executes in main. | Branch body |
| 205 | ps = subprocess.run(["ps", "-p", str(args.rtabmap_pid), "-o", "pcpu=,rss="], | API call | Invokes subprocess.run with the resolved arguments. | ['ps', '-p', str(args.rtabmap_pid), '-o', 'pcpu=,rss='], capture_output=True, text=True, check=True, timeout=3. Runs in main. | subprocess.run |
| 206 | capture_output=True, text=True, check=True, timeout=3) | Statement / continuation | Contributes capture_output=True, text=True, check=True, timeout=3) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 207 | cpu, rss = map(float, ps.stdout.split()) | Assignment / annotation | Updates (cpu, rss) from map(float, ps.stdout.split()). | Evaluated in main; state changes may affect later calls. | (cpu, rss) |
| 208 | results["rtabmap_cpu_percent_process_average"] = cpu | Assignment / annotation | Updates results['rtabmap_cpu_percent_process_average'] from cpu. | Evaluated in main; state changes may affect later calls. | results['rtabmap_cpu_percent_process_average'] |
| 209 | results["rtabmap_rss_mib"] = rss / 1024 | Assignment / annotation | Updates results['rtabmap_rss_mib'] from rss / 1024. | Evaluated in main; state changes may affect later calls. | results['rtabmap_rss_mib'] |
| 210 | args.output.write_text(json.dumps(results, indent=2) + "\\n") | Function or method call | Applies args.output.write_text to json.dumps(results, indent=2) + '\\n'. | Runs when main reaches the expression. | args.output.write_text |
| 211 | print(json.dumps(results, indent=2)) | Function or method call | Applies print to json.dumps(results, indent=2). | Runs when main reaches the expression. | print |
| 212 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 216 | raise SystemExit(main()) | Exception | Raises SystemExit(main()). | Unwinds until a compatible handler catches it. | Exception handlers |

<a id="f-3a5772c55ee2c5"></a>

#### 10.147 Booster_T2/ros2_ws/src/booster_t2_slam/booster_t2_slam/cart_keyboard.py

- Package and format booster_t2_slam · python · mode depends on caller. 110 lines.
- Role Hold-to-drive controls for the Gazebo SLAM cart..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions CartKeyboard L20, main L96, __init__ L21, press L41, release L52, finish_release L58, update_command L63, publish L74, refresh L79, stop L84, close L91.

**Original source with line numbers**

```python
    1  """Hold-to-drive controls for the Gazebo SLAM cart."""
    2  
    3  import signal
    4  import tkinter as tk
    5  
    6  import rclpy
    7  from rclpy.signals import SignalHandlerOptions
    8  from geometry_msgs.msg import Twist
    9  
   10  
   11  VELOCITY_TOPIC = "/slam_validation/cart/cmd_vel"
   12  KEYS = {
   13      "up": "forward", "w": "forward",
   14      "down": "backward", "s": "backward",
   15      "left": "left", "a": "left",
   16      "right": "right", "d": "right",
   17  }
   18  
   19  
   20  class CartKeyboard:
   21      def __init__(self, window, publisher):
   22          self.window = window
   23          self.publisher = publisher
   24          self.held = set()
   25          self.releases = {}
   26          self.command = (0.0, 0.0)
   27          window.title("Gazebo SLAM Cart Controls")
   28          window.resizable(False, False)
   29          tk.Label(
   30              window, justify="left", padx=20, pady=16,
   31              text="Hold an arrow key or WASD to drive.\nRelease to stop. Space stops immediately.",
   32          ).pack()
   33          self.status = tk.StringVar(value="Stopped")
   34          tk.Label(window, textvariable=self.status, pady=8).pack()
   35          window.bind("<KeyPress>", self.press)
   36          window.bind("<KeyRelease>", self.release)
   37          window.bind("<FocusOut>", lambda _: self.stop())
   38          window.protocol("WM_DELETE_WINDOW", self.close)
   39          window.after(50, self.refresh)
   40  
   41      def press(self, event):
   42          key = event.keysym.lower()
   43          if key == "space":
   44              self.stop()
   45          elif key in KEYS:
   46              job = self.releases.pop(key, None)
   47              if job is not None:
   48                  self.window.after_cancel(job)
   49              self.held.add(key)
   50              self.update_command()
   51  
   52      def release(self, event):
   53          key = event.keysym.lower()
   54          if key in self.held and key not in self.releases:
   55              # X11 auto-repeat can queue a release immediately before another press.
   56              self.releases[key] = self.window.after_idle(self.finish_release, key)
   57  
   58      def finish_release(self, key):
   59          self.releases.pop(key)
   60          self.held.discard(key)
   61          self.update_command()
   62  
   63      def update_command(self):
   64          directions = {KEYS[key] for key in self.held}
   65          command = (
   66              0.35 * (("forward" in directions) - ("backward" in directions)),
   67              0.65 * (("left" in directions) - ("right" in directions)),
   68          )
   69          if command != self.command:
   70              self.command = command
   71              self.publish()
   72          self.status.set("Driving" if any(command) else "Stopped")
   73  
   74      def publish(self):
   75          message = Twist()
   76          message.linear.x, message.angular.z = self.command
   77          self.publisher.publish(message)
   78  
   79      def refresh(self):
   80          if any(self.command):
   81              self.publish()
   82          self.window.after(50, self.refresh)
   83  
   84      def stop(self):
   85          for job in self.releases.values():
   86              self.window.after_cancel(job)
   87          self.releases.clear()
   88          self.held.clear()
   89          self.update_command()
   90  
   91      def close(self):
   92          self.stop()
   93          self.window.quit()
   94  
   95  
   96  def main():
   97      with rclpy.init(signal_handler_options=SignalHandlerOptions.NO):
   98          node = rclpy.create_node("slam_cart_keyboard")
   99          try:
  100              window = tk.Tk()
  101              controls = CartKeyboard(window, node.create_publisher(Twist, VELOCITY_TOPIC, 10))
  102              for sig in (signal.SIGINT, signal.SIGTERM):
  103                  signal.signal(sig, lambda *_: window.after_idle(controls.close))
  104              try:
  105                  window.mainloop()
  106              finally:
  107                  controls.stop()
  108                  window.destroy()
  109          finally:
  110              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Hold-to-drive controls for the Gazebo SLAM cart.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import signal | Python import | import signal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import tkinter as tk | Python import | import tkinter as tk | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from rclpy.signals import SignalHandlerOptions | Python import | from rclpy.signals import SignalHandlerOptions | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from geometry_msgs.msg import Twist | Python import | from geometry_msgs.msg import Twist | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | VELOCITY_TOPIC = "/slam_validation/cart/cmd_vel" | Assignment / annotation | Updates VELOCITY_TOPIC from '/slam_validation/cart/cmd_vel'. | Evaluated in module / file scope; state changes may affect later calls. | VELOCITY_TOPIC |
| 12 | KEYS = { | Assignment / annotation | Updates KEYS from {'up': 'forward', 'w': 'forward', 'down': 'backward', 's': 'backward', 'left': 'left', 'a': 'left', 'right': 'right', 'd': 'right'}. | Evaluated in module / file scope; state changes may affect later calls. | KEYS |
| 13 | "up": "forward", "w": "forward", | Statement / continuation | Contributes "up": "forward", "w": "forward", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | "down": "backward", "s": "backward", | Statement / continuation | Contributes "down": "backward", "s": "backward", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | "left": "left", "a": "left", | Statement / continuation | Contributes "left": "left", "a": "left", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | "right": "right", "d": "right", | Statement / continuation | Contributes "right": "right", "d": "right", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | class CartKeyboard: | Class definition | Binds CartKeyboard with bases object. | Class body is evaluated when the definition is reached. | CartKeyboard |
| 21 | def __init__(self, window, publisher): | Function definition | Binds __init__ with arguments self, window, publisher . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 22 | self.window = window | Assignment / annotation | Updates self.window from window. | Evaluated in CartKeyboard.__init__; state changes may affect later calls. | self.window |
| 23 | self.publisher = publisher | Assignment / annotation | Updates self.publisher from publisher. | Evaluated in CartKeyboard.__init__; state changes may affect later calls. | self.publisher |
| 24 | self.held = set() | Assignment / annotation | Updates self.held from set(). | Evaluated in CartKeyboard.__init__; state changes may affect later calls. | self.held |
| 25 | self.releases = {} | Assignment / annotation | Updates self.releases from {}. | Evaluated in CartKeyboard.__init__; state changes may affect later calls. | self.releases |
| 26 | self.command = (0.0, 0.0) | Assignment / annotation | Updates self.command from (0.0, 0.0). | Evaluated in CartKeyboard.__init__; state changes may affect later calls. | self.command |
| 27 | window.title("Gazebo SLAM Cart Controls") | Function or method call | Applies window.title to 'Gazebo SLAM Cart Controls'. | Runs when CartKeyboard.__init__ reaches the expression. | window.title |
| 28 | window.resizable(False, False) | Function or method call | Applies window.resizable to False, False. | Runs when CartKeyboard.__init__ reaches the expression. | window.resizable |
| 29 | tk.Label( | Function or method call | Applies tk.Label(window, justify='left', padx=20, pady=16, text='Hold an arrow key or WASD to drive.\\nRelease to stop. Space stops immediately.').pack to the configured arguments. | Runs when CartKeyboard.__init__ reaches the expression. | tk.Label(window, justify='left', padx=20, pady=16, text='Hold an arrow key or WASD to drive.\\nRelease to stop. Space stops immediately.').pack |
| 30 | window, justify="left", padx=20, pady=16, | Statement / continuation | Contributes window, justify="left", padx=20, pady=16, to the surrounding expression, declaration or configuration. | Interpreted in CartKeyboard.__init__; effects depend on adjacent lines. | Enclosing construct |
| 31 | text="Hold an arrow key or WASD to drive.\\nRelease to stop. Space stops immediately.", | Statement / continuation | Contributes text="Hold an arrow key or WASD to drive.\\nRelease to stop. Space stops immediately.", to the surrounding expression, declaration or configuration. | Interpreted in CartKeyboard.__init__; effects depend on adjacent lines. | Enclosing construct |
| 32 | ).pack() | Statement / continuation | Contributes ).pack() to the surrounding expression, declaration or configuration. | Interpreted in CartKeyboard.__init__; effects depend on adjacent lines. | Enclosing construct |
| 33 | self.status = tk.StringVar(value="Stopped") | Assignment / annotation | Updates self.status from tk.StringVar(value='Stopped'). | Evaluated in CartKeyboard.__init__; state changes may affect later calls. | self.status |
| 34 | tk.Label(window, textvariable=self.status, pady=8).pack() | Function or method call | Applies tk.Label(window, textvariable=self.status, pady=8).pack to the configured arguments. | Runs when CartKeyboard.__init__ reaches the expression. | tk.Label(window, textvariable=self.status, pady=8).pack |
| 35 | window.bind("&lt;KeyPress&gt;", self.press) | Function or method call | Applies window.bind to '&lt;KeyPress&gt;', self.press. | Runs when CartKeyboard.__init__ reaches the expression. | window.bind |
| 36 | window.bind("&lt;KeyRelease&gt;", self.release) | Function or method call | Applies window.bind to '&lt;KeyRelease&gt;', self.release. | Runs when CartKeyboard.__init__ reaches the expression. | window.bind |
| 37 | window.bind("&lt;FocusOut&gt;", lambda _: self.stop()) | Function or method call | Applies window.bind to '&lt;FocusOut&gt;', lambda _: self.stop(). | Runs when CartKeyboard.__init__ reaches the expression. | window.bind |
| 38 | window.protocol("WM_DELETE_WINDOW", self.close) | Function or method call | Applies window.protocol to 'WM_DELETE_WINDOW', self.close. | Runs when CartKeyboard.__init__ reaches the expression. | window.protocol |
| 39 | window.after(50, self.refresh) | Function or method call | Applies window.after to 50, self.refresh. | Runs when CartKeyboard.__init__ reaches the expression. | window.after |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def press(self, event): | Function definition | Binds press with arguments self, event . | Defines the callable during module or class initialization; body runs on invocation. | press |
| 42 | key = event.keysym.lower() | Assignment / annotation | Updates key from event.keysym.lower(). | Evaluated in CartKeyboard.press; state changes may affect later calls. | key |
| 43 | if key == "space": | Conditional | Checks key == 'space'. | Only the matching branch executes in CartKeyboard.press. | Branch body |
| 44 | self.stop() | Function or method call | Applies self.stop to the configured arguments. | Runs when CartKeyboard.press reaches the expression. | self.stop |
| 45 | elif key in KEYS: | Conditional | Checks key in KEYS. | Only the matching branch executes in CartKeyboard.press. | Branch body |
| 46 | job = self.releases.pop(key, None) | Assignment / annotation | Updates job from self.releases.pop(key, None). | Evaluated in CartKeyboard.press; state changes may affect later calls. | job |
| 47 | if job is not None: | Conditional | Checks job is not None. | Only the matching branch executes in CartKeyboard.press. | Branch body |
| 48 | self.window.after_cancel(job) | Function or method call | Applies self.window.after_cancel to job. | Runs when CartKeyboard.press reaches the expression. | self.window.after_cancel |
| 49 | self.held.add(key) | Function or method call | Applies self.held.add to key. | Runs when CartKeyboard.press reaches the expression. | self.held.add |
| 50 | self.update_command() | Function or method call | Applies self.update_command to the configured arguments. | Runs when CartKeyboard.press reaches the expression. | self.update_command |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | def release(self, event): | Function definition | Binds release with arguments self, event . | Defines the callable during module or class initialization; body runs on invocation. | release |
| 53 | key = event.keysym.lower() | Assignment / annotation | Updates key from event.keysym.lower(). | Evaluated in CartKeyboard.release; state changes may affect later calls. | key |
| 54 | if key in self.held and key not in self.releases: | Conditional | Checks key in self.held and key not in self.releases. | Only the matching branch executes in CartKeyboard.release. | Branch body |
| 55 | # X11 auto-repeat can queue a release immediately before another press. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | self.releases[key] = self.window.after_idle(self.finish_release, key) | Assignment / annotation | Updates self.releases[key] from self.window.after_idle(self.finish_release, key). | Evaluated in CartKeyboard.release; state changes may affect later calls. | self.releases[key] |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | def finish_release(self, key): | Function definition | Binds finish_release with arguments self, key . | Defines the callable during module or class initialization; body runs on invocation. | finish_release |
| 59 | self.releases.pop(key) | Function or method call | Applies self.releases.pop to key. | Runs when CartKeyboard.finish_release reaches the expression. | self.releases.pop |
| 60 | self.held.discard(key) | Function or method call | Applies self.held.discard to key. | Runs when CartKeyboard.finish_release reaches the expression. | self.held.discard |
| 61 | self.update_command() | Function or method call | Applies self.update_command to the configured arguments. | Runs when CartKeyboard.finish_release reaches the expression. | self.update_command |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | def update_command(self): | Function definition | Binds update_command with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | update_command |
| 64 | directions = {KEYS[key] for key in self.held} | Assignment / annotation | Updates directions from {KEYS[key] for key in self.held}. | Evaluated in CartKeyboard.update_command; state changes may affect later calls. | directions |
| 65 | command = ( | Assignment / annotation | Updates command from (0.35 * (('forward' in directions) - ('backward' in directions)), 0.65 * (('left' in directions) - ('right' in directions))). | Evaluated in CartKeyboard.update_command; state changes may affect later calls. | command |
| 66 | 0.35 * (("forward" in directions) - ("backward" in directions)), | Statement / continuation | Contributes 0.35 * (("forward" in directions) - ("backward" in directions)), to the surrounding expression, declaration or configuration. | Interpreted in CartKeyboard.update_command; effects depend on adjacent lines. | Enclosing construct |
| 67 | 0.65 * (("left" in directions) - ("right" in directions)), | Statement / continuation | Contributes 0.65 * (("left" in directions) - ("right" in directions)), to the surrounding expression, declaration or configuration. | Interpreted in CartKeyboard.update_command; effects depend on adjacent lines. | Enclosing construct |
| 68 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | if command != self.command: | Conditional | Checks command != self.command. | Only the matching branch executes in CartKeyboard.update_command. | Branch body |
| 70 | self.command = command | Assignment / annotation | Updates self.command from command. | Evaluated in CartKeyboard.update_command; state changes may affect later calls. | self.command |
| 71 | self.publish() | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | self.publish. Runs in CartKeyboard.update_command. | self.publish |
| 72 | self.status.set("Driving" if any(command) else "Stopped") | Function or method call | Applies self.status.set to 'Driving' if any(command) else 'Stopped'. | Runs when CartKeyboard.update_command reaches the expression. | self.status.set |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | def publish(self): | Function definition | Binds publish with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | publish |
| 75 | message = Twist() | Assignment / annotation | Updates message from Twist(). | Evaluated in CartKeyboard.publish; state changes may affect later calls. | message |
| 76 | message.linear.x, message.angular.z = self.command | Assignment / annotation | Updates (message.linear.x, message.angular.z) from self.command. | Evaluated in CartKeyboard.publish; state changes may affect later calls. | (message.linear.x, message.angular.z) |
| 77 | self.publisher.publish(message) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | message. Runs in CartKeyboard.publish. | self.publisher.publish |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def refresh(self): | Function definition | Binds refresh with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | refresh |
| 80 | if any(self.command): | Conditional | Checks any(self.command). | Only the matching branch executes in CartKeyboard.refresh. | Branch body |
| 81 | self.publish() | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | self.publish. Runs in CartKeyboard.refresh. | self.publish |
| 82 | self.window.after(50, self.refresh) | Function or method call | Applies self.window.after to 50, self.refresh. | Runs when CartKeyboard.refresh reaches the expression. | self.window.after |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | def stop(self): | Function definition | Binds stop with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 85 | for job in self.releases.values(): | Iteration | Binds job for members of self.releases.values(). | Repeats the enclosed operations in CartKeyboard.stop. | Loop body |
| 86 | self.window.after_cancel(job) | Function or method call | Applies self.window.after_cancel to job. | Runs when CartKeyboard.stop reaches the expression. | self.window.after_cancel |
| 87 | self.releases.clear() | Function or method call | Applies self.releases.clear to the configured arguments. | Runs when CartKeyboard.stop reaches the expression. | self.releases.clear |
| 88 | self.held.clear() | Function or method call | Applies self.held.clear to the configured arguments. | Runs when CartKeyboard.stop reaches the expression. | self.held.clear |
| 89 | self.update_command() | Function or method call | Applies self.update_command to the configured arguments. | Runs when CartKeyboard.stop reaches the expression. | self.update_command |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | def close(self): | Function definition | Binds close with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | close |
| 92 | self.stop() | Function or method call | Applies self.stop to the configured arguments. | Runs when CartKeyboard.close reaches the expression. | self.stop |
| 93 | self.window.quit() | Function or method call | Applies self.window.quit to the configured arguments. | Runs when CartKeyboard.close reaches the expression. | self.window.quit |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 97 | with rclpy.init(signal_handler_options=SignalHandlerOptions.NO): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 98 | node = rclpy.create_node("slam_cart_keyboard") | API call | Invokes rclpy.create_node with the resolved arguments. | 'slam_cart_keyboard'. Runs in main. | rclpy.create_node |
| 99 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 100 | window = tk.Tk() | Assignment / annotation | Updates window from tk.Tk(). | Evaluated in main; state changes may affect later calls. | window |
| 101 | controls = CartKeyboard(window, node.create_publisher(Twist, VELOCITY_TOPIC, 10)) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Twist, VELOCITY_TOPIC, 10. Runs in main. | node.create_publisher |
| 102 | for sig in (signal.SIGINT, signal.SIGTERM): | Iteration | Binds sig for members of (signal.SIGINT, signal.SIGTERM). | Repeats the enclosed operations in main. | Loop body |
| 103 | signal.signal(sig, lambda *_: window.after_idle(controls.close)) | Function or method call | Applies signal.signal to sig, lambda *_: window.after_idle(controls.close). | Runs when main reaches the expression. | signal.signal |
| 104 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 105 | window.mainloop() | Function or method call | Applies window.mainloop to the configured arguments. | Runs when main reaches the expression. | window.mainloop |
| 106 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 107 | controls.stop() | Function or method call | Applies controls.stop to the configured arguments. | Runs when main reaches the expression. | controls.stop |
| 108 | window.destroy() | Function or method call | Applies window.destroy to the configured arguments. | Runs when main reaches the expression. | window.destroy |
| 109 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 110 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

