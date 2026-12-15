# Source atlas · Part 79

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_078.md) · [Next part](part_080.md)

<a id="f-3ac4ccbaf3ffa8"></a>

#### 10.1010 Booster_T2/src/core/gamepad_teleop_mapper.cpp

- Package and format — · cpp · mode depends on caller. 136 lines.
- Role gamepad teleop mapper — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gamepad_axis.hpp](part_075.md#f-57e3be14e102aa), [Booster_T2/include/booster_t2/gamepad_teleop_mapper.hpp](part_075.md#f-1b4be73280c790).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gamepad_teleop_mapper.hpp"
    2  
    3  #include <cmath>
    4  
    5  #include "booster_t2/gamepad_axis.hpp"
    6  
    7  namespace booster_t2 {
    8  
    9  GamepadTeleopMapper::GamepadTeleopMapper(
   10      GamepadTeleopConfig config)
   11      : config_(config)
   12  {
   13  }
   14  
   15  const GamepadTeleopConfig&
   16  GamepadTeleopMapper::config() const
   17  {
   18      return config_;
   19  }
   20  
   21  GamepadTeleopDecision
   22  GamepadTeleopMapper::map(
   23      const GamepadState& state) const
   24  {
   25      GamepadTeleopDecision result;
   26  
   27      result.command.duration_ms =
   28          config_.command_duration_ms;
   29  
   30      if (!state.connected)
   31      {
   32          result.status =
   33              GamepadTeleopStatus::DISCONNECTED;
   34  
   35          result.stop_required = true;
   36  
   37          result.reason =
   38              "Gamepad disconnected";
   39  
   40          return result;
   41      }
   42  
   43      if (!state.read_ok)
   44      {
   45          result.status =
   46              GamepadTeleopStatus::READ_ERROR;
   47  
   48          result.stop_required = true;
   49  
   50          result.reason =
   51              "Gamepad read error";
   52  
   53          return result;
   54      }
   55  
   56      if (!state.deadman_pressed)
   57      {
   58          result.status =
   59              GamepadTeleopStatus::STOP_REQUEST;
   60  
   61          result.stop_required = true;
   62  
   63          result.reason =
   64              "Deadman released";
   65  
   66          return result;
   67      }
   68  
   69      const float vx_axis =
   70          GamepadAxis::applyDeadzone(
   71              state.axis_vx,
   72              config_.deadzone);
   73  
   74      const float vy_axis =
   75          GamepadAxis::applyDeadzone(
   76              state.axis_vy,
   77              config_.deadzone);
   78  
   79      const float vyaw_axis =
   80          GamepadAxis::applyDeadzone(
   81              state.axis_vyaw,
   82              config_.deadzone);
   83  
   84      /*
   85       * Typical gamepads report stick-up as negative Y.
   86       * Application mapping therefore uses -axis_vx.
   87       *
   88       * Horizontal mappings preserve sign:
   89       * +left-stick-x  -> +vy
   90       * +right-stick-x -> +vyaw
   91       *
   92       * Exact physical direction remains configurable/validatable.
   93       */
   94      result.command.vx_mps =
   95          -vx_axis *
   96          config_.forward_speed_mps;
   97  
   98      result.command.vy_mps =
   99          vy_axis *
  100          config_.lateral_speed_mps;
  101  
  102      result.command.vyaw_rad_s =
  103          vyaw_axis *
  104          config_.yaw_rate_rad_s;
  105  
  106      const bool neutral =
  107          std::fabs(result.command.vx_mps) <
  108              0.0001F &&
  109          std::fabs(result.command.vy_mps) <
  110              0.0001F &&
  111          std::fabs(result.command.vyaw_rad_s) <
  112              0.0001F;
  113  
  114      if (neutral)
  115      {
  116          result.status =
  117              GamepadTeleopStatus::STOP_REQUEST;
  118  
  119          result.stop_required = true;
  120  
  121          result.reason =
  122              "Gamepad sticks neutral";
  123  
  124          return result;
  125      }
  126  
  127      result.status =
  128          GamepadTeleopStatus::MOTION_REQUEST;
  129  
  130      result.reason =
  131          "Gamepad motion request";
  132  
  133      return result;
  134  }
  135  
  136  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gamepad_teleop_mapper.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_mapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/gamepad_axis.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_axis.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | GamepadTeleopMapper::GamepadTeleopMapper( | Call, signature or argument list | Uses GamepadTeleopMapper::GamepadTeleopMapper in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadTeleopMapper::GamepadTeleopMapper |
| 10 | GamepadTeleopConfig config) | Statement / continuation | Contributes GamepadTeleopConfig config) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | : config_(config) | Call, signature or argument list | Uses config_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config_ |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | const GamepadTeleopConfig& | Statement / continuation | Contributes const GamepadTeleopConfig& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | GamepadTeleopMapper::config() const | Call, signature or argument list | Uses GamepadTeleopMapper::config in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadTeleopMapper::config |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | return config_; | Control transfer | Executes return config_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | GamepadTeleopDecision | Statement / continuation | Contributes GamepadTeleopDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | GamepadTeleopMapper::map( | Call, signature or argument list | Uses GamepadTeleopMapper::map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadTeleopMapper::map |
| 23 | const GamepadState& state) const | Statement / continuation | Contributes const GamepadState& state) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | GamepadTeleopDecision result; | Statement / continuation | Contributes GamepadTeleopDecision result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | result.command.duration_ms = | Statement / continuation | Contributes result.command.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | config_.command_duration_ms; | Statement / continuation | Contributes config_.command_duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | if (!state.connected) | Branch, loop or handler | Controls the following block with if (!state.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | GamepadTeleopStatus::DISCONNECTED; | Statement / continuation | Contributes GamepadTeleopStatus::DISCONNECTED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | result.stop_required = true; | Assignment / declaration | Sets or initializes state with result.stop_required = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "Gamepad disconnected"; | Statement / continuation | Contributes "Gamepad disconnected"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | if (!state.read_ok) | Branch, loop or handler | Controls the following block with if (!state.read_ok). | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | GamepadTeleopStatus::READ_ERROR; | Statement / continuation | Contributes GamepadTeleopStatus::READ_ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | result.stop_required = true; | Assignment / declaration | Sets or initializes state with result.stop_required = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "Gamepad read error"; | Statement / continuation | Contributes "Gamepad read error"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | if (!state.deadman_pressed) | Branch, loop or handler | Controls the following block with if (!state.deadman_pressed). | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | GamepadTeleopStatus::STOP_REQUEST; | Statement / continuation | Contributes GamepadTeleopStatus::STOP_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | result.stop_required = true; | Assignment / declaration | Sets or initializes state with result.stop_required = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | "Deadman released"; | Statement / continuation | Contributes "Deadman released"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | const float vx_axis = | Statement / continuation | Contributes const float vx_axis = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | GamepadAxis::applyDeadzone( | Call, signature or argument list | Uses GamepadAxis::applyDeadzone in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::applyDeadzone |
| 71 | state.axis_vx, | Statement / continuation | Contributes state.axis_vx, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | config_.deadzone); | Statement / continuation | Contributes config_.deadzone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | const float vy_axis = | Statement / continuation | Contributes const float vy_axis = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | GamepadAxis::applyDeadzone( | Call, signature or argument list | Uses GamepadAxis::applyDeadzone in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::applyDeadzone |
| 76 | state.axis_vy, | Statement / continuation | Contributes state.axis_vy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | config_.deadzone); | Statement / continuation | Contributes config_.deadzone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | const float vyaw_axis = | Statement / continuation | Contributes const float vyaw_axis = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | GamepadAxis::applyDeadzone( | Call, signature or argument list | Uses GamepadAxis::applyDeadzone in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::applyDeadzone |
| 81 | state.axis_vyaw, | Statement / continuation | Contributes state.axis_vyaw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | config_.deadzone); | Statement / continuation | Contributes config_.deadzone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | * Typical gamepads report stick-up as negative Y. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | * Application mapping therefore uses -axis_vx. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | * Horizontal mappings preserve sign: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | * +left-stick-x  -&gt; +vy | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | * +right-stick-x -&gt; +vyaw | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | * Exact physical direction remains configurable/validatable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | result.command.vx_mps = | Statement / continuation | Contributes result.command.vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | -vx_axis * | Statement / continuation | Contributes -vx_axis * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | config_.forward_speed_mps; | Statement / continuation | Contributes config_.forward_speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | result.command.vy_mps = | Statement / continuation | Contributes result.command.vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | vy_axis * | Statement / continuation | Contributes vy_axis * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | config_.lateral_speed_mps; | Statement / continuation | Contributes config_.lateral_speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | result.command.vyaw_rad_s = | Statement / continuation | Contributes result.command.vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | vyaw_axis * | Statement / continuation | Contributes vyaw_axis * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | config_.yaw_rate_rad_s; | Statement / continuation | Contributes config_.yaw_rate_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | const bool neutral = | Statement / continuation | Contributes const bool neutral = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | std::fabs(result.command.vx_mps) &lt; | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 108 | 0.0001F && | Statement / continuation | Contributes 0.0001F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | std::fabs(result.command.vy_mps) &lt; | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 110 | 0.0001F && | Statement / continuation | Contributes 0.0001F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | std::fabs(result.command.vyaw_rad_s) &lt; | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 112 | 0.0001F; | Statement / continuation | Contributes 0.0001F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | if (neutral) | Branch, loop or handler | Controls the following block with if (neutral). | Can change which calls and state updates execute. | Enclosing implementation |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | GamepadTeleopStatus::STOP_REQUEST; | Statement / continuation | Contributes GamepadTeleopStatus::STOP_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | result.stop_required = true; | Assignment / declaration | Sets or initializes state with result.stop_required = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | "Gamepad sticks neutral"; | Statement / continuation | Contributes "Gamepad sticks neutral"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | GamepadTeleopStatus::MOTION_REQUEST; | Statement / continuation | Contributes GamepadTeleopStatus::MOTION_REQUEST; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | result.reason = | Statement / continuation | Contributes result.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | "Gamepad motion request"; | Statement / continuation | Contributes "Gamepad motion request"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d7e298618aed8f"></a>

#### 10.1011 Booster_T2/src/core/gripper_control.cpp

- Package and format — · cpp · mode depends on caller. 74 lines.
- Role gripper control — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_control.hpp](part_075.md#f-1e16a6a1425299).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gripper_control.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  gripperSideToString(
    7      GripperSide side)
    8  {
    9      switch (side)
   10      {
   11          case GripperSide::LEFT:
   12              return "LEFT";
   13  
   14          case GripperSide::RIGHT:
   15              return "RIGHT";
   16      }
   17  
   18      return "UNKNOWN";
   19  }
   20  
   21  const char*
   22  gripperModeToString(
   23      GripperMode mode)
   24  {
   25      switch (mode)
   26      {
   27          case GripperMode::POSITION:
   28              return "POSITION";
   29  
   30          case GripperMode::FORCE:
   31              return "FORCE";
   32      }
   33  
   34      return "UNKNOWN";
   35  }
   36  
   37  const char*
   38  gripperStatusToString(
   39      GripperStatus status)
   40  {
   41      switch (status)
   42      {
   43          case GripperStatus::UNKNOWN:
   44              return "UNKNOWN";
   45  
   46          case GripperStatus::READY:
   47              return "READY";
   48  
   49          case GripperStatus::BLOCKED:
   50              return "BLOCKED";
   51  
   52          case GripperStatus::SUCCESS:
   53              return "SUCCESS";
   54  
   55          case GripperStatus::INVALID_PARAMETER:
   56              return "INVALID_PARAMETER";
   57  
   58          case GripperStatus::SERVICE_UNAVAILABLE:
   59              return "SERVICE_UNAVAILABLE";
   60  
   61          case GripperStatus::HARDWARE_UNAVAILABLE:
   62              return "HARDWARE_UNAVAILABLE";
   63  
   64          case GripperStatus::DAMPING_MODE:
   65              return "DAMPING_MODE";
   66  
   67          case GripperStatus::RPC_ERROR:
   68              return "RPC_ERROR";
   69      }
   70  
   71      return "UNKNOWN";
   72  }
   73  
   74  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gripper_control.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | gripperSideToString( | Call, signature or argument list | Uses gripperSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperSideToString |
| 7 | GripperSide side) | Statement / continuation | Contributes GripperSide side) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (side) | Branch, loop or handler | Controls the following block with switch (side). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case GripperSide::LEFT: | Branch, loop or handler | Controls the following block with case GripperSide::LEFT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "LEFT"; | Control transfer | Executes return "LEFT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case GripperSide::RIGHT: | Branch, loop or handler | Controls the following block with case GripperSide::RIGHT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "RIGHT"; | Control transfer | Executes return "RIGHT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | gripperModeToString( | Call, signature or argument list | Uses gripperModeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperModeToString |
| 23 | GripperMode mode) | Statement / continuation | Contributes GripperMode mode) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | switch (mode) | Branch, loop or handler | Controls the following block with switch (mode). | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | case GripperMode::POSITION: | Branch, loop or handler | Controls the following block with case GripperMode::POSITION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | return "POSITION"; | Control transfer | Executes return "POSITION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | case GripperMode::FORCE: | Branch, loop or handler | Controls the following block with case GripperMode::FORCE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | return "FORCE"; | Control transfer | Executes return "FORCE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | gripperStatusToString( | Call, signature or argument list | Uses gripperStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperStatusToString |
| 39 | GripperStatus status) | Statement / continuation | Contributes GripperStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | case GripperStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case GripperStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | case GripperStatus::READY: | Branch, loop or handler | Controls the following block with case GripperStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | case GripperStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case GripperStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | case GripperStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case GripperStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | case GripperStatus::INVALID_PARAMETER: | Branch, loop or handler | Controls the following block with case GripperStatus::INVALID_PARAMETER:. | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | return "INVALID_PARAMETER"; | Control transfer | Executes return "INVALID_PARAMETER"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | case GripperStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case GripperStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | case GripperStatus::HARDWARE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case GripperStatus::HARDWARE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | return "HARDWARE_UNAVAILABLE"; | Control transfer | Executes return "HARDWARE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | case GripperStatus::DAMPING_MODE: | Branch, loop or handler | Controls the following block with case GripperStatus::DAMPING_MODE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | return "DAMPING_MODE"; | Control transfer | Executes return "DAMPING_MODE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | case GripperStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case GripperStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b1e2e0f688aef8"></a>

#### 10.1012 Booster_T2/src/core/gripper_formatter.cpp

- Package and format — · cpp · mode depends on caller. 110 lines.
- Role gripper formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_formatter.hpp](part_075.md#f-42dd1f31ef342b).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gripper_formatter.hpp"
    2  
    3  #include <sstream>
    4  
    5  namespace booster_t2 {
    6  
    7  std::string
    8  GripperFormatter::toText(
    9      const GripperResult& result) const
   10  {
   11      std::ostringstream out;
   12  
   13      out
   14          << "status="
   15          << gripperStatusToString(result.status)
   16          << "\n"
   17  
   18          << "authorized="
   19          << (result.authorized ? "true" : "false")
   20          << "\n"
   21  
   22          << "sent="
   23          << (result.sent ? "true" : "false")
   24          << "\n"
   25  
   26          << "side="
   27          << gripperSideToString(result.command.side)
   28          << "\n"
   29  
   30          << "mode="
   31          << gripperModeToString(result.command.mode)
   32          << "\n"
   33  
   34          << "position="
   35          << result.command.position
   36          << "\n"
   37  
   38          << "force="
   39          << result.command.force
   40          << "\n"
   41  
   42          << "speed="
   43          << result.command.speed
   44          << "\n"
   45  
   46          << "rpc_code="
   47          << result.rpc_code
   48          << "\n"
   49  
   50          << "backend="
   51          << result.backend
   52          << "\n"
   53  
   54          << "reason="
   55          << result.reason
   56          << "\n";
   57  
   58      return out.str();
   59  }
   60  
   61  std::string
   62  GripperFormatter::toJson(
   63      const GripperResult& result) const
   64  {
   65      std::ostringstream out;
   66  
   67      out
   68          << "{"
   69  
   70          << "\"status\":\""
   71          << gripperStatusToString(result.status)
   72          << "\","
   73  
   74          << "\"authorized\":"
   75          << (result.authorized ? "true" : "false")
   76          << ","
   77  
   78          << "\"sent\":"
   79          << (result.sent ? "true" : "false")
   80          << ","
   81  
   82          << "\"side\":\""
   83          << gripperSideToString(result.command.side)
   84          << "\","
   85  
   86          << "\"mode\":\""
   87          << gripperModeToString(result.command.mode)
   88          << "\","
   89  
   90          << "\"position\":"
   91          << result.command.position
   92          << ","
   93  
   94          << "\"force\":"
   95          << result.command.force
   96          << ","
   97  
   98          << "\"speed\":"
   99          << result.command.speed
  100          << ","
  101  
  102          << "\"rpc_code\":"
  103          << result.rpc_code
  104  
  105          << "}";
  106  
  107      return out.str();
  108  }
  109  
  110  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gripper_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | GripperFormatter::toText( | Call, signature or argument list | Uses GripperFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GripperFormatter::toText |
| 9 | const GripperResult& result) const | Statement / continuation | Contributes const GripperResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | &lt;&lt; gripperStatusToString(result.status) | Call, signature or argument list | Uses gripperStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperStatusToString |
| 16 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; (result.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; (result.sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "side=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "side=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; gripperSideToString(result.command.side) | Call, signature or argument list | Uses gripperSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperSideToString |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; gripperModeToString(result.command.mode) | Call, signature or argument list | Uses gripperModeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperModeToString |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "position=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "position=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; result.command.position | JSX or markup | Contributes &lt;&lt; result.command.position to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "force=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "force=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; result.command.force | JSX or markup | Contributes &lt;&lt; result.command.force to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;&lt; "speed=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "speed=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; result.command.speed | JSX or markup | Contributes &lt;&lt; result.command.speed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | &lt;&lt; "rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; result.rpc_code | JSX or markup | Contributes &lt;&lt; result.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; result.backend | JSX or markup | Contributes &lt;&lt; result.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | &lt;&lt; "reason=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reason=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | &lt;&lt; result.reason | JSX or markup | Contributes &lt;&lt; result.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | GripperFormatter::toJson( | Call, signature or argument list | Uses GripperFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GripperFormatter::toJson |
| 63 | const GripperResult& result) const | Statement / continuation | Contributes const GripperResult& result) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;&lt; gripperStatusToString(result.status) | Call, signature or argument list | Uses gripperStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperStatusToString |
| 72 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | &lt;&lt; "\\"authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | &lt;&lt; (result.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | &lt;&lt; "\\"sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | &lt;&lt; (result.sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (result.sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | &lt;&lt; "\\"side\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"side\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; gripperSideToString(result.command.side) | Call, signature or argument list | Uses gripperSideToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperSideToString |
| 84 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | &lt;&lt; "\\"mode\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"mode\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; gripperModeToString(result.command.mode) | Call, signature or argument list | Uses gripperModeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gripperModeToString |
| 88 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | &lt;&lt; "\\"position\\":" | JSX or markup | Contributes &lt;&lt; "\\"position\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; result.command.position | JSX or markup | Contributes &lt;&lt; result.command.position to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | &lt;&lt; "\\"force\\":" | JSX or markup | Contributes &lt;&lt; "\\"force\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; result.command.force | JSX or markup | Contributes &lt;&lt; result.command.force to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | &lt;&lt; "\\"speed\\":" | JSX or markup | Contributes &lt;&lt; "\\"speed\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; result.command.speed | JSX or markup | Contributes &lt;&lt; result.command.speed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | &lt;&lt; "\\"rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; result.rpc_code | JSX or markup | Contributes &lt;&lt; result.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-0412413d198e1d"></a>

#### 10.1013 Booster_T2/src/core/gripper_gate.cpp

- Package and format — · cpp · mode depends on caller. 51 lines.
- Role gripper gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_gate.hpp](part_075.md#f-1ba835fdfabaef), [Booster_T2/include/booster_t2/gripper_validator.hpp](part_075.md#f-76c4362d985bf3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gripper_gate.hpp"
    2  
    3  #include "booster_t2/gripper_validator.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  GripperStatus
    8  GripperGate::evaluate(
    9      const GripperRequest& request) const
   10  {
   11      GripperValidator validator;
   12  
   13      if (!validator.valid(request.command))
   14      {
   15          return GripperStatus::INVALID_PARAMETER;
   16      }
   17  
   18      if (
   19          !request.hardware_enabled ||
   20          !request.commands_enabled ||
   21          !request.explicit_execute)
   22      {
   23          return GripperStatus::BLOCKED;
   24      }
   25  
   26      if (!request.service_available)
   27      {
   28          return GripperStatus::SERVICE_UNAVAILABLE;
   29      }
   30  
   31      if (
   32          !request.hand_catalog_available ||
   33          !request.compatible_gripper_confirmed)
   34      {
   35          return GripperStatus::HARDWARE_UNAVAILABLE;
   36      }
   37  
   38      if (!request.mode_query_valid)
   39      {
   40          return GripperStatus::BLOCKED;
   41      }
   42  
   43      if (request.damping_mode)
   44      {
   45          return GripperStatus::DAMPING_MODE;
   46      }
   47  
   48      return GripperStatus::READY;
   49  }
   50  
   51  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gripper_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gripper_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | GripperStatus | Statement / continuation | Contributes GripperStatus to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | GripperGate::evaluate( | Call, signature or argument list | Uses GripperGate::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GripperGate::evaluate |
| 9 | const GripperRequest& request) const | Statement / continuation | Contributes const GripperRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | GripperValidator validator; | Statement / continuation | Contributes GripperValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | if (!validator.valid(request.command)) | Branch, loop or handler | Controls the following block with if (!validator.valid(request.command)). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return GripperStatus::INVALID_PARAMETER; | Control transfer | Executes return GripperStatus::INVALID_PARAMETER; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | !request.hardware_enabled \|\| | Statement / continuation | Contributes !request.hardware_enabled \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | !request.commands_enabled \|\| | Statement / continuation | Contributes !request.commands_enabled \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | !request.explicit_execute) | Statement / continuation | Contributes !request.explicit_execute) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | return GripperStatus::BLOCKED; | Control transfer | Executes return GripperStatus::BLOCKED; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | if (!request.service_available) | Branch, loop or handler | Controls the following block with if (!request.service_available). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | return GripperStatus::SERVICE_UNAVAILABLE; | Control transfer | Executes return GripperStatus::SERVICE_UNAVAILABLE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | !request.hand_catalog_available \|\| | Statement / continuation | Contributes !request.hand_catalog_available \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | !request.compatible_gripper_confirmed) | Statement / continuation | Contributes !request.compatible_gripper_confirmed) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | return GripperStatus::HARDWARE_UNAVAILABLE; | Control transfer | Executes return GripperStatus::HARDWARE_UNAVAILABLE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if (!request.mode_query_valid) | Branch, loop or handler | Controls the following block with if (!request.mode_query_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | return GripperStatus::BLOCKED; | Control transfer | Executes return GripperStatus::BLOCKED; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | if (request.damping_mode) | Branch, loop or handler | Controls the following block with if (request.damping_mode). | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | return GripperStatus::DAMPING_MODE; | Control transfer | Executes return GripperStatus::DAMPING_MODE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | return GripperStatus::READY; | Control transfer | Executes return GripperStatus::READY; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-5abd3a09f27110"></a>

#### 10.1014 Booster_T2/src/core/gripper_service.cpp

- Package and format — · cpp · mode depends on caller. 13 lines.
- Role gripper service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_service.hpp](part_075.md#f-f4aaecd7508214).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gripper_service.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  GripperResult
    6  GripperService::execute(
    7      GripperController& controller,
    8      const GripperRequest& request) const
    9  {
   10      return controller.execute(request);
   11  }
   12  
   13  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gripper_service.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | GripperResult | Statement / continuation | Contributes GripperResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | GripperService::execute( | Call, signature or argument list | Uses GripperService::execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GripperService::execute |
| 7 | GripperController& controller, | Statement / continuation | Contributes GripperController& controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | const GripperRequest& request) const | Statement / continuation | Contributes const GripperRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-ff67c5d660d13b"></a>

#### 10.1015 Booster_T2/src/core/gripper_store.cpp

- Package and format — · cpp · mode depends on caller. 22 lines.
- Role gripper store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_store.hpp](part_075.md#f-01a215a2c5857c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gripper_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void
    6  GripperStore::update(
    7      const GripperResult& result)
    8  {
    9      std::lock_guard<std::mutex> lock(mutex_);
   10  
   11      result_ = result;
   12  }
   13  
   14  GripperResult
   15  GripperStore::snapshot() const
   16  {
   17      std::lock_guard<std::mutex> lock(mutex_);
   18  
   19      return result_;
   20  }
   21  
   22  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gripper_store.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | GripperStore::update( | Call, signature or argument list | Uses GripperStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GripperStore::update |
| 7 | const GripperResult& result) | Statement / continuation | Contributes const GripperResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | GripperResult | Statement / continuation | Contributes GripperResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | GripperStore::snapshot() const | Call, signature or argument list | Uses GripperStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GripperStore::snapshot |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-10d1c588b9ea8a"></a>

#### 10.1016 Booster_T2/src/core/gripper_validator.cpp

- Package and format — · cpp · mode depends on caller. 33 lines.
- Role gripper validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_validator.hpp](part_075.md#f-76c4362d985bf3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/gripper_validator.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool
    6  GripperValidator::valid(
    7      const GripperCommand& command) const
    8  {
    9      if (
   10          command.position < 0 ||
   11          command.position > 1000)
   12      {
   13          return false;
   14      }
   15  
   16      if (
   17          command.force < 50 ||
   18          command.force > 1000)
   19      {
   20          return false;
   21      }
   22  
   23      if (
   24          command.speed < 1 ||
   25          command.speed > 1000)
   26      {
   27          return false;
   28      }
   29  
   30      return true;
   31  }
   32  
   33  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/gripper_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | GripperValidator::valid( | Call, signature or argument list | Uses GripperValidator::valid in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GripperValidator::valid |
| 7 | const GripperCommand& command) const | Statement / continuation | Contributes const GripperCommand& command) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | command.position &lt; 0 \|\| | Statement / continuation | Contributes command.position &lt; 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | command.position &gt; 1000) | Statement / continuation | Contributes command.position &gt; 1000) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | command.force &lt; 50 \|\| | Statement / continuation | Contributes command.force &lt; 50 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | command.force &gt; 1000) | Statement / continuation | Contributes command.force &gt; 1000) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | command.speed &lt; 1 \|\| | Statement / continuation | Contributes command.speed &lt; 1 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | command.speed &gt; 1000) | Statement / continuation | Contributes command.speed &gt; 1000) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-d475351866ecab"></a>

#### 10.1017 Booster_T2/src/core/head_control.cpp

- Package and format — · cpp · mode depends on caller. 59 lines.
- Role head control — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control.hpp](part_075.md#f-975c3f9c491996).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/head_control.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* headCommandTypeToString(
    6      HeadCommandType type)
    7  {
    8      switch (type)
    9      {
   10          case HeadCommandType::NONE:
   11              return "NONE";
   12  
   13          case HeadCommandType::POSITION:
   14              return "POSITION";
   15  
   16          case HeadCommandType::POSITION_WITH_TIME:
   17              return "POSITION_WITH_TIME";
   18  
   19          case HeadCommandType::DIRECTION:
   20              return "DIRECTION";
   21      }
   22  
   23      return "UNKNOWN";
   24  }
   25  
   26  const char* headCommandStatusToString(
   27      HeadCommandStatus status)
   28  {
   29      switch (status)
   30      {
   31          case HeadCommandStatus::UNKNOWN:
   32              return "UNKNOWN";
   33  
   34          case HeadCommandStatus::READY:
   35              return "READY";
   36  
   37          case HeadCommandStatus::BLOCKED:
   38              return "BLOCKED";
   39  
   40          case HeadCommandStatus::SUCCESS:
   41              return "SUCCESS";
   42  
   43          case HeadCommandStatus::INVALID_REQUEST:
   44              return "INVALID_REQUEST";
   45  
   46          case HeadCommandStatus::SERVICE_UNAVAILABLE:
   47              return "SERVICE_UNAVAILABLE";
   48  
   49          case HeadCommandStatus::RPC_ERROR:
   50              return "RPC_ERROR";
   51  
   52          case HeadCommandStatus::HARDWARE_UNAVAILABLE:
   53              return "HARDWARE_UNAVAILABLE";
   54      }
   55  
   56      return "UNKNOWN";
   57  }
   58  
   59  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/head_control.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* headCommandTypeToString( | Call, signature or argument list | Uses headCommandTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | headCommandTypeToString |
| 6 | HeadCommandType type) | Statement / continuation | Contributes HeadCommandType type) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (type) | Branch, loop or handler | Controls the following block with switch (type). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case HeadCommandType::NONE: | Branch, loop or handler | Controls the following block with case HeadCommandType::NONE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "NONE"; | Control transfer | Executes return "NONE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case HeadCommandType::POSITION: | Branch, loop or handler | Controls the following block with case HeadCommandType::POSITION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "POSITION"; | Control transfer | Executes return "POSITION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case HeadCommandType::POSITION_WITH_TIME: | Branch, loop or handler | Controls the following block with case HeadCommandType::POSITION_WITH_TIME:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "POSITION_WITH_TIME"; | Control transfer | Executes return "POSITION_WITH_TIME"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case HeadCommandType::DIRECTION: | Branch, loop or handler | Controls the following block with case HeadCommandType::DIRECTION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "DIRECTION"; | Control transfer | Executes return "DIRECTION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | const char* headCommandStatusToString( | Call, signature or argument list | Uses headCommandStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | headCommandStatusToString |
| 27 | HeadCommandStatus status) | Statement / continuation | Contributes HeadCommandStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | case HeadCommandStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case HeadCommandStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | case HeadCommandStatus::READY: | Branch, loop or handler | Controls the following block with case HeadCommandStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case HeadCommandStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case HeadCommandStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | case HeadCommandStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case HeadCommandStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | case HeadCommandStatus::INVALID_REQUEST: | Branch, loop or handler | Controls the following block with case HeadCommandStatus::INVALID_REQUEST:. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | return "INVALID_REQUEST"; | Control transfer | Executes return "INVALID_REQUEST"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | case HeadCommandStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case HeadCommandStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | case HeadCommandStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case HeadCommandStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | case HeadCommandStatus::HARDWARE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case HeadCommandStatus::HARDWARE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | return "HARDWARE_UNAVAILABLE"; | Control transfer | Executes return "HARDWARE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-14e5af998d84ba"></a>

#### 10.1018 Booster_T2/src/core/head_control_formatter.cpp

- Package and format — · cpp · mode depends on caller. 130 lines.
- Role head control formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control_formatter.hpp](part_075.md#f-b52c20f481ff24).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/head_control_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  HeadControlFormatter::toText(
   10      const HeadCommandResult& r) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << std::fixed
   16          << std::setprecision(4)
   17  
   18          << "type="
   19          << headCommandTypeToString(r.type)
   20          << "\n"
   21  
   22          << "status="
   23          << headCommandStatusToString(r.status)
   24          << "\n"
   25  
   26          << "command_authorized="
   27          << (r.command_authorized ? "true" : "false")
   28          << "\n"
   29  
   30          << "command_sent="
   31          << (r.command_sent ? "true" : "false")
   32          << "\n"
   33  
   34          << "pitch_rad="
   35          << r.requested_pitch_rad
   36          << "\n"
   37  
   38          << "yaw_rad="
   39          << r.requested_yaw_rad
   40          << "\n"
   41  
   42          << "time_millis="
   43          << r.requested_time_millis
   44          << "\n"
   45  
   46          << "pitch_direction="
   47          << r.requested_pitch_direction
   48          << "\n"
   49  
   50          << "yaw_direction="
   51          << r.requested_yaw_direction
   52          << "\n"
   53  
   54          << "rpc_code="
   55          << r.rpc_code
   56          << "\n"
   57  
   58          << "backend="
   59          << r.backend
   60          << "\n"
   61  
   62          << "message="
   63          << r.message
   64          << "\n";
   65  
   66      return out.str();
   67  }
   68  
   69  std::string
   70  HeadControlFormatter::toJson(
   71      const HeadCommandResult& r) const
   72  {
   73      std::ostringstream out;
   74  
   75      out
   76          << std::fixed
   77          << std::setprecision(6)
   78  
   79          << "{"
   80  
   81          << "\"type\":\""
   82          << headCommandTypeToString(r.type)
   83          << "\","
   84  
   85          << "\"status\":\""
   86          << headCommandStatusToString(r.status)
   87          << "\","
   88  
   89          << "\"command_authorized\":"
   90          << (r.command_authorized ? "true" : "false")
   91          << ","
   92  
   93          << "\"command_sent\":"
   94          << (r.command_sent ? "true" : "false")
   95          << ","
   96  
   97          << "\"pitch_rad\":"
   98          << r.requested_pitch_rad
   99          << ","
  100  
  101          << "\"yaw_rad\":"
  102          << r.requested_yaw_rad
  103          << ","
  104  
  105          << "\"time_millis\":"
  106          << r.requested_time_millis
  107          << ","
  108  
  109          << "\"pitch_direction\":"
  110          << r.requested_pitch_direction
  111          << ","
  112  
  113          << "\"yaw_direction\":"
  114          << r.requested_yaw_direction
  115          << ","
  116  
  117          << "\"rpc_code\":"
  118          << r.rpc_code
  119          << ","
  120  
  121          << "\"backend\":\""
  122          << r.backend
  123          << "\""
  124  
  125          << "}";
  126  
  127      return out.str();
  128  }
  129  
  130  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/head_control_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | HeadControlFormatter::toText( | Call, signature or argument list | Uses HeadControlFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlFormatter::toText |
| 10 | const HeadCommandResult& r) const | Statement / continuation | Contributes const HeadCommandResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "type=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "type=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; headCommandTypeToString(r.type) | Call, signature or argument list | Uses headCommandTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | headCommandTypeToString |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; headCommandStatusToString(r.status) | Call, signature or argument list | Uses headCommandStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | headCommandStatusToString |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "command_authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "command_sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "pitch_rad=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "pitch_rad=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; r.requested_pitch_rad | JSX or markup | Contributes &lt;&lt; r.requested_pitch_rad to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "yaw_rad=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "yaw_rad=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; r.requested_yaw_rad | JSX or markup | Contributes &lt;&lt; r.requested_yaw_rad to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;&lt; "time_millis=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "time_millis=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; r.requested_time_millis | JSX or markup | Contributes &lt;&lt; r.requested_time_millis to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | &lt;&lt; "pitch_direction=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "pitch_direction=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; r.requested_pitch_direction | JSX or markup | Contributes &lt;&lt; r.requested_pitch_direction to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;&lt; "yaw_direction=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "yaw_direction=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; r.requested_yaw_direction | JSX or markup | Contributes &lt;&lt; r.requested_yaw_direction to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | &lt;&lt; "rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | &lt;&lt; r.rpc_code | JSX or markup | Contributes &lt;&lt; r.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; r.message | JSX or markup | Contributes &lt;&lt; r.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | HeadControlFormatter::toJson( | Call, signature or argument list | Uses HeadControlFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlFormatter::toJson |
| 71 | const HeadCommandResult& r) const | Statement / continuation | Contributes const HeadCommandResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | &lt;&lt; "\\"type\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"type\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; headCommandTypeToString(r.type) | Call, signature or argument list | Uses headCommandTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | headCommandTypeToString |
| 83 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; headCommandStatusToString(r.status) | Call, signature or argument list | Uses headCommandStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | headCommandStatusToString |
| 87 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | &lt;&lt; "\\"command_authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | &lt;&lt; "\\"command_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | &lt;&lt; "\\"pitch_rad\\":" | JSX or markup | Contributes &lt;&lt; "\\"pitch_rad\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; r.requested_pitch_rad | JSX or markup | Contributes &lt;&lt; r.requested_pitch_rad to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | &lt;&lt; "\\"yaw_rad\\":" | JSX or markup | Contributes &lt;&lt; "\\"yaw_rad\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; r.requested_yaw_rad | JSX or markup | Contributes &lt;&lt; r.requested_yaw_rad to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | &lt;&lt; "\\"time_millis\\":" | JSX or markup | Contributes &lt;&lt; "\\"time_millis\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; r.requested_time_millis | JSX or markup | Contributes &lt;&lt; r.requested_time_millis to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | &lt;&lt; "\\"pitch_direction\\":" | JSX or markup | Contributes &lt;&lt; "\\"pitch_direction\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; r.requested_pitch_direction | JSX or markup | Contributes &lt;&lt; r.requested_pitch_direction to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | &lt;&lt; "\\"yaw_direction\\":" | JSX or markup | Contributes &lt;&lt; "\\"yaw_direction\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; r.requested_yaw_direction | JSX or markup | Contributes &lt;&lt; r.requested_yaw_direction to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | &lt;&lt; "\\"rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; r.rpc_code | JSX or markup | Contributes &lt;&lt; r.rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | &lt;&lt; "\\"backend\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-38e6ce4ed197cd"></a>

#### 10.1019 Booster_T2/src/core/head_control_gate.cpp

- Package and format — · cpp · mode depends on caller. 21 lines.
- Role head control gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control_gate.hpp](part_075.md#f-194db26c6f402f).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/head_control_gate.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool HeadControlGate::authorized(
    6      const HeadCommandRequest& request) const
    7  {
    8      if (
    9          request.type ==
   10          HeadCommandType::NONE)
   11      {
   12          return false;
   13      }
   14  
   15      return
   16          request.enable_hardware &&
   17          request.enable_commands &&
   18          request.explicit_execute;
   19  }
   20  
   21  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/head_control_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool HeadControlGate::authorized( | Call, signature or argument list | Uses HeadControlGate::authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlGate::authorized |
| 6 | const HeadCommandRequest& request) const | Statement / continuation | Contributes const HeadCommandRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | request.type == | Statement / continuation | Contributes request.type == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | HeadCommandType::NONE) | Statement / continuation | Contributes HeadCommandType::NONE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | request.enable_hardware && | Statement / continuation | Contributes request.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | request.enable_commands && | Statement / continuation | Contributes request.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | request.explicit_execute; | Statement / continuation | Contributes request.explicit_execute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-b811db52eccda2"></a>

#### 10.1020 Booster_T2/src/core/head_control_service.cpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role head control service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control_service.hpp](part_075.md#f-87c40baf0d9425), [Booster_T2/include/booster_t2/mock_head_controller.hpp](part_075.md#f-2eb002f196484c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/head_control_service.hpp"
    2  
    3  #include "booster_t2/mock_head_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  HeadCommandResult
    8  HeadControlService::executeMock(
    9      const HeadCommandRequest& request) const
   10  {
   11      MockHeadController controller;
   12  
   13      return controller.execute(request);
   14  }
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/head_control_service.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_head_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_head_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | HeadCommandResult | Statement / continuation | Contributes HeadCommandResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | HeadControlService::executeMock( | Call, signature or argument list | Uses HeadControlService::executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlService::executeMock |
| 9 | const HeadCommandRequest& request) const | Statement / continuation | Contributes const HeadCommandRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | MockHeadController controller; | Statement / continuation | Contributes MockHeadController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-3f48b72862be37"></a>

#### 10.1021 Booster_T2/src/core/head_control_store.cpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role head control store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control_store.hpp](part_075.md#f-452081a9ac0d4c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/head_control_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void HeadControlStore::update(
    6      const HeadCommandResult& result)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      result_ = result;
   11  }
   12  
   13  HeadCommandResult
   14  HeadControlStore::snapshot() const
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      return result_;
   19  }
   20  
   21  void HeadControlStore::clear()
   22  {
   23      std::lock_guard<std::mutex> lock(mutex_);
   24  
   25      result_ = HeadCommandResult{};
   26  }
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/head_control_store.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void HeadControlStore::update( | Call, signature or argument list | Uses HeadControlStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlStore::update |
| 6 | const HeadCommandResult& result) | Statement / continuation | Contributes const HeadCommandResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | HeadCommandResult | Statement / continuation | Contributes HeadCommandResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | HeadControlStore::snapshot() const | Call, signature or argument list | Uses HeadControlStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlStore::snapshot |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | void HeadControlStore::clear() | Call, signature or argument list | Uses HeadControlStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlStore::clear |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | result_ = HeadCommandResult{}; | Assignment / declaration | Sets or initializes state with result_ = HeadCommandResult{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-7bd4a19a24913b"></a>

#### 10.1022 Booster_T2/src/core/head_control_validator.cpp

- Package and format — · cpp · mode depends on caller. 81 lines.
- Role head control validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control_validator.hpp](part_075.md#f-e17a386501c874).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/head_control_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  HeadControlValidator::HeadControlValidator(
    8      const HeadControlValidationLimits& limits)
    9      : limits_(limits)
   10  {
   11  }
   12  
   13  HeadControlValidationResult
   14  HeadControlValidator::validate(
   15      const HeadCommandRequest& request) const
   16  {
   17      HeadControlValidationResult result;
   18  
   19      result.type_valid =
   20          request.type ==
   21              HeadCommandType::POSITION ||
   22          request.type ==
   23              HeadCommandType::POSITION_WITH_TIME ||
   24          request.type ==
   25              HeadCommandType::DIRECTION;
   26  
   27      result.finite =
   28          std::isfinite(request.pitch_rad) &&
   29          std::isfinite(request.yaw_rad);
   30  
   31      result.angle_valid =
   32          std::fabs(request.pitch_rad) <=
   33              limits_.max_abs_pitch_rad &&
   34          std::fabs(request.yaw_rad) <=
   35              limits_.max_abs_yaw_rad;
   36  
   37      result.time_valid = true;
   38      result.direction_valid = true;
   39  
   40      if (
   41          request.type ==
   42          HeadCommandType::POSITION_WITH_TIME)
   43      {
   44          result.time_valid =
   45              request.time_millis > 0 &&
   46              request.time_millis <=
   47                  limits_.max_time_millis;
   48      }
   49  
   50      if (
   51          request.type ==
   52          HeadCommandType::DIRECTION)
   53      {
   54          result.direction_valid =
   55              request.pitch_direction >= -1 &&
   56              request.pitch_direction <= 1 &&
   57              request.yaw_direction >= -1 &&
   58              request.yaw_direction <= 1;
   59  
   60          /*
   61           * Direction mode does not use target angles.
   62           */
   63          result.angle_valid = true;
   64      }
   65  
   66      result.overall_valid =
   67          result.type_valid &&
   68          result.finite &&
   69          result.angle_valid &&
   70          result.time_valid &&
   71          result.direction_valid;
   72  
   73      result.message =
   74          result.overall_valid
   75              ? "Head command valid"
   76              : "Head command rejected";
   77  
   78      return result;
   79  }
   80  
   81  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/head_control_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | HeadControlValidator::HeadControlValidator( | Call, signature or argument list | Uses HeadControlValidator::HeadControlValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlValidator::HeadControlValidator |
| 8 | const HeadControlValidationLimits& limits) | Statement / continuation | Contributes const HeadControlValidationLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | HeadControlValidationResult | Statement / continuation | Contributes HeadControlValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | HeadControlValidator::validate( | Call, signature or argument list | Uses HeadControlValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HeadControlValidator::validate |
| 15 | const HeadCommandRequest& request) const | Statement / continuation | Contributes const HeadCommandRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | HeadControlValidationResult result; | Statement / continuation | Contributes HeadControlValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | result.type_valid = | Statement / continuation | Contributes result.type_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | request.type == | Statement / continuation | Contributes request.type == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | HeadCommandType::POSITION \|\| | Statement / continuation | Contributes HeadCommandType::POSITION \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | request.type == | Statement / continuation | Contributes request.type == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | HeadCommandType::POSITION_WITH_TIME \|\| | Statement / continuation | Contributes HeadCommandType::POSITION_WITH_TIME \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | request.type == | Statement / continuation | Contributes request.type == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | HeadCommandType::DIRECTION; | Statement / continuation | Contributes HeadCommandType::DIRECTION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | result.finite = | Statement / continuation | Contributes result.finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | std::isfinite(request.pitch_rad) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 29 | std::isfinite(request.yaw_rad); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | result.angle_valid = | Statement / continuation | Contributes result.angle_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | std::fabs(request.pitch_rad) &lt;= | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 33 | limits_.max_abs_pitch_rad && | Statement / continuation | Contributes limits_.max_abs_pitch_rad && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | std::fabs(request.yaw_rad) &lt;= | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 35 | limits_.max_abs_yaw_rad; | Statement / continuation | Contributes limits_.max_abs_yaw_rad; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | result.time_valid = true; | Assignment / declaration | Sets or initializes state with result.time_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | result.direction_valid = true; | Assignment / declaration | Sets or initializes state with result.direction_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | request.type == | Statement / continuation | Contributes request.type == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | HeadCommandType::POSITION_WITH_TIME) | Statement / continuation | Contributes HeadCommandType::POSITION_WITH_TIME) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | result.time_valid = | Statement / continuation | Contributes result.time_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | request.time_millis &gt; 0 && | Statement / continuation | Contributes request.time_millis &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | request.time_millis &lt;= | Statement / continuation | Contributes request.time_millis &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | limits_.max_time_millis; | Statement / continuation | Contributes limits_.max_time_millis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 51 | request.type == | Statement / continuation | Contributes request.type == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | HeadCommandType::DIRECTION) | Statement / continuation | Contributes HeadCommandType::DIRECTION) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | result.direction_valid = | Statement / continuation | Contributes result.direction_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | request.pitch_direction &gt;= -1 && | Statement / continuation | Contributes request.pitch_direction &gt;= -1 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | request.pitch_direction &lt;= 1 && | Statement / continuation | Contributes request.pitch_direction &lt;= 1 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | request.yaw_direction &gt;= -1 && | Statement / continuation | Contributes request.yaw_direction &gt;= -1 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | request.yaw_direction &lt;= 1; | Statement / continuation | Contributes request.yaw_direction &lt;= 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * Direction mode does not use target angles. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | result.angle_valid = true; | Assignment / declaration | Sets or initializes state with result.angle_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | result.overall_valid = | Statement / continuation | Contributes result.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | result.type_valid && | Statement / continuation | Contributes result.type_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | result.finite && | Statement / continuation | Contributes result.finite && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | result.angle_valid && | Statement / continuation | Contributes result.angle_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | result.time_valid && | Statement / continuation | Contributes result.time_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | result.direction_valid; | Statement / continuation | Contributes result.direction_valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | result.overall_valid | Statement / continuation | Contributes result.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | ? "Head command valid" | Statement / continuation | Contributes ? "Head command valid" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | : "Head command rejected"; | Statement / continuation | Contributes : "Head command rejected"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6b3ed9cd317cfd"></a>

#### 10.1023 Booster_T2/src/core/health_monitor.cpp

- Package and format — · cpp · mode depends on caller. 161 lines.
- Role health monitor — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/health_monitor.hpp](part_075.md#f-5ff034d18536ef).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/health_monitor.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* toString(HealthStatus status)
    6  {
    7      switch (status)
    8      {
    9          case HealthStatus::UNKNOWN:
   10              return "UNKNOWN";
   11  
   12          case HealthStatus::OK:
   13              return "OK";
   14  
   15          case HealthStatus::STALE:
   16              return "STALE";
   17  
   18          case HealthStatus::DISCONNECTED:
   19              return "DISCONNECTED";
   20      }
   21  
   22      return "UNKNOWN";
   23  }
   24  
   25  HealthMonitor::HealthMonitor(
   26      const HealthThresholds& thresholds)
   27      : thresholds_(thresholds)
   28  {
   29  }
   30  
   31  StreamHealth HealthMonitor::evaluateStream(
   32      bool valid,
   33      uint64_t timestamp_ns,
   34      uint64_t timeout_ns,
   35      uint64_t now_ns) const
   36  {
   37      StreamHealth health;
   38  
   39      health.valid = valid;
   40  
   41      if (!valid || timestamp_ns == 0)
   42      {
   43          health.status = HealthStatus::UNKNOWN;
   44          health.age_ns = 0;
   45  
   46          return health;
   47      }
   48  
   49      if (now_ns >= timestamp_ns)
   50      {
   51          health.age_ns = now_ns - timestamp_ns;
   52      }
   53      else
   54      {
   55          health.age_ns = 0;
   56      }
   57  
   58      if (health.age_ns > timeout_ns)
   59      {
   60          health.status = HealthStatus::STALE;
   61      }
   62      else
   63      {
   64          health.status = HealthStatus::OK;
   65      }
   66  
   67      return health;
   68  }
   69  
   70  RobotHealth HealthMonitor::evaluate(
   71      const RobotState& state,
   72      uint64_t now_ns) const
   73  {
   74      RobotHealth health;
   75  
   76      health.connected = state.connected;
   77  
   78      if (!state.connected)
   79      {
   80          health.overall = HealthStatus::DISCONNECTED;
   81  
   82          health.imu.status = HealthStatus::DISCONNECTED;
   83          health.battery.status = HealthStatus::DISCONNECTED;
   84          health.odometry.status = HealthStatus::DISCONNECTED;
   85          health.fall.status = HealthStatus::DISCONNECTED;
   86          health.remote_controller.status =
   87              HealthStatus::DISCONNECTED;
   88          health.joints.status = HealthStatus::DISCONNECTED;
   89  
   90          return health;
   91      }
   92  
   93      health.imu = evaluateStream(
   94          state.imu.valid,
   95          state.imu.timestamp_ns,
   96          thresholds_.imu_timeout_ns,
   97          now_ns);
   98  
   99      health.battery = evaluateStream(
  100          state.battery.valid,
  101          state.battery.timestamp_ns,
  102          thresholds_.battery_timeout_ns,
  103          now_ns);
  104  
  105      health.odometry = evaluateStream(
  106          state.odom.valid,
  107          state.odom.timestamp_ns,
  108          thresholds_.odom_timeout_ns,
  109          now_ns);
  110  
  111      health.fall = evaluateStream(
  112          state.fall.valid,
  113          state.fall.timestamp_ns,
  114          thresholds_.fall_timeout_ns,
  115          now_ns);
  116  
  117      health.remote_controller = evaluateStream(
  118          state.remote_controller.valid,
  119          state.remote_controller.timestamp_ns,
  120          thresholds_.remote_timeout_ns,
  121          now_ns);
  122  
  123      health.joints = evaluateStream(
  124          !state.joints.empty(),
  125          state.joints_timestamp_ns,
  126          thresholds_.joints_timeout_ns,
  127          now_ns);
  128  
  129      bool has_stale =
  130          health.imu.status == HealthStatus::STALE ||
  131          health.battery.status == HealthStatus::STALE ||
  132          health.odometry.status == HealthStatus::STALE ||
  133          health.fall.status == HealthStatus::STALE ||
  134          health.remote_controller.status == HealthStatus::STALE ||
  135          health.joints.status == HealthStatus::STALE;
  136  
  137      bool has_unknown =
  138          health.imu.status == HealthStatus::UNKNOWN ||
  139          health.battery.status == HealthStatus::UNKNOWN ||
  140          health.odometry.status == HealthStatus::UNKNOWN ||
  141          health.fall.status == HealthStatus::UNKNOWN ||
  142          health.remote_controller.status == HealthStatus::UNKNOWN ||
  143          health.joints.status == HealthStatus::UNKNOWN;
  144  
  145      if (has_stale)
  146      {
  147          health.overall = HealthStatus::STALE;
  148      }
  149      else if (has_unknown)
  150      {
  151          health.overall = HealthStatus::UNKNOWN;
  152      }
  153      else
  154      {
  155          health.overall = HealthStatus::OK;
  156      }
  157  
  158      return health;
  159  }
  160  
  161  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/health_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/health_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* toString(HealthStatus status) | Call, signature or argument list | Uses toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | toString |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | case HealthStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case HealthStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | case HealthStatus::OK: | Branch, loop or handler | Controls the following block with case HealthStatus::OK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | return "OK"; | Control transfer | Executes return "OK"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | case HealthStatus::STALE: | Branch, loop or handler | Controls the following block with case HealthStatus::STALE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 16 | return "STALE"; | Control transfer | Executes return "STALE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | case HealthStatus::DISCONNECTED: | Branch, loop or handler | Controls the following block with case HealthStatus::DISCONNECTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | return "DISCONNECTED"; | Control transfer | Executes return "DISCONNECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | HealthMonitor::HealthMonitor( | Call, signature or argument list | Uses HealthMonitor::HealthMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HealthMonitor::HealthMonitor |
| 26 | const HealthThresholds& thresholds) | Statement / continuation | Contributes const HealthThresholds& thresholds) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | : thresholds_(thresholds) | Call, signature or argument list | Uses thresholds_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | thresholds_ |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | StreamHealth HealthMonitor::evaluateStream( | Call, signature or argument list | Uses HealthMonitor::evaluateStream in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HealthMonitor::evaluateStream |
| 32 | bool valid, | Statement / continuation | Contributes bool valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | uint64_t timestamp_ns, | Statement / continuation | Contributes uint64_t timestamp_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | uint64_t timeout_ns, | Statement / continuation | Contributes uint64_t timeout_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | uint64_t now_ns) const | Statement / continuation | Contributes uint64_t now_ns) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | StreamHealth health; | Statement / continuation | Contributes StreamHealth health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | health.valid = valid; | Assignment / declaration | Sets or initializes state with health.valid = valid;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if (!valid \|\| timestamp_ns == 0) | Branch, loop or handler | Controls the following block with if (!valid \|\| timestamp_ns == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | health.status = HealthStatus::UNKNOWN; | Assignment / declaration | Sets or initializes state with health.status = HealthStatus::UNKNOWN;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | health.age_ns = 0; | Assignment / declaration | Sets or initializes state with health.age_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | return health; | Control transfer | Executes return health; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | if (now_ns &gt;= timestamp_ns) | Branch, loop or handler | Controls the following block with if (now_ns &gt;= timestamp_ns). | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | health.age_ns = now_ns - timestamp_ns; | Assignment / declaration | Sets or initializes state with health.age_ns = now_ns - timestamp_ns;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | health.age_ns = 0; | Assignment / declaration | Sets or initializes state with health.age_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | if (health.age_ns &gt; timeout_ns) | Branch, loop or handler | Controls the following block with if (health.age_ns &gt; timeout_ns). | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | health.status = HealthStatus::STALE; | Assignment / declaration | Sets or initializes state with health.status = HealthStatus::STALE;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | health.status = HealthStatus::OK; | Assignment / declaration | Sets or initializes state with health.status = HealthStatus::OK;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | return health; | Control transfer | Executes return health; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | RobotHealth HealthMonitor::evaluate( | Call, signature or argument list | Uses HealthMonitor::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HealthMonitor::evaluate |
| 71 | const RobotState& state, | Statement / continuation | Contributes const RobotState& state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | uint64_t now_ns) const | Statement / continuation | Contributes uint64_t now_ns) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | RobotHealth health; | Statement / continuation | Contributes RobotHealth health; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | health.connected = state.connected; | Assignment / declaration | Sets or initializes state with health.connected = state.connected;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | if (!state.connected) | Branch, loop or handler | Controls the following block with if (!state.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | health.overall = HealthStatus::DISCONNECTED; | Assignment / declaration | Sets or initializes state with health.overall = HealthStatus::DISCONNECTED;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | health.imu.status = HealthStatus::DISCONNECTED; | Assignment / declaration | Sets or initializes state with health.imu.status = HealthStatus::DISCONNECTED;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | health.battery.status = HealthStatus::DISCONNECTED; | Assignment / declaration | Sets or initializes state with health.battery.status = HealthStatus::DISCONNECTED;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 | health.odometry.status = HealthStatus::DISCONNECTED; | Assignment / declaration | Sets or initializes state with health.odometry.status = HealthStatus::DISCONNECTED;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | health.fall.status = HealthStatus::DISCONNECTED; | Assignment / declaration | Sets or initializes state with health.fall.status = HealthStatus::DISCONNECTED;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | health.remote_controller.status = | Statement / continuation | Contributes health.remote_controller.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | HealthStatus::DISCONNECTED; | Statement / continuation | Contributes HealthStatus::DISCONNECTED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | health.joints.status = HealthStatus::DISCONNECTED; | Assignment / declaration | Sets or initializes state with health.joints.status = HealthStatus::DISCONNECTED;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | return health; | Control transfer | Executes return health; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | health.imu = evaluateStream( | Assignment / declaration | Sets or initializes state with health.imu = evaluateStream(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | state.imu.valid, | Statement / continuation | Contributes state.imu.valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | state.imu.timestamp_ns, | Statement / continuation | Contributes state.imu.timestamp_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | thresholds_.imu_timeout_ns, | Statement / continuation | Contributes thresholds_.imu_timeout_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | health.battery = evaluateStream( | Assignment / declaration | Sets or initializes state with health.battery = evaluateStream(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | state.battery.valid, | Statement / continuation | Contributes state.battery.valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | state.battery.timestamp_ns, | Statement / continuation | Contributes state.battery.timestamp_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | thresholds_.battery_timeout_ns, | Statement / continuation | Contributes thresholds_.battery_timeout_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | health.odometry = evaluateStream( | Assignment / declaration | Sets or initializes state with health.odometry = evaluateStream(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | state.odom.valid, | Statement / continuation | Contributes state.odom.valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | state.odom.timestamp_ns, | Statement / continuation | Contributes state.odom.timestamp_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | thresholds_.odom_timeout_ns, | Statement / continuation | Contributes thresholds_.odom_timeout_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | health.fall = evaluateStream( | Assignment / declaration | Sets or initializes state with health.fall = evaluateStream(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 112 | state.fall.valid, | Statement / continuation | Contributes state.fall.valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | state.fall.timestamp_ns, | Statement / continuation | Contributes state.fall.timestamp_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | thresholds_.fall_timeout_ns, | Statement / continuation | Contributes thresholds_.fall_timeout_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | health.remote_controller = evaluateStream( | Assignment / declaration | Sets or initializes state with health.remote_controller = evaluateStream(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 118 | state.remote_controller.valid, | Statement / continuation | Contributes state.remote_controller.valid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | state.remote_controller.timestamp_ns, | Statement / continuation | Contributes state.remote_controller.timestamp_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | thresholds_.remote_timeout_ns, | Statement / continuation | Contributes thresholds_.remote_timeout_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | health.joints = evaluateStream( | Assignment / declaration | Sets or initializes state with health.joints = evaluateStream(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 | !state.joints.empty(), | Call, signature or argument list | Uses state.joints.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.joints.empty |
| 125 | state.joints_timestamp_ns, | Statement / continuation | Contributes state.joints_timestamp_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | thresholds_.joints_timeout_ns, | Statement / continuation | Contributes thresholds_.joints_timeout_ns, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | bool has_stale = | Statement / continuation | Contributes bool has_stale = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | health.imu.status == HealthStatus::STALE \|\| | Statement / continuation | Contributes health.imu.status == HealthStatus::STALE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | health.battery.status == HealthStatus::STALE \|\| | Statement / continuation | Contributes health.battery.status == HealthStatus::STALE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | health.odometry.status == HealthStatus::STALE \|\| | Statement / continuation | Contributes health.odometry.status == HealthStatus::STALE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | health.fall.status == HealthStatus::STALE \|\| | Statement / continuation | Contributes health.fall.status == HealthStatus::STALE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | health.remote_controller.status == HealthStatus::STALE \|\| | Statement / continuation | Contributes health.remote_controller.status == HealthStatus::STALE \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | health.joints.status == HealthStatus::STALE; | Statement / continuation | Contributes health.joints.status == HealthStatus::STALE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | bool has_unknown = | Statement / continuation | Contributes bool has_unknown = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | health.imu.status == HealthStatus::UNKNOWN \|\| | Statement / continuation | Contributes health.imu.status == HealthStatus::UNKNOWN \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | health.battery.status == HealthStatus::UNKNOWN \|\| | Statement / continuation | Contributes health.battery.status == HealthStatus::UNKNOWN \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | health.odometry.status == HealthStatus::UNKNOWN \|\| | Statement / continuation | Contributes health.odometry.status == HealthStatus::UNKNOWN \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | health.fall.status == HealthStatus::UNKNOWN \|\| | Statement / continuation | Contributes health.fall.status == HealthStatus::UNKNOWN \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | health.remote_controller.status == HealthStatus::UNKNOWN \|\| | Statement / continuation | Contributes health.remote_controller.status == HealthStatus::UNKNOWN \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | health.joints.status == HealthStatus::UNKNOWN; | Statement / continuation | Contributes health.joints.status == HealthStatus::UNKNOWN; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | if (has_stale) | Branch, loop or handler | Controls the following block with if (has_stale). | Can change which calls and state updates execute. | Enclosing implementation |
| 146 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | health.overall = HealthStatus::STALE; | Assignment / declaration | Sets or initializes state with health.overall = HealthStatus::STALE;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | else if (has_unknown) | Branch, loop or handler | Controls the following block with else if (has_unknown). | Can change which calls and state updates execute. | Enclosing implementation |
| 150 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | health.overall = HealthStatus::UNKNOWN; | Assignment / declaration | Sets or initializes state with health.overall = HealthStatus::UNKNOWN;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 154 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | health.overall = HealthStatus::OK; | Assignment / declaration | Sets or initializes state with health.overall = HealthStatus::OK;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | return health; | Control transfer | Executes return health; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-22801dd08bec5f"></a>

#### 10.1024 Booster_T2/src/core/identity_store.cpp

- Package and format — · cpp · mode depends on caller. 36 lines.
- Role identity store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/identity_store.hpp](part_075.md#f-05ce2e9f17cf2c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/identity_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void IdentityStore::clear()
    6  {
    7      std::lock_guard<std::mutex> lock(mutex_);
    8  
    9      identity_ =
   10          RobotIdentity{};
   11  }
   12  
   13  void IdentityStore::update(
   14      const RobotIdentity& identity)
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      identity_ =
   19          identity;
   20  }
   21  
   22  RobotIdentity IdentityStore::snapshot() const
   23  {
   24      std::lock_guard<std::mutex> lock(mutex_);
   25  
   26      return identity_;
   27  }
   28  
   29  bool IdentityStore::valid() const
   30  {
   31      std::lock_guard<std::mutex> lock(mutex_);
   32  
   33      return identity_.valid;
   34  }
   35  
   36  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/identity_store.hpp" | Preprocessor directive | Applies #include "booster_t2/identity_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void IdentityStore::clear() | Call, signature or argument list | Uses IdentityStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IdentityStore::clear |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | identity_ = | Statement / continuation | Contributes identity_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | RobotIdentity{}; | Statement / continuation | Contributes RobotIdentity{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | void IdentityStore::update( | Call, signature or argument list | Uses IdentityStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IdentityStore::update |
| 14 | const RobotIdentity& identity) | Statement / continuation | Contributes const RobotIdentity& identity) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | identity_ = | Statement / continuation | Contributes identity_ = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | identity; | Statement / continuation | Contributes identity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | RobotIdentity IdentityStore::snapshot() const | Call, signature or argument list | Uses IdentityStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IdentityStore::snapshot |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | return identity_; | Control transfer | Executes return identity_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | bool IdentityStore::valid() const | Call, signature or argument list | Uses IdentityStore::valid in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | IdentityStore::valid |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | return identity_.valid; | Control transfer | Executes return identity_.valid; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c6bdd890196204"></a>

#### 10.1025 Booster_T2/src/core/imu_formatter.cpp

- Package and format — · cpp · mode depends on caller. 214 lines.
- Role imu formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/imu_formatter.hpp](part_075.md#f-5bc658e010c99a).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/imu_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string ImuFormatter::toText(
    9      const ImuSample& s,
   10      const ImuStatus& h,
   11      const ImuValidationResult& v) const
   12  {
   13      std::ostringstream out;
   14  
   15      out
   16          << std::fixed
   17          << std::setprecision(6)
   18  
   19          << "health="
   20          << imuHealthToString(h.health)
   21          << "\n"
   22  
   23          << "connected="
   24          << (s.connected ? "true" : "false")
   25          << "\n"
   26  
   27          << "valid="
   28          << (s.valid ? "true" : "false")
   29          << "\n"
   30  
   31          << "timestamp_ns="
   32          << s.timestamp_ns
   33          << "\n"
   34  
   35          << "age_ns="
   36          << h.age_ns
   37          << "\n"
   38  
   39          << "rpy="
   40          << s.rpy[0]
   41          << ","
   42          << s.rpy[1]
   43          << ","
   44          << s.rpy[2]
   45          << "\n"
   46  
   47          << "gyro="
   48          << s.gyro[0]
   49          << ","
   50          << s.gyro[1]
   51          << ","
   52          << s.gyro[2]
   53          << "\n"
   54  
   55          << "acc="
   56          << s.acc[0]
   57          << ","
   58          << s.acc[1]
   59          << ","
   60          << s.acc[2]
   61          << "\n"
   62  
   63          << "gyro_norm="
   64          << v.gyro_norm
   65          << "\n"
   66  
   67          << "acceleration_norm="
   68          << v.acceleration_norm
   69          << "\n"
   70  
   71          << "finite="
   72          << (v.finite ? "true" : "false")
   73          << "\n"
   74  
   75          << "rpy_plausible="
   76          << (v.rpy_plausible ? "true" : "false")
   77          << "\n"
   78  
   79          << "gyro_plausible="
   80          << (v.gyro_plausible ? "true" : "false")
   81          << "\n"
   82  
   83          << "acceleration_plausible="
   84          << (
   85              v.acceleration_plausible
   86                  ? "true"
   87                  : "false")
   88          << "\n"
   89  
   90          << "validation="
   91          << (
   92              v.overall_valid
   93                  ? "PASS"
   94                  : "FAIL")
   95          << "\n"
   96  
   97          << "source="
   98          << s.source
   99          << "\n"
  100  
  101          << "message="
  102          << s.message
  103          << "\n";
  104  
  105      return out.str();
  106  }
  107  
  108  std::string ImuFormatter::toJson(
  109      const ImuSample& s,
  110      const ImuStatus& h,
  111      const ImuValidationResult& v) const
  112  {
  113      std::ostringstream out;
  114  
  115      out
  116          << std::fixed
  117          << std::setprecision(6)
  118  
  119          << "{"
  120  
  121          << "\"health\":\""
  122          << imuHealthToString(h.health)
  123          << "\","
  124  
  125          << "\"connected\":"
  126          << (s.connected ? "true" : "false")
  127          << ","
  128  
  129          << "\"valid\":"
  130          << (s.valid ? "true" : "false")
  131          << ","
  132  
  133          << "\"timestamp_ns\":"
  134          << s.timestamp_ns
  135          << ","
  136  
  137          << "\"age_ns\":"
  138          << h.age_ns
  139          << ","
  140  
  141          << "\"rpy\":["
  142          << s.rpy[0]
  143          << ","
  144          << s.rpy[1]
  145          << ","
  146          << s.rpy[2]
  147          << "],"
  148  
  149          << "\"gyro\":["
  150          << s.gyro[0]
  151          << ","
  152          << s.gyro[1]
  153          << ","
  154          << s.gyro[2]
  155          << "],"
  156  
  157          << "\"acc\":["
  158          << s.acc[0]
  159          << ","
  160          << s.acc[1]
  161          << ","
  162          << s.acc[2]
  163          << "],"
  164  
  165          << "\"gyro_norm\":"
  166          << v.gyro_norm
  167          << ","
  168  
  169          << "\"acceleration_norm\":"
  170          << v.acceleration_norm
  171          << ","
  172  
  173          << "\"finite\":"
  174          << (v.finite ? "true" : "false")
  175          << ","
  176  
  177          << "\"rpy_plausible\":"
  178          << (
  179              v.rpy_plausible
  180                  ? "true"
  181                  : "false")
  182          << ","
  183  
  184          << "\"gyro_plausible\":"
  185          << (
  186              v.gyro_plausible
  187                  ? "true"
  188                  : "false")
  189          << ","
  190  
  191          << "\"acceleration_plausible\":"
  192          << (
  193              v.acceleration_plausible
  194                  ? "true"
  195                  : "false")
  196          << ","
  197  
  198          << "\"validation_pass\":"
  199          << (
  200              v.overall_valid
  201                  ? "true"
  202                  : "false")
  203          << ","
  204  
  205          << "\"source\":\""
  206          << s.source
  207          << "\""
  208  
  209          << "}";
  210  
  211      return out.str();
  212  }
  213  
  214  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/imu_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string ImuFormatter::toText( | Call, signature or argument list | Uses ImuFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuFormatter::toText |
| 9 | const ImuSample& s, | Statement / continuation | Contributes const ImuSample& s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | const ImuStatus& h, | Statement / continuation | Contributes const ImuStatus& h, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | const ImuValidationResult& v) const | Statement / continuation | Contributes const ImuValidationResult& v) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | &lt;&lt; "health=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "health=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | &lt;&lt; imuHealthToString(h.health) | Call, signature or argument list | Uses imuHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imuHealthToString |
| 21 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | &lt;&lt; "connected=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "connected=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;&lt; (s.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | &lt;&lt; "valid=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "valid=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | &lt;&lt; (s.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | &lt;&lt; "timestamp_ns=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "timestamp_ns=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | &lt;&lt; s.timestamp_ns | JSX or markup | Contributes &lt;&lt; s.timestamp_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | &lt;&lt; "age_ns=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "age_ns=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;&lt; h.age_ns | JSX or markup | Contributes &lt;&lt; h.age_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | &lt;&lt; "rpy=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rpy=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | &lt;&lt; s.rpy[0] | JSX or markup | Contributes &lt;&lt; s.rpy[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; s.rpy[1] | JSX or markup | Contributes &lt;&lt; s.rpy[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; s.rpy[2] | JSX or markup | Contributes &lt;&lt; s.rpy[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | &lt;&lt; "gyro=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "gyro=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;&lt; s.gyro[0] | JSX or markup | Contributes &lt;&lt; s.gyro[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; s.gyro[1] | JSX or markup | Contributes &lt;&lt; s.gyro[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; s.gyro[2] | JSX or markup | Contributes &lt;&lt; s.gyro[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | &lt;&lt; "acc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "acc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | &lt;&lt; s.acc[0] | JSX or markup | Contributes &lt;&lt; s.acc[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;&lt; s.acc[1] | JSX or markup | Contributes &lt;&lt; s.acc[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; s.acc[2] | JSX or markup | Contributes &lt;&lt; s.acc[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | &lt;&lt; "gyro_norm=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "gyro_norm=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | &lt;&lt; v.gyro_norm | JSX or markup | Contributes &lt;&lt; v.gyro_norm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | &lt;&lt; "acceleration_norm=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "acceleration_norm=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | &lt;&lt; v.acceleration_norm | JSX or markup | Contributes &lt;&lt; v.acceleration_norm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | &lt;&lt; "finite=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "finite=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | &lt;&lt; (v.finite ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.finite ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | &lt;&lt; "rpy_plausible=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "rpy_plausible=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | &lt;&lt; (v.rpy_plausible ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.rpy_plausible ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | &lt;&lt; "gyro_plausible=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "gyro_plausible=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | &lt;&lt; (v.gyro_plausible ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.gyro_plausible ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | &lt;&lt; "acceleration_plausible=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "acceleration_plausible=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | v.acceleration_plausible | Statement / continuation | Contributes v.acceleration_plausible to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | &lt;&lt; "validation=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "validation=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | v.overall_valid | Statement / continuation | Contributes v.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | ? "PASS" | Statement / continuation | Contributes ? "PASS" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | : "FAIL") | Statement / continuation | Contributes : "FAIL") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | &lt;&lt; "source=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "source=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 | &lt;&lt; s.message | JSX or markup | Contributes &lt;&lt; s.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | std::string ImuFormatter::toJson( | Call, signature or argument list | Uses ImuFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuFormatter::toJson |
| 109 | const ImuSample& s, | Statement / continuation | Contributes const ImuSample& s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | const ImuStatus& h, | Statement / continuation | Contributes const ImuStatus& h, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | const ImuValidationResult& v) const | Statement / continuation | Contributes const ImuValidationResult& v) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | &lt;&lt; "\\"health\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"health\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; imuHealthToString(h.health) | Call, signature or argument list | Uses imuHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imuHealthToString |
| 123 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | &lt;&lt; "\\"connected\\":" | JSX or markup | Contributes &lt;&lt; "\\"connected\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; (s.connected ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.connected ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | &lt;&lt; "\\"valid\\":" | JSX or markup | Contributes &lt;&lt; "\\"valid\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; (s.valid ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (s.valid ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | &lt;&lt; "\\"timestamp_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"timestamp_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | &lt;&lt; s.timestamp_ns | JSX or markup | Contributes &lt;&lt; s.timestamp_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | &lt;&lt; "\\"age_ns\\":" | JSX or markup | Contributes &lt;&lt; "\\"age_ns\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; h.age_ns | JSX or markup | Contributes &lt;&lt; h.age_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | &lt;&lt; "\\"rpy\\":[" | JSX or markup | Contributes &lt;&lt; "\\"rpy\\":[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; s.rpy[0] | JSX or markup | Contributes &lt;&lt; s.rpy[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; s.rpy[1] | JSX or markup | Contributes &lt;&lt; s.rpy[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; s.rpy[2] | JSX or markup | Contributes &lt;&lt; s.rpy[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | &lt;&lt; "\\"gyro\\":[" | JSX or markup | Contributes &lt;&lt; "\\"gyro\\":[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 | &lt;&lt; s.gyro[0] | JSX or markup | Contributes &lt;&lt; s.gyro[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; s.gyro[1] | JSX or markup | Contributes &lt;&lt; s.gyro[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | &lt;&lt; s.gyro[2] | JSX or markup | Contributes &lt;&lt; s.gyro[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | &lt;&lt; "\\"acc\\":[" | JSX or markup | Contributes &lt;&lt; "\\"acc\\":[" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 | &lt;&lt; s.acc[0] | JSX or markup | Contributes &lt;&lt; s.acc[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; s.acc[1] | JSX or markup | Contributes &lt;&lt; s.acc[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 | &lt;&lt; s.acc[2] | JSX or markup | Contributes &lt;&lt; s.acc[2] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 163 | &lt;&lt; "]," | JSX or markup | Contributes &lt;&lt; "]," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | &lt;&lt; "\\"gyro_norm\\":" | JSX or markup | Contributes &lt;&lt; "\\"gyro_norm\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;&lt; v.gyro_norm | JSX or markup | Contributes &lt;&lt; v.gyro_norm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | &lt;&lt; "\\"acceleration_norm\\":" | JSX or markup | Contributes &lt;&lt; "\\"acceleration_norm\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; v.acceleration_norm | JSX or markup | Contributes &lt;&lt; v.acceleration_norm to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | &lt;&lt; "\\"finite\\":" | JSX or markup | Contributes &lt;&lt; "\\"finite\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 174 | &lt;&lt; (v.finite ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (v.finite ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | &lt;&lt; "\\"rpy_plausible\\":" | JSX or markup | Contributes &lt;&lt; "\\"rpy_plausible\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 | v.rpy_plausible | Statement / continuation | Contributes v.rpy_plausible to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | &lt;&lt; "\\"gyro_plausible\\":" | JSX or markup | Contributes &lt;&lt; "\\"gyro_plausible\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 | v.gyro_plausible | Statement / continuation | Contributes v.gyro_plausible to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | &lt;&lt; "\\"acceleration_plausible\\":" | JSX or markup | Contributes &lt;&lt; "\\"acceleration_plausible\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 | v.acceleration_plausible | Statement / continuation | Contributes v.acceleration_plausible to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | &lt;&lt; "\\"validation_pass\\":" | JSX or markup | Contributes &lt;&lt; "\\"validation_pass\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 199 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 200 | v.overall_valid | Statement / continuation | Contributes v.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | &lt;&lt; "\\"source\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 206 | &lt;&lt; s.source | JSX or markup | Contributes &lt;&lt; s.source to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 212 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-53085edebe71d2"></a>

#### 10.1026 Booster_T2/src/core/imu_monitor.cpp

- Package and format — · cpp · mode depends on caller. 76 lines.
- Role imu monitor — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/imu_monitor.hpp](part_075.md#f-1c4a1bb03e568b).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/imu_monitor.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  ImuMonitor::ImuMonitor(
    6      uint64_t stale_threshold_ns)
    7      : stale_threshold_ns_(
    8            stale_threshold_ns)
    9  {
   10  }
   11  
   12  ImuStatus ImuMonitor::evaluate(
   13      const ImuSample& sample,
   14      uint64_t now_ns) const
   15  {
   16      ImuStatus status;
   17  
   18      status.now_ns = now_ns;
   19  
   20      status.timestamp_ns =
   21          sample.timestamp_ns;
   22  
   23      status.stale_threshold_ns =
   24          stale_threshold_ns_;
   25  
   26      status.connected =
   27          sample.connected;
   28  
   29      status.valid =
   30          sample.valid;
   31  
   32      if (!sample.connected)
   33      {
   34          status.health =
   35              ImuHealth::DISCONNECTED;
   36  
   37          return status;
   38      }
   39  
   40      if (!sample.valid)
   41      {
   42          status.health =
   43              ImuHealth::INVALID;
   44  
   45          return status;
   46      }
   47  
   48      if (now_ns < sample.timestamp_ns)
   49      {
   50          status.health =
   51              ImuHealth::ERROR;
   52  
   53          return status;
   54      }
   55  
   56      status.age_ns =
   57          now_ns -
   58          sample.timestamp_ns;
   59  
   60      if (
   61          status.age_ns >
   62          stale_threshold_ns_)
   63      {
   64          status.health =
   65              ImuHealth::STALE;
   66  
   67          return status;
   68      }
   69  
   70      status.health =
   71          ImuHealth::OK;
   72  
   73      return status;
   74  }
   75  
   76  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/imu_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | ImuMonitor::ImuMonitor( | Call, signature or argument list | Uses ImuMonitor::ImuMonitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuMonitor::ImuMonitor |
| 6 | uint64_t stale_threshold_ns) | Statement / continuation | Contributes uint64_t stale_threshold_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | : stale_threshold_ns_( | Call, signature or argument list | Uses stale_threshold_ns_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stale_threshold_ns_ |
| 8 | stale_threshold_ns) | Statement / continuation | Contributes stale_threshold_ns) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | ImuStatus ImuMonitor::evaluate( | Call, signature or argument list | Uses ImuMonitor::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuMonitor::evaluate |
| 13 | const ImuSample& sample, | Statement / continuation | Contributes const ImuSample& sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | uint64_t now_ns) const | Statement / continuation | Contributes uint64_t now_ns) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | ImuStatus status; | Statement / continuation | Contributes ImuStatus status; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | status.now_ns = now_ns; | Assignment / declaration | Sets or initializes state with status.now_ns = now_ns;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | status.timestamp_ns = | Statement / continuation | Contributes status.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | sample.timestamp_ns; | Statement / continuation | Contributes sample.timestamp_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | status.stale_threshold_ns = | Statement / continuation | Contributes status.stale_threshold_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | stale_threshold_ns_; | Statement / continuation | Contributes stale_threshold_ns_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | status.connected = | Statement / continuation | Contributes status.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | sample.connected; | Statement / continuation | Contributes sample.connected; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | status.valid = | Statement / continuation | Contributes status.valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | sample.valid; | Statement / continuation | Contributes sample.valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | if (!sample.connected) | Branch, loop or handler | Controls the following block with if (!sample.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ImuHealth::DISCONNECTED; | Statement / continuation | Contributes ImuHealth::DISCONNECTED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | if (!sample.valid) | Branch, loop or handler | Controls the following block with if (!sample.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | ImuHealth::INVALID; | Statement / continuation | Contributes ImuHealth::INVALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | if (now_ns &lt; sample.timestamp_ns) | Branch, loop or handler | Controls the following block with if (now_ns &lt; sample.timestamp_ns). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | ImuHealth::ERROR; | Statement / continuation | Contributes ImuHealth::ERROR; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | status.age_ns = | Statement / continuation | Contributes status.age_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | now_ns - | Statement / continuation | Contributes now_ns - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | sample.timestamp_ns; | Statement / continuation | Contributes sample.timestamp_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | status.age_ns &gt; | Statement / continuation | Contributes status.age_ns &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | stale_threshold_ns_) | Statement / continuation | Contributes stale_threshold_ns_) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | ImuHealth::STALE; | Statement / continuation | Contributes ImuHealth::STALE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | status.health = | Statement / continuation | Contributes status.health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | ImuHealth::OK; | Statement / continuation | Contributes ImuHealth::OK; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | return status; | Control transfer | Executes return status; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2ec5af5b566e28"></a>

#### 10.1027 Booster_T2/src/core/imu_service.cpp

- Package and format — · cpp · mode depends on caller. 61 lines.
- Role imu service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/imu_service.hpp](part_075.md#f-70a85e39a78feb), [Booster_T2/include/booster_t2/mock_imu_source.hpp](part_075.md#f-727c4b26d2b99e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/imu_service.hpp"
    2  
    3  #include "booster_t2/mock_imu_source.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  std::unique_ptr<ImuSource>
    8  ImuService::createSource(
    9      StartupProfile profile) const
   10  {
   11      if (
   12          profile ==
   13          StartupProfile::MOCK)
   14      {
   15          return std::make_unique<
   16              MockImuSource>();
   17      }
   18  
   19      return nullptr;
   20  }
   21  
   22  ImuSample ImuService::read(
   23      StartupProfile profile) const
   24  {
   25      auto source =
   26          createSource(profile);
   27  
   28      if (source)
   29      {
   30          return source->read();
   31      }
   32  
   33      ImuSample sample;
   34  
   35      sample.valid = false;
   36  
   37      sample.connected = false;
   38  
   39      if (
   40          profile ==
   41          StartupProfile::REAL_READONLY)
   42      {
   43          sample.source =
   44              "RealLowStateImu";
   45  
   46          sample.message =
   47              "Use booster_real_imu_probe with physical T2";
   48  
   49          return sample;
   50      }
   51  
   52      sample.source =
   53          "ImuService";
   54  
   55      sample.message =
   56          "IMU unavailable for this profile";
   57  
   58      return sample;
   59  }
   60  
   61  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/imu_service.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_imu_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_imu_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | std::unique_ptr&lt;ImuSource&gt; | Statement / continuation | Contributes std::unique_ptr&lt;ImuSource&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ImuService::createSource( | Call, signature or argument list | Uses ImuService::createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuService::createSource |
| 9 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | StartupProfile::MOCK) | Statement / continuation | Contributes StartupProfile::MOCK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | return std::make_unique&lt; | Control transfer | Executes return std::make_unique&lt; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | MockImuSource&gt;(); | Call, signature or argument list | Uses MockImuSource&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | MockImuSource&gt; |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return nullptr; | Control transfer | Executes return nullptr; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | ImuSample ImuService::read( | Call, signature or argument list | Uses ImuService::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuService::read |
| 23 | StartupProfile profile) const | Statement / continuation | Contributes StartupProfile profile) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | auto source = | Statement / continuation | Contributes auto source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | createSource(profile); | Call, signature or argument list | Uses createSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | createSource |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | if (source) | Branch, loop or handler | Controls the following block with if (source). | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | return source-&gt;read(); | Control transfer | Executes return source-&gt;read(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | ImuSample sample; | Statement / continuation | Contributes ImuSample sample; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | sample.valid = false; | Assignment / declaration | Sets or initializes state with sample.valid = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | sample.connected = false; | Assignment / declaration | Sets or initializes state with sample.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | StartupProfile::REAL_READONLY) | Statement / continuation | Contributes StartupProfile::REAL_READONLY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | "RealLowStateImu"; | Statement / continuation | Contributes "RealLowStateImu"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "Use booster_real_imu_probe with physical T2"; | Statement / continuation | Contributes "Use booster_real_imu_probe with physical T2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | sample.source = | Statement / continuation | Contributes sample.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "ImuService"; | Statement / continuation | Contributes "ImuService"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | sample.message = | Statement / continuation | Contributes sample.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "IMU unavailable for this profile"; | Statement / continuation | Contributes "IMU unavailable for this profile"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return sample; | Control transfer | Executes return sample; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-68a20ffe10316b"></a>

#### 10.1028 Booster_T2/src/core/imu_state.cpp

- Package and format — · cpp · mode depends on caller. 32 lines.
- Role imu state — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/imu_state.hpp](part_075.md#f-b747a29ea09ccc).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/imu_state.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* imuHealthToString(
    6      ImuHealth health)
    7  {
    8      switch (health)
    9      {
   10          case ImuHealth::UNKNOWN:
   11              return "UNKNOWN";
   12  
   13          case ImuHealth::OK:
   14              return "OK";
   15  
   16          case ImuHealth::STALE:
   17              return "STALE";
   18  
   19          case ImuHealth::DISCONNECTED:
   20              return "DISCONNECTED";
   21  
   22          case ImuHealth::INVALID:
   23              return "INVALID";
   24  
   25          case ImuHealth::ERROR:
   26              return "ERROR";
   27      }
   28  
   29      return "UNKNOWN";
   30  }
   31  
   32  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/imu_state.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* imuHealthToString( | Call, signature or argument list | Uses imuHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | imuHealthToString |
| 6 | ImuHealth health) | Statement / continuation | Contributes ImuHealth health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (health) | Branch, loop or handler | Controls the following block with switch (health). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case ImuHealth::UNKNOWN: | Branch, loop or handler | Controls the following block with case ImuHealth::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case ImuHealth::OK: | Branch, loop or handler | Controls the following block with case ImuHealth::OK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "OK"; | Control transfer | Executes return "OK"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case ImuHealth::STALE: | Branch, loop or handler | Controls the following block with case ImuHealth::STALE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "STALE"; | Control transfer | Executes return "STALE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case ImuHealth::DISCONNECTED: | Branch, loop or handler | Controls the following block with case ImuHealth::DISCONNECTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "DISCONNECTED"; | Control transfer | Executes return "DISCONNECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case ImuHealth::INVALID: | Branch, loop or handler | Controls the following block with case ImuHealth::INVALID:. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | return "INVALID"; | Control transfer | Executes return "INVALID"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | case ImuHealth::ERROR: | Branch, loop or handler | Controls the following block with case ImuHealth::ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | return "ERROR"; | Control transfer | Executes return "ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-27958742d4aa14"></a>

#### 10.1029 Booster_T2/src/core/imu_store.cpp

- Package and format — · cpp · mode depends on caller. 27 lines.
- Role imu store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/imu_store.hpp](part_075.md#f-4caca75f88f75c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/imu_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void ImuStore::update(
    6      const ImuSample& sample)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      sample_ = sample;
   11  }
   12  
   13  ImuSample ImuStore::snapshot() const
   14  {
   15      std::lock_guard<std::mutex> lock(mutex_);
   16  
   17      return sample_;
   18  }
   19  
   20  void ImuStore::clear()
   21  {
   22      std::lock_guard<std::mutex> lock(mutex_);
   23  
   24      sample_ = ImuSample{};
   25  }
   26  
   27  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/imu_store.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void ImuStore::update( | Call, signature or argument list | Uses ImuStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuStore::update |
| 6 | const ImuSample& sample) | Statement / continuation | Contributes const ImuSample& sample) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | sample_ = sample; | Assignment / declaration | Sets or initializes state with sample_ = sample;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | ImuSample ImuStore::snapshot() const | Call, signature or argument list | Uses ImuStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuStore::snapshot |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | return sample_; | Control transfer | Executes return sample_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | void ImuStore::clear() | Call, signature or argument list | Uses ImuStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuStore::clear |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | sample_ = ImuSample{}; | Assignment / declaration | Sets or initializes state with sample_ = ImuSample{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9bd6ef878f3fd4"></a>

#### 10.1030 Booster_T2/src/core/imu_validator.cpp

- Package and format — · cpp · mode depends on caller. 105 lines.
- Role imu validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/imu_validator.hpp](part_075.md#f-efae96ae2fe425).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/imu_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  namespace {
    8  
    9  bool finite3(
   10      const std::array<double, 3>& v)
   11  {
   12      return
   13          std::isfinite(v[0]) &&
   14          std::isfinite(v[1]) &&
   15          std::isfinite(v[2]);
   16  }
   17  
   18  double norm3(
   19      const std::array<double, 3>& v)
   20  {
   21      return std::sqrt(
   22          v[0] * v[0] +
   23          v[1] * v[1] +
   24          v[2] * v[2]);
   25  }
   26  
   27  }  // namespace
   28  
   29  ImuValidator::ImuValidator(
   30      const ImuValidationLimits& limits)
   31      : limits_(limits)
   32  {
   33  }
   34  
   35  ImuValidationResult
   36  ImuValidator::validate(
   37      const ImuSample& sample) const
   38  {
   39      ImuValidationResult result;
   40  
   41      const bool rpy_finite =
   42          finite3(sample.rpy);
   43  
   44      const bool gyro_finite =
   45          finite3(sample.gyro);
   46  
   47      const bool acc_finite =
   48          finite3(sample.acc);
   49  
   50      result.finite =
   51          rpy_finite &&
   52          gyro_finite &&
   53          acc_finite;
   54  
   55      if (!result.finite)
   56      {
   57          result.message =
   58              "IMU contains non-finite values";
   59  
   60          return result;
   61      }
   62  
   63      result.gyro_norm =
   64          norm3(sample.gyro);
   65  
   66      result.acceleration_norm =
   67          norm3(sample.acc);
   68  
   69      result.rpy_plausible =
   70          std::abs(sample.rpy[0]) <=
   71              limits_.max_abs_rpy &&
   72          std::abs(sample.rpy[1]) <=
   73              limits_.max_abs_rpy &&
   74          std::abs(sample.rpy[2]) <=
   75              limits_.max_abs_rpy;
   76  
   77      result.gyro_plausible =
   78          result.gyro_norm <=
   79          limits_.max_gyro_norm;
   80  
   81      result.acceleration_plausible =
   82          result.acceleration_norm <=
   83          limits_.max_acceleration_norm;
   84  
   85      result.overall_valid =
   86          sample.valid &&
   87          result.rpy_plausible &&
   88          result.gyro_plausible &&
   89          result.acceleration_plausible;
   90  
   91      if (result.overall_valid)
   92      {
   93          result.message =
   94              "IMU sample passes development plausibility checks";
   95      }
   96      else
   97      {
   98          result.message =
   99              "IMU sample failed development plausibility checks";
  100      }
  101  
  102      return result;
  103  }
  104  
  105  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/imu_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | bool finite3( | Call, signature or argument list | Uses finite3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | finite3 |
| 10 | const std::array&lt;double, 3&gt;& v) | Statement / continuation | Contributes const std::array&lt;double, 3&gt;& v) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | std::isfinite(v[0]) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 14 | std::isfinite(v[1]) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 15 | std::isfinite(v[2]); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | double norm3( | Call, signature or argument list | Uses norm3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | norm3 |
| 19 | const std::array&lt;double, 3&gt;& v) | Statement / continuation | Contributes const std::array&lt;double, 3&gt;& v) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | return std::sqrt( | Control transfer | Executes return std::sqrt( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | v[0] * v[0] + | Statement / continuation | Contributes v[0] * v[0] + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | v[1] * v[1] + | Statement / continuation | Contributes v[1] * v[1] + to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | v[2] * v[2]); | Statement / continuation | Contributes v[2] * v[2]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | ImuValidator::ImuValidator( | Call, signature or argument list | Uses ImuValidator::ImuValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuValidator::ImuValidator |
| 30 | const ImuValidationLimits& limits) | Statement / continuation | Contributes const ImuValidationLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | ImuValidationResult | Statement / continuation | Contributes ImuValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ImuValidator::validate( | Call, signature or argument list | Uses ImuValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ImuValidator::validate |
| 37 | const ImuSample& sample) const | Statement / continuation | Contributes const ImuSample& sample) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | ImuValidationResult result; | Statement / continuation | Contributes ImuValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | const bool rpy_finite = | Statement / continuation | Contributes const bool rpy_finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | finite3(sample.rpy); | Call, signature or argument list | Uses finite3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | finite3 |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | const bool gyro_finite = | Statement / continuation | Contributes const bool gyro_finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | finite3(sample.gyro); | Call, signature or argument list | Uses finite3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | finite3 |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | const bool acc_finite = | Statement / continuation | Contributes const bool acc_finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | finite3(sample.acc); | Call, signature or argument list | Uses finite3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | finite3 |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | result.finite = | Statement / continuation | Contributes result.finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | rpy_finite && | Statement / continuation | Contributes rpy_finite && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | gyro_finite && | Statement / continuation | Contributes gyro_finite && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | acc_finite; | Statement / continuation | Contributes acc_finite; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if (!result.finite) | Branch, loop or handler | Controls the following block with if (!result.finite). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "IMU contains non-finite values"; | Statement / continuation | Contributes "IMU contains non-finite values"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | result.gyro_norm = | Statement / continuation | Contributes result.gyro_norm = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | norm3(sample.gyro); | Call, signature or argument list | Uses norm3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | norm3 |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | result.acceleration_norm = | Statement / continuation | Contributes result.acceleration_norm = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | norm3(sample.acc); | Call, signature or argument list | Uses norm3 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | norm3 |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | result.rpy_plausible = | Statement / continuation | Contributes result.rpy_plausible = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | std::abs(sample.rpy[0]) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 71 | limits_.max_abs_rpy && | Statement / continuation | Contributes limits_.max_abs_rpy && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | std::abs(sample.rpy[1]) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 73 | limits_.max_abs_rpy && | Statement / continuation | Contributes limits_.max_abs_rpy && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | std::abs(sample.rpy[2]) &lt;= | Call, signature or argument list | Uses std::abs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::abs |
| 75 | limits_.max_abs_rpy; | Statement / continuation | Contributes limits_.max_abs_rpy; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | result.gyro_plausible = | Statement / continuation | Contributes result.gyro_plausible = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | result.gyro_norm &lt;= | Statement / continuation | Contributes result.gyro_norm &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | limits_.max_gyro_norm; | Statement / continuation | Contributes limits_.max_gyro_norm; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | result.acceleration_plausible = | Statement / continuation | Contributes result.acceleration_plausible = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | result.acceleration_norm &lt;= | Statement / continuation | Contributes result.acceleration_norm &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | limits_.max_acceleration_norm; | Statement / continuation | Contributes limits_.max_acceleration_norm; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | result.overall_valid = | Statement / continuation | Contributes result.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | sample.valid && | Statement / continuation | Contributes sample.valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | result.rpy_plausible && | Statement / continuation | Contributes result.rpy_plausible && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | result.gyro_plausible && | Statement / continuation | Contributes result.gyro_plausible && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | result.acceleration_plausible; | Statement / continuation | Contributes result.acceleration_plausible; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | if (result.overall_valid) | Branch, loop or handler | Controls the following block with if (result.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | "IMU sample passes development plausibility checks"; | Statement / continuation | Contributes "IMU sample passes development plausibility checks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | "IMU sample failed development plausibility checks"; | Statement / continuation | Contributes "IMU sample failed development plausibility checks"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a19ef51759bd2c"></a>

#### 10.1031 Booster_T2/src/core/keyboard_teleop.cpp

- Package and format — · cpp · mode depends on caller. 27 lines.
- Role keyboard teleop — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/keyboard_teleop.hpp](part_075.md#f-6ace34616bcffc).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/keyboard_teleop.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char*
    6  keyboardTeleopActionToString(
    7      KeyboardTeleopAction action)
    8  {
    9      switch (action)
   10      {
   11          case KeyboardTeleopAction::INVALID:
   12              return "INVALID";
   13  
   14          case KeyboardTeleopAction::MOVE:
   15              return "MOVE";
   16  
   17          case KeyboardTeleopAction::STOP:
   18              return "STOP";
   19  
   20          case KeyboardTeleopAction::QUIT:
   21              return "QUIT";
   22      }
   23  
   24      return "UNKNOWN";
   25  }
   26  
   27  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/keyboard_teleop.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* | Statement / continuation | Contributes const char* to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | keyboardTeleopActionToString( | Call, signature or argument list | Uses keyboardTeleopActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | keyboardTeleopActionToString |
| 7 | KeyboardTeleopAction action) | Statement / continuation | Contributes KeyboardTeleopAction action) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | switch (action) | Branch, loop or handler | Controls the following block with switch (action). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | case KeyboardTeleopAction::INVALID: | Branch, loop or handler | Controls the following block with case KeyboardTeleopAction::INVALID:. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | return "INVALID"; | Control transfer | Executes return "INVALID"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | case KeyboardTeleopAction::MOVE: | Branch, loop or handler | Controls the following block with case KeyboardTeleopAction::MOVE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | return "MOVE"; | Control transfer | Executes return "MOVE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | case KeyboardTeleopAction::STOP: | Branch, loop or handler | Controls the following block with case KeyboardTeleopAction::STOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | return "STOP"; | Control transfer | Executes return "STOP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | case KeyboardTeleopAction::QUIT: | Branch, loop or handler | Controls the following block with case KeyboardTeleopAction::QUIT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | return "QUIT"; | Control transfer | Executes return "QUIT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-65beb10ebcaa1c"></a>

#### 10.1032 Booster_T2/src/core/keyboard_teleop_evaluator.cpp

- Package and format — · cpp · mode depends on caller. 80 lines.
- Role keyboard teleop evaluator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/keyboard_teleop_evaluator.hpp](part_075.md#f-3d7638e3965126).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/keyboard_teleop_evaluator.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  KeyboardTeleopDecision
    6  KeyboardTeleopEvaluator::evaluate(
    7      const KeyboardTeleopEvent& event,
    8      const LocomotionSupervisorContext& context) const
    9  {
   10      KeyboardTeleopDecision decision;
   11  
   12      decision.event = event;
   13      decision.quit_requested =
   14          event.quit_requested;
   15  
   16      if (
   17          event.action ==
   18          KeyboardTeleopAction::INVALID)
   19      {
   20          decision.reason =
   21              "Invalid keyboard input";
   22  
   23          return decision;
   24      }
   25  
   26      /*
   27       * STOP and QUIT intentionally request zero velocity
   28       * without needing motion authorization.
   29       *
   30       * This follows the Section 17 behavior where a stop is
   31       * attempted when movement authorization fails.
   32       */
   33      if (
   34          event.action ==
   35              KeyboardTeleopAction::STOP ||
   36          event.action ==
   37              KeyboardTeleopAction::QUIT)
   38      {
   39          decision.stop_required = true;
   40  
   41          decision.reason =
   42              event.reason;
   43  
   44          return decision;
   45      }
   46  
   47      LocomotionSupervisor supervisor;
   48  
   49      decision.supervisor_evaluated =
   50          true;
   51  
   52      decision.supervisor_decision =
   53          supervisor.evaluate(
   54              event.command,
   55              context);
   56  
   57      decision.motion_authorized =
   58          decision.supervisor_decision.authorized;
   59  
   60      if (!decision.motion_authorized)
   61      {
   62          /*
   63           * A rejected motion request must resolve toward zero,
   64           * never toward an alternative motion command.
   65           */
   66          decision.stop_required = true;
   67  
   68          decision.reason =
   69              decision.supervisor_decision.reason;
   70  
   71          return decision;
   72      }
   73  
   74      decision.reason =
   75          "Keyboard motion authorized";
   76  
   77      return decision;
   78  }
   79  
   80  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/keyboard_teleop_evaluator.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_evaluator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | KeyboardTeleopDecision | Statement / continuation | Contributes KeyboardTeleopDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | KeyboardTeleopEvaluator::evaluate( | Call, signature or argument list | Uses KeyboardTeleopEvaluator::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | KeyboardTeleopEvaluator::evaluate |
| 7 | const KeyboardTeleopEvent& event, | Statement / continuation | Contributes const KeyboardTeleopEvent& event, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | const LocomotionSupervisorContext& context) const | Statement / continuation | Contributes const LocomotionSupervisorContext& context) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | KeyboardTeleopDecision decision; | Statement / continuation | Contributes KeyboardTeleopDecision decision; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | decision.event = event; | Assignment / declaration | Sets or initializes state with decision.event = event;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | decision.quit_requested = | Statement / continuation | Contributes decision.quit_requested = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | event.quit_requested; | Statement / continuation | Contributes event.quit_requested; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | event.action == | Statement / continuation | Contributes event.action == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | KeyboardTeleopAction::INVALID) | Statement / continuation | Contributes KeyboardTeleopAction::INVALID) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | "Invalid keyboard input"; | Statement / continuation | Contributes "Invalid keyboard input"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | return decision; | Control transfer | Executes return decision; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | * STOP and QUIT intentionally request zero velocity | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * without needing motion authorization. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | * This follows the Section 17 behavior where a stop is | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | * attempted when movement authorization fails. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | event.action == | Statement / continuation | Contributes event.action == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | KeyboardTeleopAction::STOP \|\| | Statement / continuation | Contributes KeyboardTeleopAction::STOP \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | event.action == | Statement / continuation | Contributes event.action == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | KeyboardTeleopAction::QUIT) | Statement / continuation | Contributes KeyboardTeleopAction::QUIT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | decision.stop_required = true; | Assignment / declaration | Sets or initializes state with decision.stop_required = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | event.reason; | Statement / continuation | Contributes event.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | return decision; | Control transfer | Executes return decision; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | LocomotionSupervisor supervisor; | Statement / continuation | Contributes LocomotionSupervisor supervisor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | decision.supervisor_evaluated = | Statement / continuation | Contributes decision.supervisor_evaluated = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | true; | Statement / continuation | Contributes true; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | decision.supervisor_decision = | Statement / continuation | Contributes decision.supervisor_decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | supervisor.evaluate( | Call, signature or argument list | Uses supervisor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | supervisor.evaluate |
| 54 | event.command, | Statement / continuation | Contributes event.command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | decision.motion_authorized = | Statement / continuation | Contributes decision.motion_authorized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | decision.supervisor_decision.authorized; | Statement / continuation | Contributes decision.supervisor_decision.authorized; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | if (!decision.motion_authorized) | Branch, loop or handler | Controls the following block with if (!decision.motion_authorized). | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | * A rejected motion request must resolve toward zero, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | * never toward an alternative motion command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | decision.stop_required = true; | Assignment / declaration | Sets or initializes state with decision.stop_required = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | decision.supervisor_decision.reason; | Statement / continuation | Contributes decision.supervisor_decision.reason; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | return decision; | Control transfer | Executes return decision; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | decision.reason = | Statement / continuation | Contributes decision.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | "Keyboard motion authorized"; | Statement / continuation | Contributes "Keyboard motion authorized"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | return decision; | Control transfer | Executes return decision; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-35534cf30a3c25"></a>

#### 10.1033 Booster_T2/src/core/keyboard_teleop_formatter.cpp

- Package and format — · cpp · mode depends on caller. 144 lines.
- Role keyboard teleop formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/keyboard_teleop_formatter.hpp](part_075.md#f-b450c234b6580c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/keyboard_teleop_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  KeyboardTeleopFormatter::toText(
   10      const KeyboardTeleopDecision& d) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << "action="
   16          << keyboardTeleopActionToString(
   17                 d.event.action)
   18          << "\n"
   19  
   20          << "key_code="
   21          << static_cast<int>(
   22                 static_cast<unsigned char>(
   23                     d.event.key))
   24          << "\n"
   25  
   26          << "vx_mps="
   27          << std::fixed
   28          << std::setprecision(4)
   29          << d.event.command.vx_mps
   30          << "\n"
   31  
   32          << "vy_mps="
   33          << d.event.command.vy_mps
   34          << "\n"
   35  
   36          << "vyaw_rad_s="
   37          << d.event.command.vyaw_rad_s
   38          << "\n"
   39  
   40          << "duration_ms="
   41          << d.event.command.duration_ms
   42          << "\n"
   43  
   44          << "supervisor_evaluated="
   45          << (
   46              d.supervisor_evaluated
   47                  ? "true"
   48                  : "false")
   49          << "\n"
   50  
   51          << "motion_authorized="
   52          << (
   53              d.motion_authorized
   54                  ? "true"
   55                  : "false")
   56          << "\n"
   57  
   58          << "stop_required="
   59          << (
   60              d.stop_required
   61                  ? "true"
   62                  : "false")
   63          << "\n"
   64  
   65          << "quit_requested="
   66          << (
   67              d.quit_requested
   68                  ? "true"
   69                  : "false")
   70          << "\n"
   71  
   72          << "reason="
   73          << d.reason
   74          << "\n";
   75  
   76      return out.str();
   77  }
   78  
   79  std::string
   80  KeyboardTeleopFormatter::toJson(
   81      const KeyboardTeleopDecision& d) const
   82  {
   83      std::ostringstream out;
   84  
   85      out
   86          << "{"
   87  
   88          << "\"action\":\""
   89          << keyboardTeleopActionToString(
   90                 d.event.action)
   91          << "\","
   92  
   93          << "\"key_code\":"
   94          << static_cast<int>(
   95                 static_cast<unsigned char>(
   96                     d.event.key))
   97          << ","
   98  
   99          << "\"command\":{"
  100          << "\"vx\":"
  101          << d.event.command.vx_mps
  102          << ","
  103          << "\"vy\":"
  104          << d.event.command.vy_mps
  105          << ","
  106          << "\"vyaw\":"
  107          << d.event.command.vyaw_rad_s
  108          << ","
  109          << "\"duration_ms\":"
  110          << d.event.command.duration_ms
  111          << "},"
  112  
  113          << "\"supervisor_evaluated\":"
  114          << (
  115              d.supervisor_evaluated
  116                  ? "true"
  117                  : "false")
  118          << ","
  119  
  120          << "\"motion_authorized\":"
  121          << (
  122              d.motion_authorized
  123                  ? "true"
  124                  : "false")
  125          << ","
  126  
  127          << "\"stop_required\":"
  128          << (
  129              d.stop_required
  130                  ? "true"
  131                  : "false")
  132          << ","
  133  
  134          << "\"quit_requested\":"
  135          << (
  136              d.quit_requested
  137                  ? "true"
  138                  : "false")
  139          << "}";
  140  
  141      return out.str();
  142  }
  143  
  144  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/keyboard_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | KeyboardTeleopFormatter::toText( | Call, signature or argument list | Uses KeyboardTeleopFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | KeyboardTeleopFormatter::toText |
| 10 | const KeyboardTeleopDecision& d) const | Statement / continuation | Contributes const KeyboardTeleopDecision& d) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; "action=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "action=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | &lt;&lt; keyboardTeleopActionToString( | Call, signature or argument list | Uses keyboardTeleopActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | keyboardTeleopActionToString |
| 17 | d.event.action) | Statement / continuation | Contributes d.event.action) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | &lt;&lt; "key_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "key_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 22 | static_cast&lt;unsigned char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 23 | d.event.key)) | Statement / continuation | Contributes d.event.key)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "vx_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vx_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 29 | &lt;&lt; d.event.command.vx_mps | JSX or markup | Contributes &lt;&lt; d.event.command.vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | &lt;&lt; "vy_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vy_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;&lt; d.event.command.vy_mps | JSX or markup | Contributes &lt;&lt; d.event.command.vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | &lt;&lt; "vyaw_rad_s=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vyaw_rad_s=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; d.event.command.vyaw_rad_s | JSX or markup | Contributes &lt;&lt; d.event.command.vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | &lt;&lt; "duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | &lt;&lt; d.event.command.duration_ms | JSX or markup | Contributes &lt;&lt; d.event.command.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | &lt;&lt; "supervisor_evaluated=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "supervisor_evaluated=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | d.supervisor_evaluated | Statement / continuation | Contributes d.supervisor_evaluated to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | &lt;&lt; "motion_authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | d.motion_authorized | Statement / continuation | Contributes d.motion_authorized to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | &lt;&lt; "stop_required=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_required=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | d.stop_required | Statement / continuation | Contributes d.stop_required to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | &lt;&lt; "quit_requested=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "quit_requested=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | d.quit_requested | Statement / continuation | Contributes d.quit_requested to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | &lt;&lt; "reason=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reason=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; d.reason | JSX or markup | Contributes &lt;&lt; d.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | KeyboardTeleopFormatter::toJson( | Call, signature or argument list | Uses KeyboardTeleopFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | KeyboardTeleopFormatter::toJson |
| 81 | const KeyboardTeleopDecision& d) const | Statement / continuation | Contributes const KeyboardTeleopDecision& d) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | &lt;&lt; "\\"action\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"action\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; keyboardTeleopActionToString( | Call, signature or argument list | Uses keyboardTeleopActionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | keyboardTeleopActionToString |
| 90 | d.event.action) | Statement / continuation | Contributes d.event.action) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | &lt;&lt; "\\"key_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"key_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 95 | static_cast&lt;unsigned char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 96 | d.event.key)) | Statement / continuation | Contributes d.event.key)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | &lt;&lt; "\\"command\\":{" | JSX or markup | Contributes &lt;&lt; "\\"command\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; "\\"vx\\":" | JSX or markup | Contributes &lt;&lt; "\\"vx\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;&lt; d.event.command.vx_mps | JSX or markup | Contributes &lt;&lt; d.event.command.vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "\\"vy\\":" | JSX or markup | Contributes &lt;&lt; "\\"vy\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; d.event.command.vy_mps | JSX or markup | Contributes &lt;&lt; d.event.command.vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; "\\"vyaw\\":" | JSX or markup | Contributes &lt;&lt; "\\"vyaw\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; d.event.command.vyaw_rad_s | JSX or markup | Contributes &lt;&lt; d.event.command.vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; "\\"duration_ms\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ms\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; d.event.command.duration_ms | JSX or markup | Contributes &lt;&lt; d.event.command.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | &lt;&lt; "\\"supervisor_evaluated\\":" | JSX or markup | Contributes &lt;&lt; "\\"supervisor_evaluated\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | d.supervisor_evaluated | Statement / continuation | Contributes d.supervisor_evaluated to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | &lt;&lt; "\\"motion_authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"motion_authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | d.motion_authorized | Statement / continuation | Contributes d.motion_authorized to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | &lt;&lt; "\\"stop_required\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_required\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 | d.stop_required | Statement / continuation | Contributes d.stop_required to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | &lt;&lt; "\\"quit_requested\\":" | JSX or markup | Contributes &lt;&lt; "\\"quit_requested\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | d.quit_requested | Statement / continuation | Contributes d.quit_requested to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | ? "true" | Statement / continuation | Contributes ? "true" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | : "false") | Statement / continuation | Contributes : "false") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 142 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-93cc59599c0f6c"></a>

#### 10.1034 Booster_T2/src/core/keyboard_teleop_mapper.cpp

- Package and format — · cpp · mode depends on caller. 177 lines.
- Role keyboard teleop mapper — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/keyboard_teleop_mapper.hpp](part_075.md#f-a66c543dcdb0e4).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/keyboard_teleop_mapper.hpp"
    2  
    3  #include <cctype>
    4  
    5  namespace booster_t2 {
    6  
    7  KeyboardTeleopMapper::KeyboardTeleopMapper(
    8      KeyboardTeleopConfig config)
    9      : config_(config)
   10  {
   11  }
   12  
   13  const KeyboardTeleopConfig&
   14  KeyboardTeleopMapper::config() const
   15  {
   16      return config_;
   17  }
   18  
   19  KeyboardTeleopEvent
   20  KeyboardTeleopMapper::map(
   21      char key) const
   22  {
   23      KeyboardTeleopEvent event;
   24  
   25      event.key = key;
   26  
   27      event.command.duration_ms =
   28          config_.command_duration_ms;
   29  
   30      if (key == 27)
   31      {
   32          event.action =
   33              KeyboardTeleopAction::QUIT;
   34  
   35          event.stop_requested = true;
   36          event.quit_requested = true;
   37  
   38          event.reason =
   39              "ESC requested teleop shutdown";
   40  
   41          return event;
   42      }
   43  
   44      if (key == ' ')
   45      {
   46          event.action =
   47              KeyboardTeleopAction::STOP;
   48  
   49          event.stop_requested = true;
   50  
   51          event.reason =
   52              "SPACE requested zero velocity";
   53  
   54          return event;
   55      }
   56  
   57      const char normalized =
   58          static_cast<char>(
   59              std::tolower(
   60                  static_cast<unsigned char>(key)));
   61  
   62      switch (normalized)
   63      {
   64          case 'w':
   65          {
   66              event.action =
   67                  KeyboardTeleopAction::MOVE;
   68  
   69              event.command.vx_mps =
   70                  config_.forward_speed_mps;
   71  
   72              event.reason =
   73                  "Forward";
   74  
   75              break;
   76          }
   77  
   78          case 's':
   79          {
   80              event.action =
   81                  KeyboardTeleopAction::MOVE;
   82  
   83              event.command.vx_mps =
   84                  -config_.forward_speed_mps;
   85  
   86              event.reason =
   87                  "Backward";
   88  
   89              break;
   90          }
   91  
   92          case 'a':
   93          {
   94              event.action =
   95                  KeyboardTeleopAction::MOVE;
   96  
   97              event.command.vy_mps =
   98                  config_.lateral_speed_mps;
   99  
  100              event.reason =
  101                  "Left";
  102  
  103              break;
  104          }
  105  
  106          case 'd':
  107          {
  108              event.action =
  109                  KeyboardTeleopAction::MOVE;
  110  
  111              event.command.vy_mps =
  112                  -config_.lateral_speed_mps;
  113  
  114              event.reason =
  115                  "Right";
  116  
  117              break;
  118          }
  119  
  120          case 'q':
  121          {
  122              event.action =
  123                  KeyboardTeleopAction::MOVE;
  124  
  125              event.command.vyaw_rad_s =
  126                  config_.yaw_rate_rad_s;
  127  
  128              event.reason =
  129                  "Yaw left / positive yaw";
  130  
  131              break;
  132          }
  133  
  134          case 'e':
  135          {
  136              event.action =
  137                  KeyboardTeleopAction::MOVE;
  138  
  139              event.command.vyaw_rad_s =
  140                  -config_.yaw_rate_rad_s;
  141  
  142              event.reason =
  143                  "Yaw right / negative yaw";
  144  
  145              break;
  146          }
  147  
  148          case 'x':
  149          {
  150              event.action =
  151                  KeyboardTeleopAction::QUIT;
  152  
  153              event.stop_requested = true;
  154              event.quit_requested = true;
  155  
  156              event.reason =
  157                  "X requested teleop shutdown";
  158  
  159              break;
  160          }
  161  
  162          default:
  163          {
  164              event.action =
  165                  KeyboardTeleopAction::INVALID;
  166  
  167              event.reason =
  168                  "Unmapped keyboard input";
  169  
  170              break;
  171          }
  172      }
  173  
  174      return event;
  175  }
  176  
  177  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/keyboard_teleop_mapper.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_mapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cctype&gt; | Preprocessor directive | Applies #include &lt;cctype&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | KeyboardTeleopMapper::KeyboardTeleopMapper( | Call, signature or argument list | Uses KeyboardTeleopMapper::KeyboardTeleopMapper in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | KeyboardTeleopMapper::KeyboardTeleopMapper |
| 8 | KeyboardTeleopConfig config) | Statement / continuation | Contributes KeyboardTeleopConfig config) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | : config_(config) | Call, signature or argument list | Uses config_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | config_ |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const KeyboardTeleopConfig& | Statement / continuation | Contributes const KeyboardTeleopConfig& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | KeyboardTeleopMapper::config() const | Call, signature or argument list | Uses KeyboardTeleopMapper::config in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | KeyboardTeleopMapper::config |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | return config_; | Control transfer | Executes return config_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | KeyboardTeleopEvent | Statement / continuation | Contributes KeyboardTeleopEvent to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | KeyboardTeleopMapper::map( | Call, signature or argument list | Uses KeyboardTeleopMapper::map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | KeyboardTeleopMapper::map |
| 21 | char key) const | Statement / continuation | Contributes char key) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | KeyboardTeleopEvent event; | Statement / continuation | Contributes KeyboardTeleopEvent event; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | event.key = key; | Assignment / declaration | Sets or initializes state with event.key = key;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | event.command.duration_ms = | Statement / continuation | Contributes event.command.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | config_.command_duration_ms; | Statement / continuation | Contributes config_.command_duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | if (key == 27) | Branch, loop or handler | Controls the following block with if (key == 27). | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | KeyboardTeleopAction::QUIT; | Statement / continuation | Contributes KeyboardTeleopAction::QUIT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | event.stop_requested = true; | Assignment / declaration | Sets or initializes state with event.stop_requested = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | event.quit_requested = true; | Assignment / declaration | Sets or initializes state with event.quit_requested = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "ESC requested teleop shutdown"; | Statement / continuation | Contributes "ESC requested teleop shutdown"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | return event; | Control transfer | Executes return event; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | if (key == ' ') | Branch, loop or handler | Controls the following block with if (key == ' '). | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | KeyboardTeleopAction::STOP; | Statement / continuation | Contributes KeyboardTeleopAction::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | event.stop_requested = true; | Assignment / declaration | Sets or initializes state with event.stop_requested = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "SPACE requested zero velocity"; | Statement / continuation | Contributes "SPACE requested zero velocity"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return event; | Control transfer | Executes return event; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | const char normalized = | Statement / continuation | Contributes const char normalized = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | static_cast&lt;char&gt;( | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 59 | std::tolower( | Call, signature or argument list | Uses std::tolower in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::tolower |
| 60 | static_cast&lt;unsigned char&gt;(key))); | Call, signature or argument list | Uses char&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | char&gt; |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | switch (normalized) | Branch, loop or handler | Controls the following block with switch (normalized). | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | case 'w': | Branch, loop or handler | Controls the following block with case 'w':. | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | KeyboardTeleopAction::MOVE; | Statement / continuation | Contributes KeyboardTeleopAction::MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | event.command.vx_mps = | Statement / continuation | Contributes event.command.vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | config_.forward_speed_mps; | Statement / continuation | Contributes config_.forward_speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | "Forward"; | Statement / continuation | Contributes "Forward"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | case 's': | Branch, loop or handler | Controls the following block with case 's':. | Can change which calls and state updates execute. | Enclosing implementation |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | KeyboardTeleopAction::MOVE; | Statement / continuation | Contributes KeyboardTeleopAction::MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | event.command.vx_mps = | Statement / continuation | Contributes event.command.vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | -config_.forward_speed_mps; | Statement / continuation | Contributes -config_.forward_speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | "Backward"; | Statement / continuation | Contributes "Backward"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | case 'a': | Branch, loop or handler | Controls the following block with case 'a':. | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | KeyboardTeleopAction::MOVE; | Statement / continuation | Contributes KeyboardTeleopAction::MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | event.command.vy_mps = | Statement / continuation | Contributes event.command.vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | config_.lateral_speed_mps; | Statement / continuation | Contributes config_.lateral_speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | "Left"; | Statement / continuation | Contributes "Left"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | case 'd': | Branch, loop or handler | Controls the following block with case 'd':. | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | KeyboardTeleopAction::MOVE; | Statement / continuation | Contributes KeyboardTeleopAction::MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | event.command.vy_mps = | Statement / continuation | Contributes event.command.vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | -config_.lateral_speed_mps; | Statement / continuation | Contributes -config_.lateral_speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | "Right"; | Statement / continuation | Contributes "Right"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | case 'q': | Branch, loop or handler | Controls the following block with case 'q':. | Can change which calls and state updates execute. | Enclosing implementation |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | KeyboardTeleopAction::MOVE; | Statement / continuation | Contributes KeyboardTeleopAction::MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | event.command.vyaw_rad_s = | Statement / continuation | Contributes event.command.vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | config_.yaw_rate_rad_s; | Statement / continuation | Contributes config_.yaw_rate_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | "Yaw left / positive yaw"; | Statement / continuation | Contributes "Yaw left / positive yaw"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | case 'e': | Branch, loop or handler | Controls the following block with case 'e':. | Can change which calls and state updates execute. | Enclosing implementation |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | KeyboardTeleopAction::MOVE; | Statement / continuation | Contributes KeyboardTeleopAction::MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | event.command.vyaw_rad_s = | Statement / continuation | Contributes event.command.vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | -config_.yaw_rate_rad_s; | Statement / continuation | Contributes -config_.yaw_rate_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | "Yaw right / negative yaw"; | Statement / continuation | Contributes "Yaw right / negative yaw"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | case 'x': | Branch, loop or handler | Controls the following block with case 'x':. | Can change which calls and state updates execute. | Enclosing implementation |
| 149 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | KeyboardTeleopAction::QUIT; | Statement / continuation | Contributes KeyboardTeleopAction::QUIT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | event.stop_requested = true; | Assignment / declaration | Sets or initializes state with event.stop_requested = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 154 | event.quit_requested = true; | Assignment / declaration | Sets or initializes state with event.quit_requested = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | "X requested teleop shutdown"; | Statement / continuation | Contributes "X requested teleop shutdown"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 160 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | event.action = | Statement / continuation | Contributes event.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | KeyboardTeleopAction::INVALID; | Statement / continuation | Contributes KeyboardTeleopAction::INVALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | event.reason = | Statement / continuation | Contributes event.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | "Unmapped keyboard input"; | Statement / continuation | Contributes "Unmapped keyboard input"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | return event; | Control transfer | Executes return event; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 175 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4afb63db42bef2"></a>

#### 10.1035 Booster_T2/src/core/lateral_motion.cpp

- Package and format — · cpp · mode depends on caller. 53 lines.
- Role lateral motion — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion.hpp](part_075.md#f-ce4c88dd90eb1e).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/lateral_motion.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* lateralDirectionToString(
    6      LateralDirection direction)
    7  {
    8      switch (direction)
    9      {
   10          case LateralDirection::STOP:
   11              return "STOP";
   12  
   13          case LateralDirection::LEFT:
   14              return "LEFT";
   15  
   16          case LateralDirection::RIGHT:
   17              return "RIGHT";
   18      }
   19  
   20      return "UNKNOWN";
   21  }
   22  
   23  const char* lateralMotionStatusToString(
   24      LateralMotionStatus status)
   25  {
   26      switch (status)
   27      {
   28          case LateralMotionStatus::UNKNOWN:
   29              return "UNKNOWN";
   30  
   31          case LateralMotionStatus::BLOCKED:
   32              return "BLOCKED";
   33  
   34          case LateralMotionStatus::SUCCESS:
   35              return "SUCCESS";
   36  
   37          case LateralMotionStatus::INVALID_REQUEST:
   38              return "INVALID_REQUEST";
   39  
   40          case LateralMotionStatus::SERVICE_UNAVAILABLE:
   41              return "SERVICE_UNAVAILABLE";
   42  
   43          case LateralMotionStatus::RPC_ERROR:
   44              return "RPC_ERROR";
   45  
   46          case LateralMotionStatus::HARDWARE_UNAVAILABLE:
   47              return "HARDWARE_UNAVAILABLE";
   48      }
   49  
   50      return "UNKNOWN";
   51  }
   52  
   53  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/lateral_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* lateralDirectionToString( | Call, signature or argument list | Uses lateralDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lateralDirectionToString |
| 6 | LateralDirection direction) | Statement / continuation | Contributes LateralDirection direction) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (direction) | Branch, loop or handler | Controls the following block with switch (direction). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case LateralDirection::STOP: | Branch, loop or handler | Controls the following block with case LateralDirection::STOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "STOP"; | Control transfer | Executes return "STOP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case LateralDirection::LEFT: | Branch, loop or handler | Controls the following block with case LateralDirection::LEFT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "LEFT"; | Control transfer | Executes return "LEFT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case LateralDirection::RIGHT: | Branch, loop or handler | Controls the following block with case LateralDirection::RIGHT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "RIGHT"; | Control transfer | Executes return "RIGHT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const char* lateralMotionStatusToString( | Call, signature or argument list | Uses lateralMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lateralMotionStatusToString |
| 24 | LateralMotionStatus status) | Statement / continuation | Contributes LateralMotionStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | case LateralMotionStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case LateralMotionStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | case LateralMotionStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case LateralMotionStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | case LateralMotionStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case LateralMotionStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case LateralMotionStatus::INVALID_REQUEST: | Branch, loop or handler | Controls the following block with case LateralMotionStatus::INVALID_REQUEST:. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | return "INVALID_REQUEST"; | Control transfer | Executes return "INVALID_REQUEST"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | case LateralMotionStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case LateralMotionStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | case LateralMotionStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case LateralMotionStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | case LateralMotionStatus::HARDWARE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case LateralMotionStatus::HARDWARE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | return "HARDWARE_UNAVAILABLE"; | Control transfer | Executes return "HARDWARE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c3ee4d7d1f03ab"></a>

#### 10.1036 Booster_T2/src/core/lateral_motion_formatter.cpp

- Package and format — · cpp · mode depends on caller. 138 lines.
- Role lateral motion formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_formatter.hpp](part_075.md#f-dc9101169615fb).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/lateral_motion_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  LateralMotionFormatter::toText(
   10      const LateralMotionResult& r) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << std::fixed
   16          << std::setprecision(4)
   17  
   18          << "direction="
   19          << lateralDirectionToString(r.direction)
   20          << "\n"
   21  
   22          << "status="
   23          << lateralMotionStatusToString(r.status)
   24          << "\n"
   25  
   26          << "command_authorized="
   27          << (r.command_authorized ? "true" : "false")
   28          << "\n"
   29  
   30          << "command_sent="
   31          << (r.command_sent ? "true" : "false")
   32          << "\n"
   33  
   34          << "stop_sent="
   35          << (r.stop_sent ? "true" : "false")
   36          << "\n"
   37  
   38          << "requested_speed_mps="
   39          << r.requested_speed_mps
   40          << "\n"
   41  
   42          << "commanded_vy_mps="
   43          << r.commanded_vy_mps
   44          << "\n"
   45  
   46          << "duration_ms="
   47          << r.duration_ms
   48          << "\n"
   49  
   50          << "walking_mode_rpc_code="
   51          << r.walking_mode_rpc_code
   52          << "\n"
   53  
   54          << "move_rpc_code="
   55          << r.move_rpc_code
   56          << "\n"
   57  
   58          << "stop_rpc_code="
   59          << r.stop_rpc_code
   60          << "\n"
   61  
   62          << "backend="
   63          << r.backend
   64          << "\n"
   65  
   66          << "message="
   67          << r.message
   68          << "\n";
   69  
   70      return out.str();
   71  }
   72  
   73  std::string
   74  LateralMotionFormatter::toJson(
   75      const LateralMotionResult& r) const
   76  {
   77      std::ostringstream out;
   78  
   79      out
   80          << std::fixed
   81          << std::setprecision(6)
   82  
   83          << "{"
   84  
   85          << "\"direction\":\""
   86          << lateralDirectionToString(r.direction)
   87          << "\","
   88  
   89          << "\"status\":\""
   90          << lateralMotionStatusToString(r.status)
   91          << "\","
   92  
   93          << "\"command_authorized\":"
   94          << (r.command_authorized ? "true" : "false")
   95          << ","
   96  
   97          << "\"command_sent\":"
   98          << (r.command_sent ? "true" : "false")
   99          << ","
  100  
  101          << "\"stop_sent\":"
  102          << (r.stop_sent ? "true" : "false")
  103          << ","
  104  
  105          << "\"requested_speed_mps\":"
  106          << r.requested_speed_mps
  107          << ","
  108  
  109          << "\"commanded_vy_mps\":"
  110          << r.commanded_vy_mps
  111          << ","
  112  
  113          << "\"duration_ms\":"
  114          << r.duration_ms
  115          << ","
  116  
  117          << "\"walking_mode_rpc_code\":"
  118          << r.walking_mode_rpc_code
  119          << ","
  120  
  121          << "\"move_rpc_code\":"
  122          << r.move_rpc_code
  123          << ","
  124  
  125          << "\"stop_rpc_code\":"
  126          << r.stop_rpc_code
  127          << ","
  128  
  129          << "\"backend\":\""
  130          << r.backend
  131          << "\""
  132  
  133          << "}";
  134  
  135      return out.str();
  136  }
  137  
  138  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/lateral_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | LateralMotionFormatter::toText( | Call, signature or argument list | Uses LateralMotionFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionFormatter::toText |
| 10 | const LateralMotionResult& r) const | Statement / continuation | Contributes const LateralMotionResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "direction=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "direction=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; lateralDirectionToString(r.direction) | Call, signature or argument list | Uses lateralDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lateralDirectionToString |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; lateralMotionStatusToString(r.status) | Call, signature or argument list | Uses lateralMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lateralMotionStatusToString |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "command_authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "command_sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "stop_sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; (r.stop_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.stop_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "requested_speed_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "requested_speed_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; r.requested_speed_mps | JSX or markup | Contributes &lt;&lt; r.requested_speed_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;&lt; "commanded_vy_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commanded_vy_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; r.commanded_vy_mps | JSX or markup | Contributes &lt;&lt; r.commanded_vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | &lt;&lt; "duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; r.duration_ms | JSX or markup | Contributes &lt;&lt; r.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;&lt; "walking_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "walking_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; r.walking_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.walking_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | &lt;&lt; "move_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "move_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | &lt;&lt; r.move_rpc_code | JSX or markup | Contributes &lt;&lt; r.move_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | &lt;&lt; "stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;&lt; r.stop_rpc_code | JSX or markup | Contributes &lt;&lt; r.stop_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | &lt;&lt; r.message | JSX or markup | Contributes &lt;&lt; r.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | LateralMotionFormatter::toJson( | Call, signature or argument list | Uses LateralMotionFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionFormatter::toJson |
| 75 | const LateralMotionResult& r) const | Statement / continuation | Contributes const LateralMotionResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | &lt;&lt; "\\"direction\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"direction\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; lateralDirectionToString(r.direction) | Call, signature or argument list | Uses lateralDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lateralDirectionToString |
| 87 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; lateralMotionStatusToString(r.status) | Call, signature or argument list | Uses lateralMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lateralMotionStatusToString |
| 91 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | &lt;&lt; "\\"command_authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | &lt;&lt; "\\"command_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | &lt;&lt; "\\"stop_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; (r.stop_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.stop_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | &lt;&lt; "\\"requested_speed_mps\\":" | JSX or markup | Contributes &lt;&lt; "\\"requested_speed_mps\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; r.requested_speed_mps | JSX or markup | Contributes &lt;&lt; r.requested_speed_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | &lt;&lt; "\\"commanded_vy_mps\\":" | JSX or markup | Contributes &lt;&lt; "\\"commanded_vy_mps\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; r.commanded_vy_mps | JSX or markup | Contributes &lt;&lt; r.commanded_vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | &lt;&lt; "\\"duration_ms\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ms\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; r.duration_ms | JSX or markup | Contributes &lt;&lt; r.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | &lt;&lt; "\\"walking_mode_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"walking_mode_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; r.walking_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.walking_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | &lt;&lt; "\\"move_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"move_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; r.move_rpc_code | JSX or markup | Contributes &lt;&lt; r.move_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | &lt;&lt; "\\"stop_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; r.stop_rpc_code | JSX or markup | Contributes &lt;&lt; r.stop_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | &lt;&lt; "\\"backend\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-1806c667134d32"></a>

#### 10.1037 Booster_T2/src/core/lateral_motion_gate.cpp

- Package and format — · cpp · mode depends on caller. 34 lines.
- Role lateral motion gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_gate.hpp](part_075.md#f-a8456b10977b97).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/lateral_motion_gate.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool LateralMotionGate::authorized(
    6      const LateralMotionRequest& request) const
    7  {
    8      if (
    9          request.direction ==
   10          LateralDirection::STOP)
   11      {
   12          return
   13              request.enable_hardware &&
   14              request.enable_commands &&
   15              request.explicit_execute;
   16      }
   17  
   18      if (request.speed_mps <= 0.0F)
   19      {
   20          return false;
   21      }
   22  
   23      if (request.duration_ms == 0)
   24      {
   25          return false;
   26      }
   27  
   28      return
   29          request.enable_hardware &&
   30          request.enable_commands &&
   31          request.explicit_execute;
   32  }
   33  
   34  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/lateral_motion_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool LateralMotionGate::authorized( | Call, signature or argument list | Uses LateralMotionGate::authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionGate::authorized |
| 6 | const LateralMotionRequest& request) const | Statement / continuation | Contributes const LateralMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | LateralDirection::STOP) | Statement / continuation | Contributes LateralDirection::STOP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | request.enable_hardware && | Statement / continuation | Contributes request.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | request.enable_commands && | Statement / continuation | Contributes request.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request.explicit_execute; | Statement / continuation | Contributes request.explicit_execute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | if (request.speed_mps &lt;= 0.0F) | Branch, loop or handler | Controls the following block with if (request.speed_mps &lt;= 0.0F). | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | if (request.duration_ms == 0) | Branch, loop or handler | Controls the following block with if (request.duration_ms == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | request.enable_hardware && | Statement / continuation | Contributes request.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | request.enable_commands && | Statement / continuation | Contributes request.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | request.explicit_execute; | Statement / continuation | Contributes request.explicit_execute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4d22b64d13a67c"></a>

#### 10.1038 Booster_T2/src/core/lateral_motion_service.cpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role lateral motion service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_service.hpp](part_075.md#f-9c4bf6a7f34ffb), [Booster_T2/include/booster_t2/mock_lateral_motion_controller.hpp](part_075.md#f-ce32e6818ccace).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/lateral_motion_service.hpp"
    2  
    3  #include "booster_t2/mock_lateral_motion_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  LateralMotionResult
    8  LateralMotionService::executeMock(
    9      const LateralMotionRequest& request) const
   10  {
   11      MockLateralMotionController controller;
   12  
   13      return controller.execute(request);
   14  }
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/lateral_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_lateral_motion_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_lateral_motion_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | LateralMotionResult | Statement / continuation | Contributes LateralMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | LateralMotionService::executeMock( | Call, signature or argument list | Uses LateralMotionService::executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionService::executeMock |
| 9 | const LateralMotionRequest& request) const | Statement / continuation | Contributes const LateralMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | MockLateralMotionController controller; | Statement / continuation | Contributes MockLateralMotionController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-27f51611380b18"></a>

#### 10.1039 Booster_T2/src/core/lateral_motion_store.cpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role lateral motion store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_store.hpp](part_075.md#f-454ad640adb7aa).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/lateral_motion_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void LateralMotionStore::update(
    6      const LateralMotionResult& result)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      result_ = result;
   11  }
   12  
   13  LateralMotionResult
   14  LateralMotionStore::snapshot() const
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      return result_;
   19  }
   20  
   21  void LateralMotionStore::clear()
   22  {
   23      std::lock_guard<std::mutex> lock(mutex_);
   24  
   25      result_ = LateralMotionResult{};
   26  }
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/lateral_motion_store.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void LateralMotionStore::update( | Call, signature or argument list | Uses LateralMotionStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionStore::update |
| 6 | const LateralMotionResult& result) | Statement / continuation | Contributes const LateralMotionResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | LateralMotionResult | Statement / continuation | Contributes LateralMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | LateralMotionStore::snapshot() const | Call, signature or argument list | Uses LateralMotionStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionStore::snapshot |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | void LateralMotionStore::clear() | Call, signature or argument list | Uses LateralMotionStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionStore::clear |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | result_ = LateralMotionResult{}; | Assignment / declaration | Sets or initializes state with result_ = LateralMotionResult{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-0796c6529c1b4f"></a>

#### 10.1040 Booster_T2/src/core/lateral_motion_validator.cpp

- Package and format — · cpp · mode depends on caller. 64 lines.
- Role lateral motion validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_validator.hpp](part_075.md#f-51cee108aba957).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/lateral_motion_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  LateralMotionValidator::
    8  LateralMotionValidator(
    9      const LateralMotionValidationLimits& limits)
   10      : limits_(limits)
   11  {
   12  }
   13  
   14  LateralMotionValidationResult
   15  LateralMotionValidator::validate(
   16      const LateralMotionRequest& request) const
   17  {
   18      LateralMotionValidationResult result;
   19  
   20      result.direction_valid =
   21          request.direction ==
   22              LateralDirection::LEFT ||
   23          request.direction ==
   24              LateralDirection::RIGHT ||
   25          request.direction ==
   26              LateralDirection::STOP;
   27  
   28      if (
   29          request.direction ==
   30          LateralDirection::STOP)
   31      {
   32          result.speed_valid =
   33              request.speed_mps == 0.0F;
   34  
   35          result.duration_valid = true;
   36      }
   37      else
   38      {
   39          result.speed_valid =
   40              std::isfinite(request.speed_mps) &&
   41              request.speed_mps > 0.0F &&
   42              request.speed_mps <=
   43                  limits_.max_test_speed_mps;
   44  
   45          result.duration_valid =
   46              request.duration_ms > 0 &&
   47              request.duration_ms <=
   48                  limits_.max_test_duration_ms;
   49      }
   50  
   51      result.overall_valid =
   52          result.direction_valid &&
   53          result.speed_valid &&
   54          result.duration_valid;
   55  
   56      result.message =
   57          result.overall_valid
   58              ? "Lateral motion request valid"
   59              : "Lateral motion request rejected";
   60  
   61      return result;
   62  }
   63  
   64  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/lateral_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | LateralMotionValidator:: | Statement / continuation | Contributes LateralMotionValidator:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | LateralMotionValidator( | Call, signature or argument list | Uses LateralMotionValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionValidator |
| 9 | const LateralMotionValidationLimits& limits) | Statement / continuation | Contributes const LateralMotionValidationLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | LateralMotionValidationResult | Statement / continuation | Contributes LateralMotionValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | LateralMotionValidator::validate( | Call, signature or argument list | Uses LateralMotionValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LateralMotionValidator::validate |
| 16 | const LateralMotionRequest& request) const | Statement / continuation | Contributes const LateralMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | LateralMotionValidationResult result; | Statement / continuation | Contributes LateralMotionValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.direction_valid = | Statement / continuation | Contributes result.direction_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | LateralDirection::LEFT \|\| | Statement / continuation | Contributes LateralDirection::LEFT \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | LateralDirection::RIGHT \|\| | Statement / continuation | Contributes LateralDirection::RIGHT \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | LateralDirection::STOP; | Statement / continuation | Contributes LateralDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | LateralDirection::STOP) | Statement / continuation | Contributes LateralDirection::STOP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | result.speed_valid = | Statement / continuation | Contributes result.speed_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | request.speed_mps == 0.0F; | Statement / continuation | Contributes request.speed_mps == 0.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | result.duration_valid = true; | Assignment / declaration | Sets or initializes state with result.duration_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | result.speed_valid = | Statement / continuation | Contributes result.speed_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | std::isfinite(request.speed_mps) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 41 | request.speed_mps &gt; 0.0F && | Statement / continuation | Contributes request.speed_mps &gt; 0.0F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | request.speed_mps &lt;= | Statement / continuation | Contributes request.speed_mps &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | limits_.max_test_speed_mps; | Statement / continuation | Contributes limits_.max_test_speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | result.duration_valid = | Statement / continuation | Contributes result.duration_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | request.duration_ms &gt; 0 && | Statement / continuation | Contributes request.duration_ms &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | request.duration_ms &lt;= | Statement / continuation | Contributes request.duration_ms &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | limits_.max_test_duration_ms; | Statement / continuation | Contributes limits_.max_test_duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | result.overall_valid = | Statement / continuation | Contributes result.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | result.direction_valid && | Statement / continuation | Contributes result.direction_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | result.speed_valid && | Statement / continuation | Contributes result.speed_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | result.duration_valid; | Statement / continuation | Contributes result.duration_valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | result.overall_valid | Statement / continuation | Contributes result.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | ? "Lateral motion request valid" | Statement / continuation | Contributes ? "Lateral motion request valid" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | : "Lateral motion request rejected"; | Statement / continuation | Contributes : "Lateral motion request rejected"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-66964977bed4f4"></a>

#### 10.1041 Booster_T2/src/core/linear_motion.cpp

- Package and format — · cpp · mode depends on caller. 56 lines.
- Role linear motion — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion.hpp](part_075.md#f-a3d4104c7451eb).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/linear_motion.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* linearMotionDirectionToString(
    6      LinearMotionDirection direction)
    7  {
    8      switch (direction)
    9      {
   10          case LinearMotionDirection::STOP:
   11              return "STOP";
   12  
   13          case LinearMotionDirection::FORWARD:
   14              return "FORWARD";
   15  
   16          case LinearMotionDirection::BACKWARD:
   17              return "BACKWARD";
   18      }
   19  
   20      return "UNKNOWN";
   21  }
   22  
   23  const char* linearMotionStatusToString(
   24      LinearMotionStatus status)
   25  {
   26      switch (status)
   27      {
   28          case LinearMotionStatus::UNKNOWN:
   29              return "UNKNOWN";
   30  
   31          case LinearMotionStatus::READY:
   32              return "READY";
   33  
   34          case LinearMotionStatus::BLOCKED:
   35              return "BLOCKED";
   36  
   37          case LinearMotionStatus::SUCCESS:
   38              return "SUCCESS";
   39  
   40          case LinearMotionStatus::INVALID_REQUEST:
   41              return "INVALID_REQUEST";
   42  
   43          case LinearMotionStatus::SERVICE_UNAVAILABLE:
   44              return "SERVICE_UNAVAILABLE";
   45  
   46          case LinearMotionStatus::RPC_ERROR:
   47              return "RPC_ERROR";
   48  
   49          case LinearMotionStatus::HARDWARE_UNAVAILABLE:
   50              return "HARDWARE_UNAVAILABLE";
   51      }
   52  
   53      return "UNKNOWN";
   54  }
   55  
   56  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/linear_motion.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* linearMotionDirectionToString( | Call, signature or argument list | Uses linearMotionDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linearMotionDirectionToString |
| 6 | LinearMotionDirection direction) | Statement / continuation | Contributes LinearMotionDirection direction) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (direction) | Branch, loop or handler | Controls the following block with switch (direction). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case LinearMotionDirection::STOP: | Branch, loop or handler | Controls the following block with case LinearMotionDirection::STOP:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "STOP"; | Control transfer | Executes return "STOP"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case LinearMotionDirection::FORWARD: | Branch, loop or handler | Controls the following block with case LinearMotionDirection::FORWARD:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "FORWARD"; | Control transfer | Executes return "FORWARD"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case LinearMotionDirection::BACKWARD: | Branch, loop or handler | Controls the following block with case LinearMotionDirection::BACKWARD:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "BACKWARD"; | Control transfer | Executes return "BACKWARD"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const char* linearMotionStatusToString( | Call, signature or argument list | Uses linearMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linearMotionStatusToString |
| 24 | LinearMotionStatus status) | Statement / continuation | Contributes LinearMotionStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | case LinearMotionStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case LinearMotionStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | case LinearMotionStatus::READY: | Branch, loop or handler | Controls the following block with case LinearMotionStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | return "READY"; | Control transfer | Executes return "READY"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | case LinearMotionStatus::BLOCKED: | Branch, loop or handler | Controls the following block with case LinearMotionStatus::BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | return "BLOCKED"; | Control transfer | Executes return "BLOCKED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | case LinearMotionStatus::SUCCESS: | Branch, loop or handler | Controls the following block with case LinearMotionStatus::SUCCESS:. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | return "SUCCESS"; | Control transfer | Executes return "SUCCESS"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | case LinearMotionStatus::INVALID_REQUEST: | Branch, loop or handler | Controls the following block with case LinearMotionStatus::INVALID_REQUEST:. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | return "INVALID_REQUEST"; | Control transfer | Executes return "INVALID_REQUEST"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | case LinearMotionStatus::SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case LinearMotionStatus::SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | return "SERVICE_UNAVAILABLE"; | Control transfer | Executes return "SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | case LinearMotionStatus::RPC_ERROR: | Branch, loop or handler | Controls the following block with case LinearMotionStatus::RPC_ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 47 | return "RPC_ERROR"; | Control transfer | Executes return "RPC_ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | case LinearMotionStatus::HARDWARE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case LinearMotionStatus::HARDWARE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | return "HARDWARE_UNAVAILABLE"; | Control transfer | Executes return "HARDWARE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9162265e47bc4c"></a>

#### 10.1042 Booster_T2/src/core/linear_motion_formatter.cpp

- Package and format — · cpp · mode depends on caller. 138 lines.
- Role linear motion formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion_formatter.hpp](part_075.md#f-76504c894b7268).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/linear_motion_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  LinearMotionFormatter::toText(
   10      const LinearMotionResult& r) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << std::fixed
   16          << std::setprecision(4)
   17  
   18          << "direction="
   19          << linearMotionDirectionToString(r.direction)
   20          << "\n"
   21  
   22          << "status="
   23          << linearMotionStatusToString(r.status)
   24          << "\n"
   25  
   26          << "command_authorized="
   27          << (r.command_authorized ? "true" : "false")
   28          << "\n"
   29  
   30          << "command_sent="
   31          << (r.command_sent ? "true" : "false")
   32          << "\n"
   33  
   34          << "stop_sent="
   35          << (r.stop_sent ? "true" : "false")
   36          << "\n"
   37  
   38          << "requested_speed_mps="
   39          << r.requested_speed_mps
   40          << "\n"
   41  
   42          << "commanded_vx_mps="
   43          << r.commanded_vx_mps
   44          << "\n"
   45  
   46          << "duration_ms="
   47          << r.duration_ms
   48          << "\n"
   49  
   50          << "walking_mode_rpc_code="
   51          << r.walking_mode_rpc_code
   52          << "\n"
   53  
   54          << "move_rpc_code="
   55          << r.move_rpc_code
   56          << "\n"
   57  
   58          << "stop_rpc_code="
   59          << r.stop_rpc_code
   60          << "\n"
   61  
   62          << "backend="
   63          << r.backend
   64          << "\n"
   65  
   66          << "message="
   67          << r.message
   68          << "\n";
   69  
   70      return out.str();
   71  }
   72  
   73  std::string
   74  LinearMotionFormatter::toJson(
   75      const LinearMotionResult& r) const
   76  {
   77      std::ostringstream out;
   78  
   79      out
   80          << std::fixed
   81          << std::setprecision(6)
   82  
   83          << "{"
   84  
   85          << "\"direction\":\""
   86          << linearMotionDirectionToString(r.direction)
   87          << "\","
   88  
   89          << "\"status\":\""
   90          << linearMotionStatusToString(r.status)
   91          << "\","
   92  
   93          << "\"command_authorized\":"
   94          << (r.command_authorized ? "true" : "false")
   95          << ","
   96  
   97          << "\"command_sent\":"
   98          << (r.command_sent ? "true" : "false")
   99          << ","
  100  
  101          << "\"stop_sent\":"
  102          << (r.stop_sent ? "true" : "false")
  103          << ","
  104  
  105          << "\"requested_speed_mps\":"
  106          << r.requested_speed_mps
  107          << ","
  108  
  109          << "\"commanded_vx_mps\":"
  110          << r.commanded_vx_mps
  111          << ","
  112  
  113          << "\"duration_ms\":"
  114          << r.duration_ms
  115          << ","
  116  
  117          << "\"walking_mode_rpc_code\":"
  118          << r.walking_mode_rpc_code
  119          << ","
  120  
  121          << "\"move_rpc_code\":"
  122          << r.move_rpc_code
  123          << ","
  124  
  125          << "\"stop_rpc_code\":"
  126          << r.stop_rpc_code
  127          << ","
  128  
  129          << "\"backend\":\""
  130          << r.backend
  131          << "\""
  132  
  133          << "}";
  134  
  135      return out.str();
  136  }
  137  
  138  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/linear_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | LinearMotionFormatter::toText( | Call, signature or argument list | Uses LinearMotionFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionFormatter::toText |
| 10 | const LinearMotionResult& r) const | Statement / continuation | Contributes const LinearMotionResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "direction=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "direction=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; linearMotionDirectionToString(r.direction) | Call, signature or argument list | Uses linearMotionDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linearMotionDirectionToString |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; linearMotionStatusToString(r.status) | Call, signature or argument list | Uses linearMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linearMotionStatusToString |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "command_authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "command_sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "stop_sent=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_sent=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; (r.stop_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.stop_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "requested_speed_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "requested_speed_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; r.requested_speed_mps | JSX or markup | Contributes &lt;&lt; r.requested_speed_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;&lt; "commanded_vx_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commanded_vx_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; r.commanded_vx_mps | JSX or markup | Contributes &lt;&lt; r.commanded_vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | &lt;&lt; "duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; r.duration_ms | JSX or markup | Contributes &lt;&lt; r.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;&lt; "walking_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "walking_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; r.walking_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.walking_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | &lt;&lt; "move_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "move_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | &lt;&lt; r.move_rpc_code | JSX or markup | Contributes &lt;&lt; r.move_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | &lt;&lt; "stop_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "stop_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;&lt; r.stop_rpc_code | JSX or markup | Contributes &lt;&lt; r.stop_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | &lt;&lt; r.message | JSX or markup | Contributes &lt;&lt; r.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | LinearMotionFormatter::toJson( | Call, signature or argument list | Uses LinearMotionFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionFormatter::toJson |
| 75 | const LinearMotionResult& r) const | Statement / continuation | Contributes const LinearMotionResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | &lt;&lt; "\\"direction\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"direction\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; linearMotionDirectionToString(r.direction) | Call, signature or argument list | Uses linearMotionDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linearMotionDirectionToString |
| 87 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; linearMotionStatusToString(r.status) | Call, signature or argument list | Uses linearMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | linearMotionStatusToString |
| 91 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | &lt;&lt; "\\"command_authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | &lt;&lt; "\\"command_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | &lt;&lt; "\\"stop_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; (r.stop_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.stop_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | &lt;&lt; "\\"requested_speed_mps\\":" | JSX or markup | Contributes &lt;&lt; "\\"requested_speed_mps\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; r.requested_speed_mps | JSX or markup | Contributes &lt;&lt; r.requested_speed_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | &lt;&lt; "\\"commanded_vx_mps\\":" | JSX or markup | Contributes &lt;&lt; "\\"commanded_vx_mps\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; r.commanded_vx_mps | JSX or markup | Contributes &lt;&lt; r.commanded_vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | &lt;&lt; "\\"duration_ms\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ms\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; r.duration_ms | JSX or markup | Contributes &lt;&lt; r.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | &lt;&lt; "\\"walking_mode_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"walking_mode_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; r.walking_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.walking_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | &lt;&lt; "\\"move_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"move_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; r.move_rpc_code | JSX or markup | Contributes &lt;&lt; r.move_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | &lt;&lt; "\\"stop_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; r.stop_rpc_code | JSX or markup | Contributes &lt;&lt; r.stop_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | &lt;&lt; "\\"backend\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a2f3254eea3597"></a>

#### 10.1043 Booster_T2/src/core/linear_motion_gate.cpp

- Package and format — · cpp · mode depends on caller. 34 lines.
- Role linear motion gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion_gate.hpp](part_075.md#f-3cc2e0d298cc97).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/linear_motion_gate.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool LinearMotionGate::authorized(
    6      const LinearMotionRequest& request) const
    7  {
    8      if (
    9          request.direction ==
   10          LinearMotionDirection::STOP)
   11      {
   12          return
   13              request.enable_hardware &&
   14              request.enable_commands &&
   15              request.explicit_execute;
   16      }
   17  
   18      if (request.speed_mps <= 0.0F)
   19      {
   20          return false;
   21      }
   22  
   23      if (request.duration_ms == 0)
   24      {
   25          return false;
   26      }
   27  
   28      return
   29          request.enable_hardware &&
   30          request.enable_commands &&
   31          request.explicit_execute;
   32  }
   33  
   34  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/linear_motion_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool LinearMotionGate::authorized( | Call, signature or argument list | Uses LinearMotionGate::authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionGate::authorized |
| 6 | const LinearMotionRequest& request) const | Statement / continuation | Contributes const LinearMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | LinearMotionDirection::STOP) | Statement / continuation | Contributes LinearMotionDirection::STOP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | request.enable_hardware && | Statement / continuation | Contributes request.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | request.enable_commands && | Statement / continuation | Contributes request.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request.explicit_execute; | Statement / continuation | Contributes request.explicit_execute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | if (request.speed_mps &lt;= 0.0F) | Branch, loop or handler | Controls the following block with if (request.speed_mps &lt;= 0.0F). | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | if (request.duration_ms == 0) | Branch, loop or handler | Controls the following block with if (request.duration_ms == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | request.enable_hardware && | Statement / continuation | Contributes request.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | request.enable_commands && | Statement / continuation | Contributes request.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | request.explicit_execute; | Statement / continuation | Contributes request.explicit_execute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f679f2c40f9e17"></a>

#### 10.1044 Booster_T2/src/core/linear_motion_service.cpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role linear motion service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion_service.hpp](part_075.md#f-ccaf4f1505453c), [Booster_T2/include/booster_t2/mock_linear_motion_controller.hpp](part_075.md#f-59fddc90554423).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/linear_motion_service.hpp"
    2  
    3  #include "booster_t2/mock_linear_motion_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  LinearMotionResult
    8  LinearMotionService::executeMock(
    9      const LinearMotionRequest& request) const
   10  {
   11      MockLinearMotionController controller;
   12  
   13      return controller.execute(request);
   14  }
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/linear_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_linear_motion_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_linear_motion_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | LinearMotionResult | Statement / continuation | Contributes LinearMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | LinearMotionService::executeMock( | Call, signature or argument list | Uses LinearMotionService::executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionService::executeMock |
| 9 | const LinearMotionRequest& request) const | Statement / continuation | Contributes const LinearMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | MockLinearMotionController controller; | Statement / continuation | Contributes MockLinearMotionController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-8dec60d6722f61"></a>

#### 10.1045 Booster_T2/src/core/linear_motion_store.cpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role linear motion store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion_store.hpp](part_075.md#f-f15a9d24a21501).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/linear_motion_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void LinearMotionStore::update(
    6      const LinearMotionResult& result)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      result_ = result;
   11  }
   12  
   13  LinearMotionResult
   14  LinearMotionStore::snapshot() const
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      return result_;
   19  }
   20  
   21  void LinearMotionStore::clear()
   22  {
   23      std::lock_guard<std::mutex> lock(mutex_);
   24  
   25      result_ = LinearMotionResult{};
   26  }
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/linear_motion_store.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void LinearMotionStore::update( | Call, signature or argument list | Uses LinearMotionStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionStore::update |
| 6 | const LinearMotionResult& result) | Statement / continuation | Contributes const LinearMotionResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | LinearMotionResult | Statement / continuation | Contributes LinearMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | LinearMotionStore::snapshot() const | Call, signature or argument list | Uses LinearMotionStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionStore::snapshot |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | void LinearMotionStore::clear() | Call, signature or argument list | Uses LinearMotionStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionStore::clear |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | result_ = LinearMotionResult{}; | Assignment / declaration | Sets or initializes state with result_ = LinearMotionResult{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-06e76a4f374ad9"></a>

#### 10.1046 Booster_T2/src/core/linear_motion_validator.cpp

- Package and format — · cpp · mode depends on caller. 63 lines.
- Role linear motion validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion_validator.hpp](part_075.md#f-154adfab525797).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/linear_motion_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  LinearMotionValidator::LinearMotionValidator(
    8      const LinearMotionValidationLimits& limits)
    9      : limits_(limits)
   10  {
   11  }
   12  
   13  LinearMotionValidationResult
   14  LinearMotionValidator::validate(
   15      const LinearMotionRequest& request) const
   16  {
   17      LinearMotionValidationResult result;
   18  
   19      result.direction_valid =
   20          request.direction ==
   21              LinearMotionDirection::FORWARD ||
   22          request.direction ==
   23              LinearMotionDirection::BACKWARD ||
   24          request.direction ==
   25              LinearMotionDirection::STOP;
   26  
   27      if (
   28          request.direction ==
   29          LinearMotionDirection::STOP)
   30      {
   31          result.speed_valid =
   32              request.speed_mps == 0.0F;
   33  
   34          result.duration_valid = true;
   35      }
   36      else
   37      {
   38          result.speed_valid =
   39              std::isfinite(request.speed_mps) &&
   40              request.speed_mps > 0.0F &&
   41              request.speed_mps <=
   42                  limits_.max_test_speed_mps;
   43  
   44          result.duration_valid =
   45              request.duration_ms > 0 &&
   46              request.duration_ms <=
   47                  limits_.max_test_duration_ms;
   48      }
   49  
   50      result.overall_valid =
   51          result.direction_valid &&
   52          result.speed_valid &&
   53          result.duration_valid;
   54  
   55      result.message =
   56          result.overall_valid
   57              ? "Linear motion request valid"
   58              : "Linear motion request rejected";
   59  
   60      return result;
   61  }
   62  
   63  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/linear_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | LinearMotionValidator::LinearMotionValidator( | Call, signature or argument list | Uses LinearMotionValidator::LinearMotionValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionValidator::LinearMotionValidator |
| 8 | const LinearMotionValidationLimits& limits) | Statement / continuation | Contributes const LinearMotionValidationLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | LinearMotionValidationResult | Statement / continuation | Contributes LinearMotionValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | LinearMotionValidator::validate( | Call, signature or argument list | Uses LinearMotionValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinearMotionValidator::validate |
| 15 | const LinearMotionRequest& request) const | Statement / continuation | Contributes const LinearMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | LinearMotionValidationResult result; | Statement / continuation | Contributes LinearMotionValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | result.direction_valid = | Statement / continuation | Contributes result.direction_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | LinearMotionDirection::FORWARD \|\| | Statement / continuation | Contributes LinearMotionDirection::FORWARD \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | LinearMotionDirection::BACKWARD \|\| | Statement / continuation | Contributes LinearMotionDirection::BACKWARD \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | LinearMotionDirection::STOP; | Statement / continuation | Contributes LinearMotionDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | LinearMotionDirection::STOP) | Statement / continuation | Contributes LinearMotionDirection::STOP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | result.speed_valid = | Statement / continuation | Contributes result.speed_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | request.speed_mps == 0.0F; | Statement / continuation | Contributes request.speed_mps == 0.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | result.duration_valid = true; | Assignment / declaration | Sets or initializes state with result.duration_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | result.speed_valid = | Statement / continuation | Contributes result.speed_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | std::isfinite(request.speed_mps) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 40 | request.speed_mps &gt; 0.0F && | Statement / continuation | Contributes request.speed_mps &gt; 0.0F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | request.speed_mps &lt;= | Statement / continuation | Contributes request.speed_mps &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | limits_.max_test_speed_mps; | Statement / continuation | Contributes limits_.max_test_speed_mps; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | result.duration_valid = | Statement / continuation | Contributes result.duration_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | request.duration_ms &gt; 0 && | Statement / continuation | Contributes request.duration_ms &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | request.duration_ms &lt;= | Statement / continuation | Contributes request.duration_ms &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | limits_.max_test_duration_ms; | Statement / continuation | Contributes limits_.max_test_duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | result.overall_valid = | Statement / continuation | Contributes result.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | result.direction_valid && | Statement / continuation | Contributes result.direction_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | result.speed_valid && | Statement / continuation | Contributes result.speed_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | result.duration_valid; | Statement / continuation | Contributes result.duration_valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | result.overall_valid | Statement / continuation | Contributes result.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | ? "Linear motion request valid" | Statement / continuation | Contributes ? "Linear motion request valid" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | : "Linear motion request rejected"; | Statement / continuation | Contributes : "Linear motion request rejected"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-2e8ea02cfc20d4"></a>

#### 10.1047 Booster_T2/src/core/linux_gamepad.cpp

- Package and format — · cpp · mode depends on caller. 103 lines.
- Role linux gamepad — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gamepad_axis.hpp](part_075.md#f-57e3be14e102aa), [Booster_T2/include/booster_t2/linux_gamepad.hpp](part_075.md#f-a8d39da4b5e727).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/linux_gamepad.hpp"
    2  
    3  #include "booster_t2/gamepad_axis.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  LinuxGamepadState::LinuxGamepadState(
    8      std::size_t axis_count,
    9      std::size_t button_count)
   10      : axes_(axis_count, 0),
   11        buttons_(button_count, false)
   12  {
   13  }
   14  
   15  bool
   16  LinuxGamepadState::applyAxis(
   17      std::uint8_t number,
   18      std::int16_t raw_value)
   19  {
   20      if (number >= axes_.size())
   21      {
   22          return false;
   23      }
   24  
   25      axes_[number] =
   26          raw_value;
   27  
   28      return true;
   29  }
   30  
   31  bool
   32  LinuxGamepadState::applyButton(
   33      std::uint8_t number,
   34      std::int16_t raw_value)
   35  {
   36      if (number >= buttons_.size())
   37      {
   38          return false;
   39      }
   40  
   41      buttons_[number] =
   42          raw_value != 0;
   43  
   44      return true;
   45  }
   46  
   47  GamepadState
   48  LinuxGamepadState::toTeleopState(
   49      const GamepadMapping& mapping) const
   50  {
   51      GamepadState state;
   52  
   53      state.connected =
   54          connected_;
   55  
   56      state.read_ok =
   57          read_ok_;
   58  
   59      if (
   60          mapping.axis_vx >= axes_.size() ||
   61          mapping.axis_vy >= axes_.size() ||
   62          mapping.axis_vyaw >= axes_.size() ||
   63          mapping.deadman_button >=
   64              buttons_.size())
   65      {
   66          state.read_ok = false;
   67          return state;
   68      }
   69  
   70      state.axis_vx =
   71          GamepadAxis::normalize(
   72              axes_[mapping.axis_vx]);
   73  
   74      state.axis_vy =
   75          GamepadAxis::normalize(
   76              axes_[mapping.axis_vy]);
   77  
   78      state.axis_vyaw =
   79          GamepadAxis::normalize(
   80              axes_[mapping.axis_vyaw]);
   81  
   82      state.deadman_pressed =
   83          buttons_[
   84              mapping.deadman_button];
   85  
   86      return state;
   87  }
   88  
   89  void
   90  LinuxGamepadState::setConnected(
   91      bool connected)
   92  {
   93      connected_ = connected;
   94  }
   95  
   96  void
   97  LinuxGamepadState::setReadOk(
   98      bool read_ok)
   99  {
  100      read_ok_ = read_ok;
  101  }
  102  
  103  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/linux_gamepad.hpp" | Preprocessor directive | Applies #include "booster_t2/linux_gamepad.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/gamepad_axis.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_axis.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | LinuxGamepadState::LinuxGamepadState( | Call, signature or argument list | Uses LinuxGamepadState::LinuxGamepadState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinuxGamepadState::LinuxGamepadState |
| 8 | std::size_t axis_count, | Statement / continuation | Contributes std::size_t axis_count, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | std::size_t button_count) | Statement / continuation | Contributes std::size_t button_count) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | : axes_(axis_count, 0), | Call, signature or argument list | Uses axes_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axes_ |
| 11 | buttons_(button_count, false) | Call, signature or argument list | Uses buttons_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | buttons_ |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | LinuxGamepadState::applyAxis( | Call, signature or argument list | Uses LinuxGamepadState::applyAxis in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinuxGamepadState::applyAxis |
| 17 | std::uint8_t number, | Statement / continuation | Contributes std::uint8_t number, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | std::int16_t raw_value) | Statement / continuation | Contributes std::int16_t raw_value) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | if (number &gt;= axes_.size()) | Branch, loop or handler | Controls the following block with if (number &gt;= axes_.size()). | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | axes_[number] = | Statement / continuation | Contributes axes_[number] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | raw_value; | Statement / continuation | Contributes raw_value; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | bool | Statement / continuation | Contributes bool to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | LinuxGamepadState::applyButton( | Call, signature or argument list | Uses LinuxGamepadState::applyButton in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinuxGamepadState::applyButton |
| 33 | std::uint8_t number, | Statement / continuation | Contributes std::uint8_t number, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | std::int16_t raw_value) | Statement / continuation | Contributes std::int16_t raw_value) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | if (number &gt;= buttons_.size()) | Branch, loop or handler | Controls the following block with if (number &gt;= buttons_.size()). | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | buttons_[number] = | Statement / continuation | Contributes buttons_[number] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | raw_value != 0; | Statement / continuation | Contributes raw_value != 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | GamepadState | Statement / continuation | Contributes GamepadState to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | LinuxGamepadState::toTeleopState( | Call, signature or argument list | Uses LinuxGamepadState::toTeleopState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinuxGamepadState::toTeleopState |
| 49 | const GamepadMapping& mapping) const | Statement / continuation | Contributes const GamepadMapping& mapping) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | GamepadState state; | Statement / continuation | Contributes GamepadState state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | state.connected = | Statement / continuation | Contributes state.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | connected_; | Statement / continuation | Contributes connected_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | state.read_ok = | Statement / continuation | Contributes state.read_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | read_ok_; | Statement / continuation | Contributes read_ok_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | mapping.axis_vx &gt;= axes_.size() \|\| | Call, signature or argument list | Uses axes_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axes_.size |
| 61 | mapping.axis_vy &gt;= axes_.size() \|\| | Call, signature or argument list | Uses axes_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axes_.size |
| 62 | mapping.axis_vyaw &gt;= axes_.size() \|\| | Call, signature or argument list | Uses axes_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | axes_.size |
| 63 | mapping.deadman_button &gt;= | Statement / continuation | Contributes mapping.deadman_button &gt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | buttons_.size()) | Call, signature or argument list | Uses buttons_.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | buttons_.size |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | state.read_ok = false; | Assignment / declaration | Sets or initializes state with state.read_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | return state; | Control transfer | Executes return state; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | state.axis_vx = | Statement / continuation | Contributes state.axis_vx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | GamepadAxis::normalize( | Call, signature or argument list | Uses GamepadAxis::normalize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::normalize |
| 72 | axes_[mapping.axis_vx]); | Statement / continuation | Contributes axes_[mapping.axis_vx]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | state.axis_vy = | Statement / continuation | Contributes state.axis_vy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | GamepadAxis::normalize( | Call, signature or argument list | Uses GamepadAxis::normalize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::normalize |
| 76 | axes_[mapping.axis_vy]); | Statement / continuation | Contributes axes_[mapping.axis_vy]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | state.axis_vyaw = | Statement / continuation | Contributes state.axis_vyaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | GamepadAxis::normalize( | Call, signature or argument list | Uses GamepadAxis::normalize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GamepadAxis::normalize |
| 80 | axes_[mapping.axis_vyaw]); | Statement / continuation | Contributes axes_[mapping.axis_vyaw]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | state.deadman_pressed = | Statement / continuation | Contributes state.deadman_pressed = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | buttons_[ | Statement / continuation | Contributes buttons_[ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | mapping.deadman_button]; | Statement / continuation | Contributes mapping.deadman_button]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | return state; | Control transfer | Executes return state; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | LinuxGamepadState::setConnected( | Call, signature or argument list | Uses LinuxGamepadState::setConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinuxGamepadState::setConnected |
| 91 | bool connected) | Statement / continuation | Contributes bool connected) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | connected_ = connected; | Assignment / declaration | Sets or initializes state with connected_ = connected;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | void | Statement / continuation | Contributes void to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | LinuxGamepadState::setReadOk( | Call, signature or argument list | Uses LinuxGamepadState::setReadOk in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LinuxGamepadState::setReadOk |
| 98 | bool read_ok) | Statement / continuation | Contributes bool read_ok) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | read_ok_ = read_ok; | Assignment / declaration | Sets or initializes state with read_ok_ = read_ok;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-6494f1b9f5007a"></a>

#### 10.1048 Booster_T2/src/core/locomotion_supervisor.cpp

- Package and format — · cpp · mode depends on caller. 237 lines.
- Role locomotion supervisor — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/locomotion_supervisor.hpp](part_075.md#f-9f4b437345e5ab).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/locomotion_supervisor.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  const char* locomotionSupervisorStatusToString(
    8      LocomotionSupervisorStatus status)
    9  {
   10      switch (status)
   11      {
   12          case LocomotionSupervisorStatus::UNKNOWN:
   13              return "UNKNOWN";
   14  
   15          case LocomotionSupervisorStatus::AUTHORIZED:
   16              return "AUTHORIZED";
   17  
   18          case LocomotionSupervisorStatus::BLOCKED_HARDWARE_DISABLED:
   19              return "BLOCKED_HARDWARE_DISABLED";
   20  
   21          case LocomotionSupervisorStatus::BLOCKED_COMMANDS_DISABLED:
   22              return "BLOCKED_COMMANDS_DISABLED";
   23  
   24          case LocomotionSupervisorStatus::BLOCKED_NO_EXPLICIT_EXECUTE:
   25              return "BLOCKED_NO_EXPLICIT_EXECUTE";
   26  
   27          case LocomotionSupervisorStatus::BLOCKED_DEADMAN_RELEASED:
   28              return "BLOCKED_DEADMAN_RELEASED";
   29  
   30          case LocomotionSupervisorStatus::BLOCKED_SERVICE_UNAVAILABLE:
   31              return "BLOCKED_SERVICE_UNAVAILABLE";
   32  
   33          case LocomotionSupervisorStatus::BLOCKED_STATE_NOT_FRESH:
   34              return "BLOCKED_STATE_NOT_FRESH";
   35  
   36          case LocomotionSupervisorStatus::BLOCKED_MODE_QUERY_INVALID:
   37              return "BLOCKED_MODE_QUERY_INVALID";
   38  
   39          case LocomotionSupervisorStatus::BLOCKED_NOT_WALKING:
   40              return "BLOCKED_NOT_WALKING";
   41  
   42          case LocomotionSupervisorStatus::BLOCKED_NONFINITE:
   43              return "BLOCKED_NONFINITE";
   44  
   45          case LocomotionSupervisorStatus::BLOCKED_LIMIT:
   46              return "BLOCKED_LIMIT";
   47  
   48          case LocomotionSupervisorStatus::BLOCKED_DURATION:
   49              return "BLOCKED_DURATION";
   50      }
   51  
   52      return "UNKNOWN";
   53  }
   54  
   55  LocomotionSupervisor::LocomotionSupervisor(
   56      const LocomotionSupervisorLimits& limits)
   57      : limits_(limits)
   58  {
   59  }
   60  
   61  LocomotionSupervisorDecision
   62  LocomotionSupervisor::evaluate(
   63      const LocomotionCommand& command,
   64      const LocomotionSupervisorContext& context) const
   65  {
   66      LocomotionSupervisorDecision d;
   67  
   68      d.command = command;
   69  
   70      d.finite =
   71          std::isfinite(command.vx_mps) &&
   72          std::isfinite(command.vy_mps) &&
   73          std::isfinite(command.vyaw_rad_s);
   74  
   75      d.limits_ok =
   76          std::fabs(command.vx_mps) <=
   77              limits_.max_abs_vx_mps &&
   78          std::fabs(command.vy_mps) <=
   79              limits_.max_abs_vy_mps &&
   80          std::fabs(command.vyaw_rad_s) <=
   81              limits_.max_abs_vyaw_rad_s;
   82  
   83      d.duration_ok =
   84          command.duration_ms > 0 &&
   85          command.duration_ms <=
   86              limits_.max_duration_ms;
   87  
   88      if (!context.enable_hardware)
   89      {
   90          d.status =
   91              LocomotionSupervisorStatus::
   92                  BLOCKED_HARDWARE_DISABLED;
   93  
   94          d.reason =
   95              "Hardware execution disabled";
   96  
   97          return d;
   98      }
   99  
  100      if (!context.enable_commands)
  101      {
  102          d.status =
  103              LocomotionSupervisorStatus::
  104                  BLOCKED_COMMANDS_DISABLED;
  105  
  106          d.reason =
  107              "Command execution disabled";
  108  
  109          return d;
  110      }
  111  
  112      if (!context.explicit_execute)
  113      {
  114          d.status =
  115              LocomotionSupervisorStatus::
  116                  BLOCKED_NO_EXPLICIT_EXECUTE;
  117  
  118          d.reason =
  119              "Explicit execution authorization missing";
  120  
  121          return d;
  122      }
  123  
  124      if (!context.operator_deadman)
  125      {
  126          d.status =
  127              LocomotionSupervisorStatus::
  128                  BLOCKED_DEADMAN_RELEASED;
  129  
  130          d.reason =
  131              "Operator deadman not active";
  132  
  133          return d;
  134      }
  135  
  136      if (!context.service_available)
  137      {
  138          d.status =
  139              LocomotionSupervisorStatus::
  140                  BLOCKED_SERVICE_UNAVAILABLE;
  141  
  142          d.reason =
  143              "Loco service unavailable";
  144  
  145          return d;
  146      }
  147  
  148      if (!context.state_fresh)
  149      {
  150          d.status =
  151              LocomotionSupervisorStatus::
  152                  BLOCKED_STATE_NOT_FRESH;
  153  
  154          d.reason =
  155              "Robot state not fresh";
  156  
  157          return d;
  158      }
  159  
  160      if (!context.mode_query_valid)
  161      {
  162          d.status =
  163              LocomotionSupervisorStatus::
  164                  BLOCKED_MODE_QUERY_INVALID;
  165  
  166          d.reason =
  167              "Robot mode query invalid";
  168  
  169          return d;
  170      }
  171  
  172      /*
  173       * RobotMode::kWalking == 2
  174       * verified from local Booster SDK.
  175       */
  176      constexpr int kWalkingMode = 2;
  177  
  178      if (context.current_mode != kWalkingMode)
  179      {
  180          d.status =
  181              LocomotionSupervisorStatus::
  182                  BLOCKED_NOT_WALKING;
  183  
  184          d.reason =
  185              "Robot is not in walking mode";
  186  
  187          return d;
  188      }
  189  
  190      if (!d.finite)
  191      {
  192          d.status =
  193              LocomotionSupervisorStatus::
  194                  BLOCKED_NONFINITE;
  195  
  196          d.reason =
  197              "Non-finite locomotion command";
  198  
  199          return d;
  200      }
  201  
  202      if (!d.limits_ok)
  203      {
  204          d.status =
  205              LocomotionSupervisorStatus::
  206                  BLOCKED_LIMIT;
  207  
  208          d.reason =
  209              "Application locomotion limit exceeded";
  210  
  211          return d;
  212      }
  213  
  214      if (!d.duration_ok)
  215      {
  216          d.status =
  217              LocomotionSupervisorStatus::
  218                  BLOCKED_DURATION;
  219  
  220          d.reason =
  221              "Invalid locomotion duration";
  222  
  223          return d;
  224      }
  225  
  226      d.authorized = true;
  227  
  228      d.status =
  229          LocomotionSupervisorStatus::AUTHORIZED;
  230  
  231      d.reason =
  232          "Locomotion command authorized";
  233  
  234      return d;
  235  }
  236  
  237  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/locomotion_supervisor.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | const char* locomotionSupervisorStatusToString( | Call, signature or argument list | Uses locomotionSupervisorStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | locomotionSupervisorStatusToString |
| 8 | LocomotionSupervisorStatus status) | Statement / continuation | Contributes LocomotionSupervisorStatus status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | switch (status) | Branch, loop or handler | Controls the following block with switch (status). | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | case LocomotionSupervisorStatus::UNKNOWN: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | case LocomotionSupervisorStatus::AUTHORIZED: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::AUTHORIZED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 16 | return "AUTHORIZED"; | Control transfer | Executes return "AUTHORIZED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | case LocomotionSupervisorStatus::BLOCKED_HARDWARE_DISABLED: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_HARDWARE_DISABLED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 19 | return "BLOCKED_HARDWARE_DISABLED"; | Control transfer | Executes return "BLOCKED_HARDWARE_DISABLED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | case LocomotionSupervisorStatus::BLOCKED_COMMANDS_DISABLED: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_COMMANDS_DISABLED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | return "BLOCKED_COMMANDS_DISABLED"; | Control transfer | Executes return "BLOCKED_COMMANDS_DISABLED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | case LocomotionSupervisorStatus::BLOCKED_NO_EXPLICIT_EXECUTE: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_NO_EXPLICIT_EXECUTE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | return "BLOCKED_NO_EXPLICIT_EXECUTE"; | Control transfer | Executes return "BLOCKED_NO_EXPLICIT_EXECUTE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | case LocomotionSupervisorStatus::BLOCKED_DEADMAN_RELEASED: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_DEADMAN_RELEASED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | return "BLOCKED_DEADMAN_RELEASED"; | Control transfer | Executes return "BLOCKED_DEADMAN_RELEASED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | case LocomotionSupervisorStatus::BLOCKED_SERVICE_UNAVAILABLE: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_SERVICE_UNAVAILABLE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | return "BLOCKED_SERVICE_UNAVAILABLE"; | Control transfer | Executes return "BLOCKED_SERVICE_UNAVAILABLE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | case LocomotionSupervisorStatus::BLOCKED_STATE_NOT_FRESH: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_STATE_NOT_FRESH:. | Can change which calls and state updates execute. | Enclosing implementation |
| 34 | return "BLOCKED_STATE_NOT_FRESH"; | Control transfer | Executes return "BLOCKED_STATE_NOT_FRESH"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | case LocomotionSupervisorStatus::BLOCKED_MODE_QUERY_INVALID: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_MODE_QUERY_INVALID:. | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | return "BLOCKED_MODE_QUERY_INVALID"; | Control transfer | Executes return "BLOCKED_MODE_QUERY_INVALID"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | case LocomotionSupervisorStatus::BLOCKED_NOT_WALKING: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_NOT_WALKING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | return "BLOCKED_NOT_WALKING"; | Control transfer | Executes return "BLOCKED_NOT_WALKING"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | case LocomotionSupervisorStatus::BLOCKED_NONFINITE: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_NONFINITE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | return "BLOCKED_NONFINITE"; | Control transfer | Executes return "BLOCKED_NONFINITE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | case LocomotionSupervisorStatus::BLOCKED_LIMIT: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_LIMIT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | return "BLOCKED_LIMIT"; | Control transfer | Executes return "BLOCKED_LIMIT"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | case LocomotionSupervisorStatus::BLOCKED_DURATION: | Branch, loop or handler | Controls the following block with case LocomotionSupervisorStatus::BLOCKED_DURATION:. | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | return "BLOCKED_DURATION"; | Control transfer | Executes return "BLOCKED_DURATION"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | LocomotionSupervisor::LocomotionSupervisor( | Call, signature or argument list | Uses LocomotionSupervisor::LocomotionSupervisor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionSupervisor::LocomotionSupervisor |
| 56 | const LocomotionSupervisorLimits& limits) | Statement / continuation | Contributes const LocomotionSupervisorLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | LocomotionSupervisorDecision | Statement / continuation | Contributes LocomotionSupervisorDecision to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | LocomotionSupervisor::evaluate( | Call, signature or argument list | Uses LocomotionSupervisor::evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionSupervisor::evaluate |
| 63 | const LocomotionCommand& command, | Statement / continuation | Contributes const LocomotionCommand& command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | const LocomotionSupervisorContext& context) const | Statement / continuation | Contributes const LocomotionSupervisorContext& context) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | LocomotionSupervisorDecision d; | Statement / continuation | Contributes LocomotionSupervisorDecision d; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | d.command = command; | Assignment / declaration | Sets or initializes state with d.command = command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | d.finite = | Statement / continuation | Contributes d.finite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | std::isfinite(command.vx_mps) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 72 | std::isfinite(command.vy_mps) && | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 73 | std::isfinite(command.vyaw_rad_s); | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | d.limits_ok = | Statement / continuation | Contributes d.limits_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | std::fabs(command.vx_mps) &lt;= | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 77 | limits_.max_abs_vx_mps && | Statement / continuation | Contributes limits_.max_abs_vx_mps && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | std::fabs(command.vy_mps) &lt;= | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 79 | limits_.max_abs_vy_mps && | Statement / continuation | Contributes limits_.max_abs_vy_mps && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | std::fabs(command.vyaw_rad_s) &lt;= | Call, signature or argument list | Uses std::fabs in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::fabs |
| 81 | limits_.max_abs_vyaw_rad_s; | Statement / continuation | Contributes limits_.max_abs_vyaw_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | d.duration_ok = | Statement / continuation | Contributes d.duration_ok = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | command.duration_ms &gt; 0 && | Statement / continuation | Contributes command.duration_ms &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | command.duration_ms &lt;= | Statement / continuation | Contributes command.duration_ms &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | limits_.max_duration_ms; | Statement / continuation | Contributes limits_.max_duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | if (!context.enable_hardware) | Branch, loop or handler | Controls the following block with if (!context.enable_hardware). | Can change which calls and state updates execute. | Enclosing implementation |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | BLOCKED_HARDWARE_DISABLED; | Statement / continuation | Contributes BLOCKED_HARDWARE_DISABLED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | "Hardware execution disabled"; | Statement / continuation | Contributes "Hardware execution disabled"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | if (!context.enable_commands) | Branch, loop or handler | Controls the following block with if (!context.enable_commands). | Can change which calls and state updates execute. | Enclosing implementation |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | BLOCKED_COMMANDS_DISABLED; | Statement / continuation | Contributes BLOCKED_COMMANDS_DISABLED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | "Command execution disabled"; | Statement / continuation | Contributes "Command execution disabled"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | if (!context.explicit_execute) | Branch, loop or handler | Controls the following block with if (!context.explicit_execute). | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | BLOCKED_NO_EXPLICIT_EXECUTE; | Statement / continuation | Contributes BLOCKED_NO_EXPLICIT_EXECUTE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | "Explicit execution authorization missing"; | Statement / continuation | Contributes "Explicit execution authorization missing"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | if (!context.operator_deadman) | Branch, loop or handler | Controls the following block with if (!context.operator_deadman). | Can change which calls and state updates execute. | Enclosing implementation |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | BLOCKED_DEADMAN_RELEASED; | Statement / continuation | Contributes BLOCKED_DEADMAN_RELEASED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | "Operator deadman not active"; | Statement / continuation | Contributes "Operator deadman not active"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | if (!context.service_available) | Branch, loop or handler | Controls the following block with if (!context.service_available). | Can change which calls and state updates execute. | Enclosing implementation |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | BLOCKED_SERVICE_UNAVAILABLE; | Statement / continuation | Contributes BLOCKED_SERVICE_UNAVAILABLE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | "Loco service unavailable"; | Statement / continuation | Contributes "Loco service unavailable"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | if (!context.state_fresh) | Branch, loop or handler | Controls the following block with if (!context.state_fresh). | Can change which calls and state updates execute. | Enclosing implementation |
| 149 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | BLOCKED_STATE_NOT_FRESH; | Statement / continuation | Contributes BLOCKED_STATE_NOT_FRESH; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | "Robot state not fresh"; | Statement / continuation | Contributes "Robot state not fresh"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 158 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | if (!context.mode_query_valid) | Branch, loop or handler | Controls the following block with if (!context.mode_query_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | BLOCKED_MODE_QUERY_INVALID; | Statement / continuation | Contributes BLOCKED_MODE_QUERY_INVALID; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | "Robot mode query invalid"; | Statement / continuation | Contributes "Robot mode query invalid"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | * RobotMode::kWalking == 2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | * verified from local Booster SDK. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | constexpr int kWalkingMode = 2; | Assignment / declaration | Sets or initializes state with constexpr int kWalkingMode = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | if (context.current_mode != kWalkingMode) | Branch, loop or handler | Controls the following block with if (context.current_mode != kWalkingMode). | Can change which calls and state updates execute. | Enclosing implementation |
| 179 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | BLOCKED_NOT_WALKING; | Statement / continuation | Contributes BLOCKED_NOT_WALKING; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | "Robot is not in walking mode"; | Statement / continuation | Contributes "Robot is not in walking mode"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 188 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | if (!d.finite) | Branch, loop or handler | Controls the following block with if (!d.finite). | Can change which calls and state updates execute. | Enclosing implementation |
| 191 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | BLOCKED_NONFINITE; | Statement / continuation | Contributes BLOCKED_NONFINITE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | "Non-finite locomotion command"; | Statement / continuation | Contributes "Non-finite locomotion command"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | if (!d.limits_ok) | Branch, loop or handler | Controls the following block with if (!d.limits_ok). | Can change which calls and state updates execute. | Enclosing implementation |
| 203 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | BLOCKED_LIMIT; | Statement / continuation | Contributes BLOCKED_LIMIT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | "Application locomotion limit exceeded"; | Statement / continuation | Contributes "Application locomotion limit exceeded"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 212 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | if (!d.duration_ok) | Branch, loop or handler | Controls the following block with if (!d.duration_ok). | Can change which calls and state updates execute. | Enclosing implementation |
| 215 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | LocomotionSupervisorStatus:: | Statement / continuation | Contributes LocomotionSupervisorStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | BLOCKED_DURATION; | Statement / continuation | Contributes BLOCKED_DURATION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | "Invalid locomotion duration"; | Statement / continuation | Contributes "Invalid locomotion duration"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | d.authorized = true; | Assignment / declaration | Sets or initializes state with d.authorized = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | d.status = | Statement / continuation | Contributes d.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | LocomotionSupervisorStatus::AUTHORIZED; | Statement / continuation | Contributes LocomotionSupervisorStatus::AUTHORIZED; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | d.reason = | Statement / continuation | Contributes d.reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | "Locomotion command authorized"; | Statement / continuation | Contributes "Locomotion command authorized"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | return d; | Control transfer | Executes return d; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 235 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-a3e66db550ab5e"></a>

#### 10.1049 Booster_T2/src/core/locomotion_supervisor_formatter.cpp

- Package and format — · cpp · mode depends on caller. 121 lines.
- Role locomotion supervisor formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/locomotion_supervisor_formatter.hpp](part_075.md#f-ad8f6c953134be).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/locomotion_supervisor_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  LocomotionSupervisorFormatter::toText(
   10      const LocomotionSupervisorDecision& d) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << std::fixed
   16          << std::setprecision(4)
   17  
   18          << "status="
   19          << locomotionSupervisorStatusToString(d.status)
   20          << "\n"
   21  
   22          << "authorized="
   23          << (d.authorized ? "true" : "false")
   24          << "\n"
   25  
   26          << "finite="
   27          << (d.finite ? "true" : "false")
   28          << "\n"
   29  
   30          << "limits_ok="
   31          << (d.limits_ok ? "true" : "false")
   32          << "\n"
   33  
   34          << "duration_ok="
   35          << (d.duration_ok ? "true" : "false")
   36          << "\n"
   37  
   38          << "vx_mps="
   39          << d.command.vx_mps
   40          << "\n"
   41  
   42          << "vy_mps="
   43          << d.command.vy_mps
   44          << "\n"
   45  
   46          << "vyaw_rad_s="
   47          << d.command.vyaw_rad_s
   48          << "\n"
   49  
   50          << "duration_ms="
   51          << d.command.duration_ms
   52          << "\n"
   53  
   54          << "reason="
   55          << d.reason
   56          << "\n";
   57  
   58      return out.str();
   59  }
   60  
   61  std::string
   62  LocomotionSupervisorFormatter::toJson(
   63      const LocomotionSupervisorDecision& d) const
   64  {
   65      std::ostringstream out;
   66  
   67      out
   68          << std::fixed
   69          << std::setprecision(6)
   70  
   71          << "{"
   72  
   73          << "\"status\":\""
   74          << locomotionSupervisorStatusToString(d.status)
   75          << "\","
   76  
   77          << "\"authorized\":"
   78          << (d.authorized ? "true" : "false")
   79          << ","
   80  
   81          << "\"finite\":"
   82          << (d.finite ? "true" : "false")
   83          << ","
   84  
   85          << "\"limits_ok\":"
   86          << (d.limits_ok ? "true" : "false")
   87          << ","
   88  
   89          << "\"duration_ok\":"
   90          << (d.duration_ok ? "true" : "false")
   91          << ","
   92  
   93          << "\"command\":{"
   94  
   95          << "\"vx\":"
   96          << d.command.vx_mps
   97          << ","
   98  
   99          << "\"vy\":"
  100          << d.command.vy_mps
  101          << ","
  102  
  103          << "\"vyaw\":"
  104          << d.command.vyaw_rad_s
  105          << ","
  106  
  107          << "\"duration_ms\":"
  108          << d.command.duration_ms
  109  
  110          << "},"
  111  
  112          << "\"reason\":\""
  113          << d.reason
  114          << "\""
  115  
  116          << "}";
  117  
  118      return out.str();
  119  }
  120  
  121  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/locomotion_supervisor_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | LocomotionSupervisorFormatter::toText( | Call, signature or argument list | Uses LocomotionSupervisorFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionSupervisorFormatter::toText |
| 10 | const LocomotionSupervisorDecision& d) const | Statement / continuation | Contributes const LocomotionSupervisorDecision& d) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; locomotionSupervisorStatusToString(d.status) | Call, signature or argument list | Uses locomotionSupervisorStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | locomotionSupervisorStatusToString |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "authorized=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "authorized=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; (d.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (d.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | &lt;&lt; "finite=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "finite=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; (d.finite ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (d.finite ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | &lt;&lt; "limits_ok=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "limits_ok=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; (d.limits_ok ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (d.limits_ok ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | &lt;&lt; "duration_ok=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ok=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;&lt; (d.duration_ok ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (d.duration_ok ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | &lt;&lt; "vx_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vx_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; d.command.vx_mps | JSX or markup | Contributes &lt;&lt; d.command.vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;&lt; "vy_mps=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vy_mps=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; d.command.vy_mps | JSX or markup | Contributes &lt;&lt; d.command.vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | &lt;&lt; "vyaw_rad_s=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "vyaw_rad_s=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;&lt; d.command.vyaw_rad_s | JSX or markup | Contributes &lt;&lt; d.command.vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | &lt;&lt; "duration_ms=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ms=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | &lt;&lt; d.command.duration_ms | JSX or markup | Contributes &lt;&lt; d.command.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | &lt;&lt; "reason=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "reason=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | &lt;&lt; d.reason | JSX or markup | Contributes &lt;&lt; d.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | LocomotionSupervisorFormatter::toJson( | Call, signature or argument list | Uses LocomotionSupervisorFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionSupervisorFormatter::toJson |
| 63 | const LocomotionSupervisorDecision& d) const | Statement / continuation | Contributes const LocomotionSupervisorDecision& d) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; locomotionSupervisorStatusToString(d.status) | Call, signature or argument list | Uses locomotionSupervisorStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | locomotionSupervisorStatusToString |
| 75 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | &lt;&lt; "\\"authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; (d.authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (d.authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | &lt;&lt; "\\"finite\\":" | JSX or markup | Contributes &lt;&lt; "\\"finite\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; (d.finite ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (d.finite ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | &lt;&lt; "\\"limits_ok\\":" | JSX or markup | Contributes &lt;&lt; "\\"limits_ok\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; (d.limits_ok ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (d.limits_ok ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | &lt;&lt; "\\"duration_ok\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ok\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; (d.duration_ok ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (d.duration_ok ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | &lt;&lt; "\\"command\\":{" | JSX or markup | Contributes &lt;&lt; "\\"command\\":{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | &lt;&lt; "\\"vx\\":" | JSX or markup | Contributes &lt;&lt; "\\"vx\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | &lt;&lt; d.command.vx_mps | JSX or markup | Contributes &lt;&lt; d.command.vx_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | &lt;&lt; "\\"vy\\":" | JSX or markup | Contributes &lt;&lt; "\\"vy\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; d.command.vy_mps | JSX or markup | Contributes &lt;&lt; d.command.vy_mps to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | &lt;&lt; "\\"vyaw\\":" | JSX or markup | Contributes &lt;&lt; "\\"vyaw\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; d.command.vyaw_rad_s | JSX or markup | Contributes &lt;&lt; d.command.vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | &lt;&lt; "\\"duration_ms\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ms\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; d.command.duration_ms | JSX or markup | Contributes &lt;&lt; d.command.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | &lt;&lt; "}," | JSX or markup | Contributes &lt;&lt; "}," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | &lt;&lt; "\\"reason\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"reason\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | &lt;&lt; d.reason | JSX or markup | Contributes &lt;&lt; d.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9999b586cd1b3d"></a>

#### 10.1050 Booster_T2/src/core/locomotion_watchdog.cpp

- Package and format — · cpp · mode depends on caller. 43 lines.
- Role locomotion watchdog — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/locomotion_watchdog.hpp](part_075.md#f-6a406520104657).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/locomotion_watchdog.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void LocomotionWatchdog::arm(
    6      uint64_t now_ms,
    7      uint32_t timeout_ms)
    8  {
    9      state_.command_active = true;
   10      state_.command_start_ms = now_ms;
   11      state_.timeout_ms = timeout_ms;
   12  }
   13  
   14  void LocomotionWatchdog::clear()
   15  {
   16      state_ = LocomotionWatchdogState{};
   17  }
   18  
   19  bool LocomotionWatchdog::expired(
   20      uint64_t now_ms) const
   21  {
   22      if (!state_.command_active)
   23      {
   24          return false;
   25      }
   26  
   27      if (now_ms < state_.command_start_ms)
   28      {
   29          return true;
   30      }
   31  
   32      return
   33          now_ms - state_.command_start_ms >=
   34          state_.timeout_ms;
   35  }
   36  
   37  const LocomotionWatchdogState&
   38  LocomotionWatchdog::state() const
   39  {
   40      return state_;
   41  }
   42  
   43  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/locomotion_watchdog.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_watchdog.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void LocomotionWatchdog::arm( | Call, signature or argument list | Uses LocomotionWatchdog::arm in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionWatchdog::arm |
| 6 | uint64_t now_ms, | Statement / continuation | Contributes uint64_t now_ms, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | uint32_t timeout_ms) | Statement / continuation | Contributes uint32_t timeout_ms) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | state_.command_active = true; | Assignment / declaration | Sets or initializes state with state_.command_active = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | state_.command_start_ms = now_ms; | Assignment / declaration | Sets or initializes state with state_.command_start_ms = now_ms;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | state_.timeout_ms = timeout_ms; | Assignment / declaration | Sets or initializes state with state_.timeout_ms = timeout_ms;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | void LocomotionWatchdog::clear() | Call, signature or argument list | Uses LocomotionWatchdog::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionWatchdog::clear |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | state_ = LocomotionWatchdogState{}; | Assignment / declaration | Sets or initializes state with state_ = LocomotionWatchdogState{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | bool LocomotionWatchdog::expired( | Call, signature or argument list | Uses LocomotionWatchdog::expired in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionWatchdog::expired |
| 20 | uint64_t now_ms) const | Statement / continuation | Contributes uint64_t now_ms) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | if (!state_.command_active) | Branch, loop or handler | Controls the following block with if (!state_.command_active). | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | if (now_ms &lt; state_.command_start_ms) | Branch, loop or handler | Controls the following block with if (now_ms &lt; state_.command_start_ms). | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | now_ms - state_.command_start_ms &gt;= | Statement / continuation | Contributes now_ms - state_.command_start_ms &gt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | state_.timeout_ms; | Statement / continuation | Contributes state_.timeout_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | const LocomotionWatchdogState& | Statement / continuation | Contributes const LocomotionWatchdogState& to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | LocomotionWatchdog::state() const | Call, signature or argument list | Uses LocomotionWatchdog::state in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | LocomotionWatchdog::state |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | return state_; | Control transfer | Executes return state_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-00e9a97bdb0d8e"></a>

#### 10.1051 Booster_T2/src/core/low_level_state.cpp

- Package and format — · cpp · mode depends on caller. 29 lines.
- Role low level state — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/low_level_state.hpp](part_075.md#f-373314b53ea5f2).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/low_level_state.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  const char* lowLevelStateHealthToString(
    6      LowLevelStateHealth health)
    7  {
    8      switch (health)
    9      {
   10          case LowLevelStateHealth::UNKNOWN:
   11              return "UNKNOWN";
   12  
   13          case LowLevelStateHealth::OK:
   14              return "OK";
   15  
   16          case LowLevelStateHealth::STALE:
   17              return "STALE";
   18  
   19          case LowLevelStateHealth::DISCONNECTED:
   20              return "DISCONNECTED";
   21  
   22          case LowLevelStateHealth::ERROR:
   23              return "ERROR";
   24      }
   25  
   26      return "UNKNOWN";
   27  }
   28  
   29  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/low_level_state.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | const char* lowLevelStateHealthToString( | Call, signature or argument list | Uses lowLevelStateHealthToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lowLevelStateHealthToString |
| 6 | LowLevelStateHealth health) | Statement / continuation | Contributes LowLevelStateHealth health) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | switch (health) | Branch, loop or handler | Controls the following block with switch (health). | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | case LowLevelStateHealth::UNKNOWN: | Branch, loop or handler | Controls the following block with case LowLevelStateHealth::UNKNOWN:. | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | case LowLevelStateHealth::OK: | Branch, loop or handler | Controls the following block with case LowLevelStateHealth::OK:. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | return "OK"; | Control transfer | Executes return "OK"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | case LowLevelStateHealth::STALE: | Branch, loop or handler | Controls the following block with case LowLevelStateHealth::STALE:. | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | return "STALE"; | Control transfer | Executes return "STALE"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | case LowLevelStateHealth::DISCONNECTED: | Branch, loop or handler | Controls the following block with case LowLevelStateHealth::DISCONNECTED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | return "DISCONNECTED"; | Control transfer | Executes return "DISCONNECTED"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | case LowLevelStateHealth::ERROR: | Branch, loop or handler | Controls the following block with case LowLevelStateHealth::ERROR:. | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | return "ERROR"; | Control transfer | Executes return "ERROR"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | return "UNKNOWN"; | Control transfer | Executes return "UNKNOWN"; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

