# Source atlas · Part 82

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_081.md) · [Next part](part_083.md)

<a id="f-2925cb2398052c"></a>

#### 10.1121 Booster_T2/src/core/turning_motion_formatter.cpp

- Package and format — · cpp · mode depends on caller. 146 lines.
- Role turning motion formatter — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/turning_motion_formatter.hpp](part_076.md#f-32c94ebe3360d3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/turning_motion_formatter.hpp"
    2  
    3  #include <iomanip>
    4  #include <sstream>
    5  
    6  namespace booster_t2 {
    7  
    8  std::string
    9  TurningMotionFormatter::toText(
   10      const TurningMotionResult& r) const
   11  {
   12      std::ostringstream out;
   13  
   14      out
   15          << std::fixed
   16          << std::setprecision(4)
   17  
   18          << "direction="
   19          << turningDirectionToString(r.direction)
   20          << "\n"
   21  
   22          << "status="
   23          << turningMotionStatusToString(r.status)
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
   38          << "requested_yaw_rate_rad_s="
   39          << r.requested_yaw_rate_rad_s
   40          << "\n"
   41  
   42          << "commanded_vyaw_rad_s="
   43          << r.commanded_vyaw_rad_s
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
   62          << "prepare_mode_rpc_code="
   63          << r.prepare_mode_rpc_code
   64          << "\n"
   65  
   66          << "backend="
   67          << r.backend
   68          << "\n"
   69  
   70          << "message="
   71          << r.message
   72          << "\n";
   73  
   74      return out.str();
   75  }
   76  
   77  std::string
   78  TurningMotionFormatter::toJson(
   79      const TurningMotionResult& r) const
   80  {
   81      std::ostringstream out;
   82  
   83      out
   84          << std::fixed
   85          << std::setprecision(6)
   86  
   87          << "{"
   88  
   89          << "\"direction\":\""
   90          << turningDirectionToString(r.direction)
   91          << "\","
   92  
   93          << "\"status\":\""
   94          << turningMotionStatusToString(r.status)
   95          << "\","
   96  
   97          << "\"command_authorized\":"
   98          << (r.command_authorized ? "true" : "false")
   99          << ","
  100  
  101          << "\"command_sent\":"
  102          << (r.command_sent ? "true" : "false")
  103          << ","
  104  
  105          << "\"stop_sent\":"
  106          << (r.stop_sent ? "true" : "false")
  107          << ","
  108  
  109          << "\"requested_yaw_rate_rad_s\":"
  110          << r.requested_yaw_rate_rad_s
  111          << ","
  112  
  113          << "\"commanded_vyaw_rad_s\":"
  114          << r.commanded_vyaw_rad_s
  115          << ","
  116  
  117          << "\"duration_ms\":"
  118          << r.duration_ms
  119          << ","
  120  
  121          << "\"walking_mode_rpc_code\":"
  122          << r.walking_mode_rpc_code
  123          << ","
  124  
  125          << "\"move_rpc_code\":"
  126          << r.move_rpc_code
  127          << ","
  128  
  129          << "\"stop_rpc_code\":"
  130          << r.stop_rpc_code
  131          << ","
  132  
  133          << "\"prepare_mode_rpc_code\":"
  134          << r.prepare_mode_rpc_code
  135          << ","
  136  
  137          << "\"backend\":\""
  138          << r.backend
  139          << "\""
  140  
  141          << "}";
  142  
  143      return out.str();
  144  }
  145  
  146  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/turning_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;iomanip&gt; | Preprocessor directive | Applies #include &lt;iomanip&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;sstream&gt; | Preprocessor directive | Applies #include &lt;sstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | TurningMotionFormatter::toText( | Call, signature or argument list | Uses TurningMotionFormatter::toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionFormatter::toText |
| 10 | const TurningMotionResult& r) const | Statement / continuation | Contributes const TurningMotionResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::setprecision(4) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | &lt;&lt; "direction=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "direction=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;&lt; turningDirectionToString(r.direction) | Call, signature or argument list | Uses turningDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | turningDirectionToString |
| 20 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;&lt; turningMotionStatusToString(r.status) | Call, signature or argument list | Uses turningMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | turningMotionStatusToString |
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
| 38 | &lt;&lt; "requested_yaw_rate_rad_s=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "requested_yaw_rate_rad_s=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;&lt; r.requested_yaw_rate_rad_s | JSX or markup | Contributes &lt;&lt; r.requested_yaw_rate_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | &lt;&lt; "commanded_vyaw_rad_s=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commanded_vyaw_rad_s=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | &lt;&lt; r.commanded_vyaw_rad_s | JSX or markup | Contributes &lt;&lt; r.commanded_vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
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
| 62 | &lt;&lt; "prepare_mode_rpc_code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "prepare_mode_rpc_code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; r.prepare_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.prepare_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | &lt;&lt; "backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | &lt;&lt; r.message | JSX or markup | Contributes &lt;&lt; r.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | std::string | Statement / continuation | Contributes std::string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | TurningMotionFormatter::toJson( | Call, signature or argument list | Uses TurningMotionFormatter::toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionFormatter::toJson |
| 79 | const TurningMotionResult& r) const | Statement / continuation | Contributes const TurningMotionResult& r) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | std::ostringstream out; | Statement / continuation | Contributes std::ostringstream out; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | &lt;&lt; std::fixed | JSX or markup | Contributes &lt;&lt; std::fixed to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; std::setprecision(6) | Call, signature or argument list | Uses std::setprecision in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::setprecision |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | &lt;&lt; "{" | JSX or markup | Contributes &lt;&lt; "{" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | &lt;&lt; "\\"direction\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"direction\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; turningDirectionToString(r.direction) | Call, signature or argument list | Uses turningDirectionToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | turningDirectionToString |
| 91 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | &lt;&lt; "\\"status\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"status\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; turningMotionStatusToString(r.status) | Call, signature or argument list | Uses turningMotionStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | turningMotionStatusToString |
| 95 | &lt;&lt; "\\"," | JSX or markup | Contributes &lt;&lt; "\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | &lt;&lt; "\\"command_authorized\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_authorized\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; (r.command_authorized ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_authorized ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | &lt;&lt; "\\"command_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"command_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; (r.command_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.command_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 103 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | &lt;&lt; "\\"stop_sent\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_sent\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | &lt;&lt; (r.stop_sent ? "true" : "false") | JSX or markup | Contributes &lt;&lt; (r.stop_sent ? "true" : "false") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | &lt;&lt; "\\"requested_yaw_rate_rad_s\\":" | JSX or markup | Contributes &lt;&lt; "\\"requested_yaw_rate_rad_s\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; r.requested_yaw_rate_rad_s | JSX or markup | Contributes &lt;&lt; r.requested_yaw_rate_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | &lt;&lt; "\\"commanded_vyaw_rad_s\\":" | JSX or markup | Contributes &lt;&lt; "\\"commanded_vyaw_rad_s\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; r.commanded_vyaw_rad_s | JSX or markup | Contributes &lt;&lt; r.commanded_vyaw_rad_s to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | &lt;&lt; "\\"duration_ms\\":" | JSX or markup | Contributes &lt;&lt; "\\"duration_ms\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; r.duration_ms | JSX or markup | Contributes &lt;&lt; r.duration_ms to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | &lt;&lt; "\\"walking_mode_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"walking_mode_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; r.walking_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.walking_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | &lt;&lt; "\\"move_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"move_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; r.move_rpc_code | JSX or markup | Contributes &lt;&lt; r.move_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | &lt;&lt; "\\"stop_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"stop_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; r.stop_rpc_code | JSX or markup | Contributes &lt;&lt; r.stop_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | &lt;&lt; "\\"prepare_mode_rpc_code\\":" | JSX or markup | Contributes &lt;&lt; "\\"prepare_mode_rpc_code\\":" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | &lt;&lt; r.prepare_mode_rpc_code | JSX or markup | Contributes &lt;&lt; r.prepare_mode_rpc_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 | &lt;&lt; "," | JSX or markup | Contributes &lt;&lt; "," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | &lt;&lt; "\\"backend\\":\\"" | JSX or markup | Contributes &lt;&lt; "\\"backend\\":\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; r.backend | JSX or markup | Contributes &lt;&lt; r.backend to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; "\\"" | JSX or markup | Contributes &lt;&lt; "\\"" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | &lt;&lt; "}"; | JSX or markup | Contributes &lt;&lt; "}"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | return out.str(); | Control transfer | Executes return out.str(); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 144 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-78089ce2e64656"></a>

#### 10.1122 Booster_T2/src/core/turning_motion_gate.cpp

- Package and format — · cpp · mode depends on caller. 34 lines.
- Role turning motion gate — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/turning_motion_gate.hpp](part_076.md#f-7d86f5cc113118).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/turning_motion_gate.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  bool TurningMotionGate::authorized(
    6      const TurningMotionRequest& request) const
    7  {
    8      if (
    9          request.direction ==
   10          TurningDirection::STOP)
   11      {
   12          return
   13              request.enable_hardware &&
   14              request.enable_commands &&
   15              request.explicit_execute;
   16      }
   17  
   18      if (request.yaw_rate_rad_s <= 0.0F)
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
| 1 | #include "booster_t2/turning_motion_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | bool TurningMotionGate::authorized( | Call, signature or argument list | Uses TurningMotionGate::authorized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionGate::authorized |
| 6 | const TurningMotionRequest& request) const | Statement / continuation | Contributes const TurningMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | TurningDirection::STOP) | Statement / continuation | Contributes TurningDirection::STOP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | request.enable_hardware && | Statement / continuation | Contributes request.enable_hardware && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | request.enable_commands && | Statement / continuation | Contributes request.enable_commands && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | request.explicit_execute; | Statement / continuation | Contributes request.explicit_execute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | if (request.yaw_rate_rad_s &lt;= 0.0F) | Branch, loop or handler | Controls the following block with if (request.yaw_rate_rad_s &lt;= 0.0F). | Can change which calls and state updates execute. | Enclosing implementation |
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

<a id="f-9c7976cff60984"></a>

#### 10.1123 Booster_T2/src/core/turning_motion_service.cpp

- Package and format — · cpp · mode depends on caller. 16 lines.
- Role turning motion service — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_turning_motion_controller.hpp](part_076.md#f-064b641d3534a4), [Booster_T2/include/booster_t2/turning_motion_service.hpp](part_076.md#f-da2fdfcdf496f0).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/turning_motion_service.hpp"
    2  
    3  #include "booster_t2/mock_turning_motion_controller.hpp"
    4  
    5  namespace booster_t2 {
    6  
    7  TurningMotionResult
    8  TurningMotionService::executeMock(
    9      const TurningMotionRequest& request) const
   10  {
   11      MockTurningMotionController controller;
   12  
   13      return controller.execute(request);
   14  }
   15  
   16  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/turning_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_turning_motion_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_turning_motion_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | TurningMotionResult | Statement / continuation | Contributes TurningMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | TurningMotionService::executeMock( | Call, signature or argument list | Uses TurningMotionService::executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionService::executeMock |
| 9 | const TurningMotionRequest& request) const | Statement / continuation | Contributes const TurningMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | MockTurningMotionController controller; | Statement / continuation | Contributes MockTurningMotionController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | return controller.execute(request); | Control transfer | Executes return controller.execute(request); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-244e748974eb8a"></a>

#### 10.1124 Booster_T2/src/core/turning_motion_store.cpp

- Package and format — · cpp · mode depends on caller. 28 lines.
- Role turning motion store — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/turning_motion_store.hpp](part_076.md#f-d68e8180013dfb).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/turning_motion_store.hpp"
    2  
    3  namespace booster_t2 {
    4  
    5  void TurningMotionStore::update(
    6      const TurningMotionResult& result)
    7  {
    8      std::lock_guard<std::mutex> lock(mutex_);
    9  
   10      result_ = result;
   11  }
   12  
   13  TurningMotionResult
   14  TurningMotionStore::snapshot() const
   15  {
   16      std::lock_guard<std::mutex> lock(mutex_);
   17  
   18      return result_;
   19  }
   20  
   21  void TurningMotionStore::clear()
   22  {
   23      std::lock_guard<std::mutex> lock(mutex_);
   24  
   25      result_ = TurningMotionResult{};
   26  }
   27  
   28  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/turning_motion_store.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | void TurningMotionStore::update( | Call, signature or argument list | Uses TurningMotionStore::update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionStore::update |
| 6 | const TurningMotionResult& result) | Statement / continuation | Contributes const TurningMotionResult& result) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | result_ = result; | Assignment / declaration | Sets or initializes state with result_ = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | TurningMotionResult | Statement / continuation | Contributes TurningMotionResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | TurningMotionStore::snapshot() const | Call, signature or argument list | Uses TurningMotionStore::snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionStore::snapshot |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return result_; | Control transfer | Executes return result_; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | void TurningMotionStore::clear() | Call, signature or argument list | Uses TurningMotionStore::clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionStore::clear |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::lock_guard&lt;std::mutex&gt; lock(mutex_); | Call, signature or argument list | Uses lock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lock |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | result_ = TurningMotionResult{}; | Assignment / declaration | Sets or initializes state with result_ = TurningMotionResult{};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-bbce9f6c44dec1"></a>

#### 10.1125 Booster_T2/src/core/turning_motion_validator.cpp

- Package and format — · cpp · mode depends on caller. 65 lines.
- Role turning motion validator — C++ application, controllers, services or SDK integration.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/turning_motion_validator.hpp](part_076.md#f-d48d51a1c1b7e2).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include "booster_t2/turning_motion_validator.hpp"
    2  
    3  #include <cmath>
    4  
    5  namespace booster_t2 {
    6  
    7  TurningMotionValidator::
    8  TurningMotionValidator(
    9      const TurningMotionValidationLimits& limits)
   10      : limits_(limits)
   11  {
   12  }
   13  
   14  TurningMotionValidationResult
   15  TurningMotionValidator::validate(
   16      const TurningMotionRequest& request) const
   17  {
   18      TurningMotionValidationResult result;
   19  
   20      result.direction_valid =
   21          request.direction ==
   22              TurningDirection::LEFT ||
   23          request.direction ==
   24              TurningDirection::RIGHT ||
   25          request.direction ==
   26              TurningDirection::STOP;
   27  
   28      if (
   29          request.direction ==
   30          TurningDirection::STOP)
   31      {
   32          result.yaw_rate_valid =
   33              request.yaw_rate_rad_s == 0.0F;
   34  
   35          result.duration_valid = true;
   36      }
   37      else
   38      {
   39          result.yaw_rate_valid =
   40              std::isfinite(
   41                  request.yaw_rate_rad_s) &&
   42              request.yaw_rate_rad_s > 0.0F &&
   43              request.yaw_rate_rad_s <=
   44                  limits_.max_test_yaw_rate_rad_s;
   45  
   46          result.duration_valid =
   47              request.duration_ms > 0 &&
   48              request.duration_ms <=
   49                  limits_.max_test_duration_ms;
   50      }
   51  
   52      result.overall_valid =
   53          result.direction_valid &&
   54          result.yaw_rate_valid &&
   55          result.duration_valid;
   56  
   57      result.message =
   58          result.overall_valid
   59              ? "Turning motion request valid"
   60              : "Turning motion request rejected";
   61  
   62      return result;
   63  }
   64  
   65  }  // namespace booster_t2
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include "booster_t2/turning_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | namespace booster_t2 { | Type, namespace or function declaration | Introduces namespace booster_t2 {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | TurningMotionValidator:: | Statement / continuation | Contributes TurningMotionValidator:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | TurningMotionValidator( | Call, signature or argument list | Uses TurningMotionValidator in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionValidator |
| 9 | const TurningMotionValidationLimits& limits) | Statement / continuation | Contributes const TurningMotionValidationLimits& limits) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | : limits_(limits) | Call, signature or argument list | Uses limits_ in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limits_ |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | TurningMotionValidationResult | Statement / continuation | Contributes TurningMotionValidationResult to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | TurningMotionValidator::validate( | Call, signature or argument list | Uses TurningMotionValidator::validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TurningMotionValidator::validate |
| 16 | const TurningMotionRequest& request) const | Statement / continuation | Contributes const TurningMotionRequest& request) const to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | TurningMotionValidationResult result; | Statement / continuation | Contributes TurningMotionValidationResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | result.direction_valid = | Statement / continuation | Contributes result.direction_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | TurningDirection::LEFT \|\| | Statement / continuation | Contributes TurningDirection::LEFT \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | TurningDirection::RIGHT \|\| | Statement / continuation | Contributes TurningDirection::RIGHT \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | TurningDirection::STOP; | Statement / continuation | Contributes TurningDirection::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | request.direction == | Statement / continuation | Contributes request.direction == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | TurningDirection::STOP) | Statement / continuation | Contributes TurningDirection::STOP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | result.yaw_rate_valid = | Statement / continuation | Contributes result.yaw_rate_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | request.yaw_rate_rad_s == 0.0F; | Statement / continuation | Contributes request.yaw_rate_rad_s == 0.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | result.duration_valid = true; | Assignment / declaration | Sets or initializes state with result.duration_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | result.yaw_rate_valid = | Statement / continuation | Contributes result.yaw_rate_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | std::isfinite( | Call, signature or argument list | Uses std::isfinite in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::isfinite |
| 41 | request.yaw_rate_rad_s) && | Statement / continuation | Contributes request.yaw_rate_rad_s) && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | request.yaw_rate_rad_s &gt; 0.0F && | Statement / continuation | Contributes request.yaw_rate_rad_s &gt; 0.0F && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | request.yaw_rate_rad_s &lt;= | Statement / continuation | Contributes request.yaw_rate_rad_s &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | limits_.max_test_yaw_rate_rad_s; | Statement / continuation | Contributes limits_.max_test_yaw_rate_rad_s; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | result.duration_valid = | Statement / continuation | Contributes result.duration_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | request.duration_ms &gt; 0 && | Statement / continuation | Contributes request.duration_ms &gt; 0 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | request.duration_ms &lt;= | Statement / continuation | Contributes request.duration_ms &lt;= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | limits_.max_test_duration_ms; | Statement / continuation | Contributes limits_.max_test_duration_ms; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | result.overall_valid = | Statement / continuation | Contributes result.overall_valid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | result.direction_valid && | Statement / continuation | Contributes result.direction_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | result.yaw_rate_valid && | Statement / continuation | Contributes result.yaw_rate_valid && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | result.duration_valid; | Statement / continuation | Contributes result.duration_valid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | result.overall_valid | Statement / continuation | Contributes result.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | ? "Turning motion request valid" | Statement / continuation | Contributes ? "Turning motion request valid" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | : "Turning motion request rejected"; | Statement / continuation | Contributes : "Turning motion request rejected"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | return result; | Control transfer | Executes return result; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | }  // namespace booster_t2 | Statement / continuation | Contributes } // namespace booster_t2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |


### Source group tests

<a id="f-cfb4851bd4e4cb"></a>

#### 10.1126 Booster_T2/tests/check_environment.sh

- Package and format — · bash · test/development. 78 lines.
- Role check environment — Behavioral check or test support.
- Entry Bash script or sourced environment.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```bash
    1  #!/usr/bin/env bash
    2  
    3  BOOSTER_ROOT="$HOME/robot_project/booster_t2"
    4  OFFLINE_ROOT="$HOME/robot_project/offline packages"
    5  
    6  FAIL=0
    7  
    8  check_cmd()
    9  {
   10      CMD="$1"
   11  
   12      if command -v "$CMD" >/dev/null 2>&1; then
   13          echo "[PASS] $CMD"
   14      else
   15          echo "[FAIL] $CMD"
   16          FAIL=1
   17      fi
   18  }
   19  
   20  echo "============================================="
   21  echo " BOOSTER T2 ENVIRONMENT CHECK"
   22  echo "============================================="
   23  
   24  echo
   25  echo "--- OS ---"
   26  grep '^PRETTY_NAME=' /etc/os-release
   27  echo "Architecture: $(uname -m)"
   28  
   29  echo
   30  echo "--- Directories ---"
   31  
   32  if [ -d "$BOOSTER_ROOT" ]; then
   33      echo "[PASS] Booster workspace"
   34  else
   35      echo "[FAIL] Booster workspace"
   36      FAIL=1
   37  fi
   38  
   39  if [ -d "$OFFLINE_ROOT" ]; then
   40      echo "[PASS] Offline package repository"
   41  else
   42      echo "[FAIL] Offline package repository"
   43      FAIL=1
   44  fi
   45  
   46  echo
   47  echo "--- Toolchain ---"
   48  
   49  check_cmd gcc
   50  check_cmd g++
   51  check_cmd make
   52  check_cmd cmake
   53  check_cmd git
   54  check_cmd python3
   55  check_cmd pip3
   56  check_cmd pkg-config
   57  
   58  echo
   59  echo "--- Versions ---"
   60  
   61  gcc --version 2>/dev/null | head -n 1
   62  g++ --version 2>/dev/null | head -n 1
   63  cmake --version 2>/dev/null | head -n 1
   64  python3 --version 2>/dev/null
   65  git --version 2>/dev/null
   66  
   67  echo
   68  echo "============================================="
   69  
   70  if [ "$FAIL" -eq 0 ]; then
   71      echo "SECTION 01 RESULT: PASS"
   72  else
   73      echo "SECTION 01 RESULT: FAIL"
   74  fi
   75  
   76  echo "============================================="
   77  
   78  exit "$FAIL"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env bash | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | BOOSTER_ROOT="$HOME/robot_project/booster_t2" | Shell variable assignment | Sets BOOSTER_ROOT after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 4 | OFFLINE_ROOT="$HOME/robot_project/offline packages" | Shell variable assignment | Sets OFFLINE_ROOT after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | FAIL=0 | Shell variable assignment | Sets FAIL after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | check_cmd() | Shell command / continuation | Assembles or runs check_cmd(). | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | CMD="$1" | Shell variable assignment | Sets CMD after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | if command -v "$CMD" &gt;/dev/null 2&gt;&1; then | Shell control flow | Controls execution with if command -v "$CMD" &gt;/dev/null 2&gt;&1; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 13 | echo "[PASS] $CMD" | Shell command / continuation | Assembles or runs echo "[PASS] $CMD". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 14 | else | Shell control flow | Controls execution with else. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 15 | echo "[FAIL] $CMD" | Shell command / continuation | Assembles or runs echo "[FAIL] $CMD". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 16 | FAIL=1 | Shell variable assignment | Sets FAIL after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 17 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | echo "=============================================" | Shell command / continuation | Assembles or runs echo "=============================================". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 21 | echo " BOOSTER T2 ENVIRONMENT CHECK" | Shell command / continuation | Assembles or runs echo " BOOSTER T2 ENVIRONMENT CHECK". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 22 | echo "=============================================" | Shell command / continuation | Assembles or runs echo "=============================================". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | echo | Shell command / continuation | Assembles or runs echo. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 25 | echo "--- OS ---" | Shell command / continuation | Assembles or runs echo "--- OS ---". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 26 | grep '^PRETTY_NAME=' /etc/os-release | Shell command / continuation | Assembles or runs grep '^PRETTY_NAME=' /etc/os-release. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 27 | echo "Architecture: $(uname -m)" | Shell command / continuation | Assembles or runs echo "Architecture: $(uname -m)". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | echo | Shell command / continuation | Assembles or runs echo. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 30 | echo "--- Directories ---" | Shell command / continuation | Assembles or runs echo "--- Directories ---". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | if [ -d "$BOOSTER_ROOT" ]; then | Shell control flow | Controls execution with if [ -d "$BOOSTER_ROOT" ]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 33 | echo "[PASS] Booster workspace" | Shell command / continuation | Assembles or runs echo "[PASS] Booster workspace". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 34 | else | Shell control flow | Controls execution with else. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 35 | echo "[FAIL] Booster workspace" | Shell command / continuation | Assembles or runs echo "[FAIL] Booster workspace". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 36 | FAIL=1 | Shell variable assignment | Sets FAIL after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 37 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | if [ -d "$OFFLINE_ROOT" ]; then | Shell control flow | Controls execution with if [ -d "$OFFLINE_ROOT" ]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 40 | echo "[PASS] Offline package repository" | Shell command / continuation | Assembles or runs echo "[PASS] Offline package repository". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 41 | else | Shell control flow | Controls execution with else. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 42 | echo "[FAIL] Offline package repository" | Shell command / continuation | Assembles or runs echo "[FAIL] Offline package repository". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 43 | FAIL=1 | Shell variable assignment | Sets FAIL after expansion. | A later command reads the value; export controls child-process visibility. | Script arguments/environment |
| 44 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | echo | Shell command / continuation | Assembles or runs echo. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 47 | echo "--- Toolchain ---" | Shell command / continuation | Assembles or runs echo "--- Toolchain ---". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | check_cmd gcc | Shell command / continuation | Assembles or runs check_cmd gcc. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 50 | check_cmd g++ | Shell command / continuation | Assembles or runs check_cmd g++. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 51 | check_cmd make | Shell command / continuation | Assembles or runs check_cmd make. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 52 | check_cmd cmake | Shell command / continuation | Assembles or runs check_cmd cmake. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 53 | check_cmd git | Shell command / continuation | Assembles or runs check_cmd git. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 54 | check_cmd python3 | Shell command / continuation | Assembles or runs check_cmd python3. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 55 | check_cmd pip3 | Shell command / continuation | Assembles or runs check_cmd pip3. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 56 | check_cmd pkg-config | Shell command / continuation | Assembles or runs check_cmd pkg-config. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | echo | Shell command / continuation | Assembles or runs echo. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 59 | echo "--- Versions ---" | Shell command / continuation | Assembles or runs echo "--- Versions ---". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | gcc --version 2&gt;/dev/null \| head -n 1 | Shell command / continuation | Assembles or runs gcc --version 2&gt;/dev/null \| head -n 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 62 | g++ --version 2&gt;/dev/null \| head -n 1 | Shell command / continuation | Assembles or runs g++ --version 2&gt;/dev/null \| head -n 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 63 | cmake --version 2&gt;/dev/null \| head -n 1 | Shell command / continuation | Assembles or runs cmake --version 2&gt;/dev/null \| head -n 1. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 64 | python3 --version 2&gt;/dev/null | Shell command / continuation | Assembles or runs python3 --version 2&gt;/dev/null. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 65 | git --version 2&gt;/dev/null | Shell command / continuation | Assembles or runs git --version 2&gt;/dev/null. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | echo | Shell command / continuation | Assembles or runs echo. | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 68 | echo "=============================================" | Shell command / continuation | Assembles or runs echo "=============================================". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | if [ "$FAIL" -eq 0 ]; then | Shell control flow | Controls execution with if [ "$FAIL" -eq 0 ]; then. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 71 | echo "SECTION 01 RESULT: PASS" | Shell command / continuation | Assembles or runs echo "SECTION 01 RESULT: PASS". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 72 | else | Shell control flow | Controls execution with else. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 73 | echo "SECTION 01 RESULT: FAIL" | Shell command / continuation | Assembles or runs echo "SECTION 01 RESULT: FAIL". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 74 | fi | Shell control flow | Controls execution with fi. | Expansion and branch selection occur when the script runs. | Enclosing command block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | echo "=============================================" | Shell command / continuation | Assembles or runs echo "=============================================". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | exit "$FAIL" | Shell command / continuation | Assembles or runs exit "$FAIL". | Invoked from the running shell; paths, expansion and exit status matter. | Invoked executable |

<a id="f-01de8db94422e0"></a>

#### 10.1127 Booster_T2/tests/test_action_sequence.cpp

- Package and format — · cpp · test/development. 256 lines.
- Role test action sequence — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_sequence_executor.hpp](part_074.md#f-1572ee944bd55d), [Booster_T2/include/booster_t2/action_sequence_formatter.hpp](part_074.md#f-f2beaad711a6ad), [Booster_T2/include/booster_t2/action_sequence_store.hpp](part_074.md#f-b288f1de144eb0), [Booster_T2/include/booster_t2/mock_action_sequence_backend.hpp](part_075.md#f-5a974703225b92).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/action_sequence_executor.hpp"
    5  #include "booster_t2/action_sequence_formatter.hpp"
    6  #include "booster_t2/action_sequence_store.hpp"
    7  #include "booster_t2/mock_action_sequence_backend.hpp"
    8  
    9  int main()
   10  {
   11      using namespace booster_t2;
   12  
   13      const auto sequence =
   14          makeDemoActionSequence();
   15  
   16      ActionValidationRequest request;
   17  
   18      request.hardware_enabled = true;
   19      request.commands_enabled = true;
   20      request.explicit_execute = true;
   21  
   22      request.service_available = true;
   23  
   24      request.mode_known = true;
   25      request.mode_acceptable = true;
   26  
   27      request.artifact_available = true;
   28      request.trajectory_id_available = true;
   29      request.configuration_verified = true;
   30  
   31      ActionSequenceExecutor executor;
   32  
   33      /*
   34       * Successful sequence.
   35       */
   36      MockActionSequenceBackend success_backend;
   37  
   38      auto result =
   39          executor.execute(
   40              sequence,
   41              request,
   42              success_backend);
   43  
   44      if (
   45          result.status !=
   46              ActionSequenceStatus::COMPLETED ||
   47          result.completed_steps !=
   48              sequence.steps.size())
   49      {
   50          std::cerr
   51              << "[FAIL] successful sequence"
   52              << std::endl;
   53  
   54          return 1;
   55      }
   56  
   57      /*
   58       * Validation failure before execution.
   59       */
   60      auto blocked_request =
   61          request;
   62  
   63      blocked_request.explicit_execute =
   64          false;
   65  
   66      MockActionSequenceBackend blocked_backend;
   67  
   68      result =
   69          executor.execute(
   70              sequence,
   71              blocked_request,
   72              blocked_backend);
   73  
   74      if (
   75          result.status !=
   76              ActionSequenceStatus::
   77                  BLOCKED_VALIDATION ||
   78          blocked_backend.callCount() != 0)
   79      {
   80          std::cerr
   81              << "[FAIL] validation block"
   82              << std::endl;
   83  
   84          return 1;
   85      }
   86  
   87      /*
   88       * Execution failure stops later steps.
   89       */
   90      MockActionSequenceBackend failure_backend;
   91  
   92      failure_backend.setFailureStep(1);
   93  
   94      result =
   95          executor.execute(
   96              sequence,
   97              request,
   98              failure_backend);
   99  
  100      if (
  101          result.status !=
  102              ActionSequenceStatus::
  103                  FAILED_EXECUTION ||
  104          result.completed_steps != 1 ||
  105          failure_backend.callCount() != 2)
  106      {
  107          std::cerr
  108              << "[FAIL] execution failure stop"
  109              << std::endl;
  110  
  111          return 1;
  112      }
  113  
  114      /*
  115       * Timeout stops later steps.
  116       */
  117      MockActionSequenceBackend timeout_backend;
  118  
  119      timeout_backend.setTimeoutStep(1);
  120  
  121      result =
  122          executor.execute(
  123              sequence,
  124              request,
  125              timeout_backend);
  126  
  127      if (
  128          result.status !=
  129              ActionSequenceStatus::
  130                  FAILED_TIMEOUT ||
  131          result.completed_steps != 1 ||
  132          timeout_backend.callCount() != 2)
  133      {
  134          std::cerr
  135              << "[FAIL] timeout stop"
  136              << std::endl;
  137  
  138          return 1;
  139      }
  140  
  141      /*
  142       * Unsupported action is blocked.
  143       */
  144      ActionSequenceDefinition unsupported;
  145  
  146      unsupported.name =
  147          "unsupported_sequence";
  148  
  149      unsupported.steps.push_back(
  150          {
  151              "record",
  152              ExtendedAction::
  153                  RECORD_TRAJECTORY,
  154              5000,
  155              false,
  156              false,
  157              false
  158          });
  159  
  160      MockActionSequenceBackend unsupported_backend;
  161  
  162      result =
  163          executor.execute(
  164              unsupported,
  165              request,
  166              unsupported_backend);
  167  
  168      if (
  169          result.status !=
  170              ActionSequenceStatus::
  171                  BLOCKED_VALIDATION ||
  172          unsupported_backend.callCount() != 0)
  173      {
  174          std::cerr
  175              << "[FAIL] unsupported action block"
  176              << std::endl;
  177  
  178          return 1;
  179      }
  180  
  181      /*
  182       * Store and JSON.
  183       */
  184      MockActionSequenceBackend final_backend;
  185  
  186      result =
  187          executor.execute(
  188              sequence,
  189              request,
  190              final_backend);
  191  
  192      ActionSequenceStore store;
  193  
  194      store.update(result);
  195  
  196      ActionSequenceFormatter formatter;
  197  
  198      const auto json =
  199          formatter.toJson(
  200              store.snapshot());
  201  
  202      if (
  203          json.find("\"COMPLETED\"") ==
  204              std::string::npos ||
  205          json.find("\"completed_steps\":3") ==
  206              std::string::npos)
  207      {
  208          std::cerr
  209              << "[FAIL] sequence JSON"
  210              << std::endl;
  211  
  212          return 1;
  213      }
  214  
  215      std::cout
  216          << json
  217          << std::endl;
  218  
  219      std::cout
  220          << "[PASS] sequential validation"
  221          << std::endl;
  222  
  223      std::cout
  224          << "[PASS] successful 3-step sequence"
  225          << std::endl;
  226  
  227      std::cout
  228          << "[PASS] validation failure prevents execution"
  229          << std::endl;
  230  
  231      std::cout
  232          << "[PASS] execution failure stops sequence"
  233          << std::endl;
  234  
  235      std::cout
  236          << "[PASS] timeout stops sequence"
  237          << std::endl;
  238  
  239      std::cout
  240          << "[PASS] unsupported action blocked"
  241          << std::endl;
  242  
  243      std::cout
  244          << "[PASS] sequence store"
  245          << std::endl;
  246  
  247      std::cout
  248          << "[PASS] sequence JSON"
  249          << std::endl;
  250  
  251      std::cout
  252          << "[PASS] Section 26"
  253          << std::endl;
  254  
  255      return 0;
  256  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/action_sequence_executor.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_executor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/action_sequence_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/action_sequence_store.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/mock_action_sequence_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_action_sequence_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | const auto sequence = | Statement / continuation | Contributes const auto sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | makeDemoActionSequence(); | Call, signature or argument list | Uses makeDemoActionSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeDemoActionSequence |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | ActionValidationRequest request; | Statement / continuation | Contributes ActionValidationRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | request.mode_known = true; | Assignment / declaration | Sets or initializes state with request.mode_known = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | request.mode_acceptable = true; | Assignment / declaration | Sets or initializes state with request.mode_acceptable = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | request.artifact_available = true; | Assignment / declaration | Sets or initializes state with request.artifact_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | request.trajectory_id_available = true; | Assignment / declaration | Sets or initializes state with request.trajectory_id_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | request.configuration_verified = true; | Assignment / declaration | Sets or initializes state with request.configuration_verified = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | ActionSequenceExecutor executor; | Statement / continuation | Contributes ActionSequenceExecutor executor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | * Successful sequence. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | MockActionSequenceBackend success_backend; | Statement / continuation | Contributes MockActionSequenceBackend success_backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | executor.execute( | Call, signature or argument list | Uses executor.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executor.execute |
| 40 | sequence, | Statement / continuation | Contributes sequence, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | success_backend); | Statement / continuation | Contributes success_backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | ActionSequenceStatus::COMPLETED \|\| | Statement / continuation | Contributes ActionSequenceStatus::COMPLETED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | result.completed_steps != | Statement / continuation | Contributes result.completed_steps != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | sequence.steps.size()) | Call, signature or argument list | Uses sequence.steps.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | sequence.steps.size |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | &lt;&lt; "[FAIL] successful sequence" | JSX or markup | Contributes &lt;&lt; "[FAIL] successful sequence" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | * Validation failure before execution. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 60 | auto blocked_request = | Statement / continuation | Contributes auto blocked_request = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | request; | Statement / continuation | Contributes request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | blocked_request.explicit_execute = | Statement / continuation | Contributes blocked_request.explicit_execute = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | MockActionSequenceBackend blocked_backend; | Statement / continuation | Contributes MockActionSequenceBackend blocked_backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | executor.execute( | Call, signature or argument list | Uses executor.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executor.execute |
| 70 | sequence, | Statement / continuation | Contributes sequence, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | blocked_request, | Statement / continuation | Contributes blocked_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | blocked_backend); | Statement / continuation | Contributes blocked_backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 75 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | BLOCKED_VALIDATION \|\| | Statement / continuation | Contributes BLOCKED_VALIDATION \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | blocked_backend.callCount() != 0) | Call, signature or argument list | Uses blocked_backend.callCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | blocked_backend.callCount |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | &lt;&lt; "[FAIL] validation block" | JSX or markup | Contributes &lt;&lt; "[FAIL] validation block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | * Execution failure stops later steps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | MockActionSequenceBackend failure_backend; | Statement / continuation | Contributes MockActionSequenceBackend failure_backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | failure_backend.setFailureStep(1); | Call, signature or argument list | Uses failure_backend.setFailureStep in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | failure_backend.setFailureStep |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | executor.execute( | Call, signature or argument list | Uses executor.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executor.execute |
| 96 | sequence, | Statement / continuation | Contributes sequence, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | failure_backend); | Statement / continuation | Contributes failure_backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 101 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | FAILED_EXECUTION \|\| | Statement / continuation | Contributes FAILED_EXECUTION \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | result.completed_steps != 1 \|\| | Statement / continuation | Contributes result.completed_steps != 1 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | failure_backend.callCount() != 2) | Call, signature or argument list | Uses failure_backend.callCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | failure_backend.callCount |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | &lt;&lt; "[FAIL] execution failure stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] execution failure stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | * Timeout stops later steps. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | MockActionSequenceBackend timeout_backend; | Statement / continuation | Contributes MockActionSequenceBackend timeout_backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | timeout_backend.setTimeoutStep(1); | Call, signature or argument list | Uses timeout_backend.setTimeoutStep in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | timeout_backend.setTimeoutStep |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | executor.execute( | Call, signature or argument list | Uses executor.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executor.execute |
| 123 | sequence, | Statement / continuation | Contributes sequence, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | timeout_backend); | Statement / continuation | Contributes timeout_backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 128 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | FAILED_TIMEOUT \|\| | Statement / continuation | Contributes FAILED_TIMEOUT \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | result.completed_steps != 1 \|\| | Statement / continuation | Contributes result.completed_steps != 1 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | timeout_backend.callCount() != 2) | Call, signature or argument list | Uses timeout_backend.callCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | timeout_backend.callCount |
| 133 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | &lt;&lt; "[FAIL] timeout stop" | JSX or markup | Contributes &lt;&lt; "[FAIL] timeout stop" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 142 | * Unsupported action is blocked. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | ActionSequenceDefinition unsupported; | Statement / continuation | Contributes ActionSequenceDefinition unsupported; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | unsupported.name = | Statement / continuation | Contributes unsupported.name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | "unsupported_sequence"; | Statement / continuation | Contributes "unsupported_sequence"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | unsupported.steps.push_back( | Call, signature or argument list | Uses unsupported.steps.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | unsupported.steps.push_back |
| 150 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | "record", | Statement / continuation | Contributes "record", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | RECORD_TRAJECTORY, | Statement / continuation | Contributes RECORD_TRAJECTORY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | 5000, | Statement / continuation | Contributes 5000, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | MockActionSequenceBackend unsupported_backend; | Statement / continuation | Contributes MockActionSequenceBackend unsupported_backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | executor.execute( | Call, signature or argument list | Uses executor.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executor.execute |
| 164 | unsupported, | Statement / continuation | Contributes unsupported, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | unsupported_backend); | Statement / continuation | Contributes unsupported_backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 169 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | BLOCKED_VALIDATION \|\| | Statement / continuation | Contributes BLOCKED_VALIDATION \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | unsupported_backend.callCount() != 0) | Call, signature or argument list | Uses unsupported_backend.callCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | unsupported_backend.callCount |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | &lt;&lt; "[FAIL] unsupported action block" | JSX or markup | Contributes &lt;&lt; "[FAIL] unsupported action block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 182 | * Store and JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | MockActionSequenceBackend final_backend; | Statement / continuation | Contributes MockActionSequenceBackend final_backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | executor.execute( | Call, signature or argument list | Uses executor.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executor.execute |
| 188 | sequence, | Statement / continuation | Contributes sequence, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | final_backend); | Statement / continuation | Contributes final_backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | ActionSequenceStore store; | Statement / continuation | Contributes ActionSequenceStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | store.update(result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | ActionSequenceFormatter formatter; | Statement / continuation | Contributes ActionSequenceFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 200 | store.snapshot()); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 203 | json.find("\\"COMPLETED\\"") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 204 | std::string::npos \|\| | Statement / continuation | Contributes std::string::npos \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | json.find("\\"completed_steps\\":3") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 206 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | &lt;&lt; "[FAIL] sequence JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] sequence JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 213 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 217 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | &lt;&lt; "[PASS] sequential validation" | JSX or markup | Contributes &lt;&lt; "[PASS] sequential validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | &lt;&lt; "[PASS] successful 3-step sequence" | JSX or markup | Contributes &lt;&lt; "[PASS] successful 3-step sequence" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 225 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | &lt;&lt; "[PASS] validation failure prevents execution" | JSX or markup | Contributes &lt;&lt; "[PASS] validation failure prevents execution" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | &lt;&lt; "[PASS] execution failure stops sequence" | JSX or markup | Contributes &lt;&lt; "[PASS] execution failure stops sequence" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | &lt;&lt; "[PASS] timeout stops sequence" | JSX or markup | Contributes &lt;&lt; "[PASS] timeout stops sequence" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | &lt;&lt; "[PASS] unsupported action blocked" | JSX or markup | Contributes &lt;&lt; "[PASS] unsupported action blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | &lt;&lt; "[PASS] sequence store" | JSX or markup | Contributes &lt;&lt; "[PASS] sequence store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | &lt;&lt; "[PASS] sequence JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] sequence JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 249 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | &lt;&lt; "[PASS] Section 26" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 26" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 256 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f556eeb52246fe"></a>

#### 10.1128 Booster_T2/tests/test_action_validation.cpp

- Package and format — · cpp · test/development. 387 lines.
- Role test action validation — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validation_formatter.hpp](part_074.md#f-f92280cbe3eee7), [Booster_T2/include/booster_t2/action_validation_service.hpp](part_074.md#f-c82f54df7664e7), [Booster_T2/include/booster_t2/action_validation_store.hpp](part_074.md#f-b570e5d4696f58).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  #include "booster_t2/action_validation_formatter.hpp"
    4  #include "booster_t2/action_validation_service.hpp"
    5  #include "booster_t2/action_validation_store.hpp"
    6  
    7  int main()
    8  {
    9      using namespace booster_t2;
   10  
   11      ActionValidationService service;
   12  
   13      ActionValidationRequest base;
   14  
   15      base.hardware_enabled = true;
   16      base.commands_enabled = true;
   17      base.explicit_execute = true;
   18      base.service_available = true;
   19  
   20      base.mode_known = true;
   21      base.mode_acceptable = true;
   22  
   23      base.artifact_available = true;
   24      base.trajectory_id_available = true;
   25      base.configuration_verified = true;
   26  
   27      /*
   28       * T2 supported
   29       */
   30      auto getup = base;
   31  
   32      getup.action =
   33          ExtendedAction::GET_UP_V1;
   34  
   35      auto result =
   36          service.evaluate(getup);
   37  
   38      if (
   39          result.status !=
   40              ActionValidationStatus::AUTHORIZED ||
   41          !result.authorized)
   42      {
   43          std::cerr
   44              << "[FAIL] supported action authorization"
   45              << std::endl;
   46  
   47          return 1;
   48      }
   49  
   50      /*
   51       * Unsupported T2
   52       */
   53      auto record = base;
   54  
   55      record.action =
   56          ExtendedAction::RECORD_TRAJECTORY;
   57  
   58      result =
   59          service.evaluate(record);
   60  
   61      if (
   62          result.status !=
   63          ActionValidationStatus::
   64              BLOCKED_UNSUPPORTED_T2)
   65      {
   66          std::cerr
   67              << "[FAIL] unsupported T2 block"
   68              << std::endl;
   69  
   70          return 1;
   71      }
   72  
   73      /*
   74       * Project policy exclusion
   75       */
   76      auto custom_control = base;
   77  
   78      custom_control.action =
   79          ExtendedAction::
   80              UPPER_BODY_CUSTOM_CONTROL;
   81  
   82      result =
   83          service.evaluate(custom_control);
   84  
   85      if (
   86          result.status !=
   87          ActionValidationStatus::
   88              BLOCKED_POLICY)
   89      {
   90          std::cerr
   91              << "[FAIL] policy block"
   92              << std::endl;
   93  
   94          return 1;
   95      }
   96  
   97      /*
   98       * Separate dedicated section
   99       */
  100      auto gripper = base;
  101  
  102      gripper.action =
  103          ExtendedAction::GRIPPER_CONTROL;
  104  
  105      result =
  106          service.evaluate(gripper);
  107  
  108      if (
  109          result.status !=
  110          ActionValidationStatus::
  111              BLOCKED_ALREADY_COVERED)
  112      {
  113          std::cerr
  114              << "[FAIL] covered-action block"
  115              << std::endl;
  116  
  117          return 1;
  118      }
  119  
  120      /*
  121       * Execute confirmation
  122       */
  123      auto no_execute = getup;
  124  
  125      no_execute.explicit_execute = false;
  126  
  127      result =
  128          service.evaluate(no_execute);
  129  
  130      if (
  131          result.status !=
  132          ActionValidationStatus::
  133              BLOCKED_EXECUTE_NOT_CONFIRMED)
  134      {
  135          std::cerr
  136              << "[FAIL] execute gate"
  137              << std::endl;
  138  
  139          return 1;
  140      }
  141  
  142      /*
  143       * Service unavailable
  144       */
  145      auto no_service = getup;
  146  
  147      no_service.service_available = false;
  148  
  149      result =
  150          service.evaluate(no_service);
  151  
  152      if (
  153          result.status !=
  154          ActionValidationStatus::
  155              BLOCKED_SERVICE_UNAVAILABLE)
  156      {
  157          std::cerr
  158              << "[FAIL] service gate"
  159              << std::endl;
  160  
  161          return 1;
  162      }
  163  
  164      /*
  165       * Unknown mode
  166       */
  167      auto unknown_mode = getup;
  168  
  169      unknown_mode.mode_known = false;
  170  
  171      result =
  172          service.evaluate(unknown_mode);
  173  
  174      if (
  175          result.status !=
  176          ActionValidationStatus::
  177              BLOCKED_MODE_UNKNOWN)
  178      {
  179          std::cerr
  180              << "[FAIL] mode-known gate"
  181              << std::endl;
  182  
  183          return 1;
  184      }
  185  
  186      /*
  187       * Unacceptable mode
  188       */
  189      auto bad_mode = getup;
  190  
  191      bad_mode.mode_acceptable = false;
  192  
  193      result =
  194          service.evaluate(bad_mode);
  195  
  196      if (
  197          result.status !=
  198          ActionValidationStatus::
  199              BLOCKED_MODE_UNACCEPTABLE)
  200      {
  201          std::cerr
  202              << "[FAIL] acceptable-mode gate"
  203              << std::endl;
  204  
  205          return 1;
  206      }
  207  
  208      /*
  209       * Load trained trajectory needs artifact.
  210       */
  211      auto load = base;
  212  
  213      load.action =
  214          ExtendedAction::
  215              LOAD_CUSTOM_TRAINED_TRAJ;
  216  
  217      load.artifact_available = false;
  218  
  219      result =
  220          service.evaluate(load);
  221  
  222      if (
  223          result.status !=
  224          ActionValidationStatus::
  225              BLOCKED_MISSING_ARTIFACT)
  226      {
  227          std::cerr
  228              << "[FAIL] artifact gate"
  229              << std::endl;
  230  
  231          return 1;
  232      }
  233  
  234      /*
  235       * Activate needs trajectory ID.
  236       */
  237      auto activate = base;
  238  
  239      activate.action =
  240          ExtendedAction::
  241              ACTIVATE_CUSTOM_TRAINED_TRAJ;
  242  
  243      activate.trajectory_id_available = false;
  244  
  245      result =
  246          service.evaluate(activate);
  247  
  248      if (
  249          result.status !=
  250          ActionValidationStatus::
  251              BLOCKED_MISSING_TID)
  252      {
  253          std::cerr
  254              << "[FAIL] trajectory ID gate"
  255              << std::endl;
  256  
  257          return 1;
  258      }
  259  
  260      /*
  261       * Configuration-dependent action.
  262       */
  263      auto shoot = base;
  264  
  265      shoot.action =
  266          ExtendedAction::SHOOT;
  267  
  268      shoot.configuration_verified = false;
  269  
  270      result =
  271          service.evaluate(shoot);
  272  
  273      if (
  274          result.status !=
  275          ActionValidationStatus::
  276              BLOCKED_CONFIGURATION_UNVERIFIED)
  277      {
  278          std::cerr
  279              << "[FAIL] configuration verification gate"
  280              << std::endl;
  281  
  282          return 1;
  283      }
  284  
  285      /*
  286       * Fully verified configuration-dependent action.
  287       */
  288      shoot.configuration_verified = true;
  289  
  290      result =
  291          service.evaluate(shoot);
  292  
  293      if (
  294          result.status !=
  295              ActionValidationStatus::AUTHORIZED ||
  296          !result.authorized)
  297      {
  298          std::cerr
  299              << "[FAIL] verified configuration-dependent action"
  300              << std::endl;
  301  
  302          return 1;
  303      }
  304  
  305      ActionValidationStore store;
  306  
  307      store.update(result);
  308  
  309      ActionValidationFormatter formatter;
  310  
  311      const auto json =
  312          formatter.toJson(
  313              store.snapshot());
  314  
  315      if (
  316          json.find("\"AUTHORIZED\"") ==
  317              std::string::npos)
  318      {
  319          std::cerr
  320              << "[FAIL] validation JSON"
  321              << std::endl;
  322  
  323          return 1;
  324      }
  325  
  326      std::cout
  327          << json
  328          << std::endl;
  329  
  330      std::cout
  331          << "[PASS] supported T2 action authorization"
  332          << std::endl;
  333  
  334      std::cout
  335          << "[PASS] unsupported T2 block"
  336          << std::endl;
  337  
  338      std::cout
  339          << "[PASS] project-policy block"
  340          << std::endl;
  341  
  342      std::cout
  343          << "[PASS] dedicated-section block"
  344          << std::endl;
  345  
  346      std::cout
  347          << "[PASS] commands/execute gate"
  348          << std::endl;
  349  
  350      std::cout
  351          << "[PASS] service gate"
  352          << std::endl;
  353  
  354      std::cout
  355          << "[PASS] mode-known gate"
  356          << std::endl;
  357  
  358      std::cout
  359          << "[PASS] mode-acceptable gate"
  360          << std::endl;
  361  
  362      std::cout
  363          << "[PASS] trained artifact gate"
  364          << std::endl;
  365  
  366      std::cout
  367          << "[PASS] trajectory ID gate"
  368          << std::endl;
  369  
  370      std::cout
  371          << "[PASS] configuration-dependent gate"
  372          << std::endl;
  373  
  374      std::cout
  375          << "[PASS] validation store"
  376          << std::endl;
  377  
  378      std::cout
  379          << "[PASS] validation JSON"
  380          << std::endl;
  381  
  382      std::cout
  383          << "[PASS] Section 25"
  384          << std::endl;
  385  
  386      return 0;
  387  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/action_validation_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/action_validation_service.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/action_validation_store.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | ActionValidationService service; | Statement / continuation | Contributes ActionValidationService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | ActionValidationRequest base; | Statement / continuation | Contributes ActionValidationRequest base; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | base.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with base.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | base.commands_enabled = true; | Assignment / declaration | Sets or initializes state with base.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | base.explicit_execute = true; | Assignment / declaration | Sets or initializes state with base.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | base.service_available = true; | Assignment / declaration | Sets or initializes state with base.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | base.mode_known = true; | Assignment / declaration | Sets or initializes state with base.mode_known = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | base.mode_acceptable = true; | Assignment / declaration | Sets or initializes state with base.mode_acceptable = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | base.artifact_available = true; | Assignment / declaration | Sets or initializes state with base.artifact_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | base.trajectory_id_available = true; | Assignment / declaration | Sets or initializes state with base.trajectory_id_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | base.configuration_verified = true; | Assignment / declaration | Sets or initializes state with base.configuration_verified = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * T2 supported | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | auto getup = base; | Assignment / declaration | Sets or initializes state with auto getup = base;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | getup.action = | Statement / continuation | Contributes getup.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ExtendedAction::GET_UP_V1; | Statement / continuation | Contributes ExtendedAction::GET_UP_V1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | service.evaluate(getup); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | ActionValidationStatus::AUTHORIZED \|\| | Statement / continuation | Contributes ActionValidationStatus::AUTHORIZED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | !result.authorized) | Statement / continuation | Contributes !result.authorized) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;&lt; "[FAIL] supported action authorization" | JSX or markup | Contributes &lt;&lt; "[FAIL] supported action authorization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 | * Unsupported T2 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | auto record = base; | Assignment / declaration | Sets or initializes state with auto record = base;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | record.action = | Statement / continuation | Contributes record.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ExtendedAction::RECORD_TRAJECTORY; | Statement / continuation | Contributes ExtendedAction::RECORD_TRAJECTORY; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | service.evaluate(record); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | BLOCKED_UNSUPPORTED_T2) | Statement / continuation | Contributes BLOCKED_UNSUPPORTED_T2) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | &lt;&lt; "[FAIL] unsupported T2 block" | JSX or markup | Contributes &lt;&lt; "[FAIL] unsupported T2 block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | * Project policy exclusion | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | auto custom_control = base; | Assignment / declaration | Sets or initializes state with auto custom_control = base;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | custom_control.action = | Statement / continuation | Contributes custom_control.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | UPPER_BODY_CUSTOM_CONTROL; | Statement / continuation | Contributes UPPER_BODY_CUSTOM_CONTROL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | service.evaluate(custom_control); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | BLOCKED_POLICY) | Statement / continuation | Contributes BLOCKED_POLICY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | &lt;&lt; "[FAIL] policy block" | JSX or markup | Contributes &lt;&lt; "[FAIL] policy block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | * Separate dedicated section | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | auto gripper = base; | Assignment / declaration | Sets or initializes state with auto gripper = base;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | gripper.action = | Statement / continuation | Contributes gripper.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | ExtendedAction::GRIPPER_CONTROL; | Statement / continuation | Contributes ExtendedAction::GRIPPER_CONTROL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | service.evaluate(gripper); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 109 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | BLOCKED_ALREADY_COVERED) | Statement / continuation | Contributes BLOCKED_ALREADY_COVERED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | &lt;&lt; "[FAIL] covered-action block" | JSX or markup | Contributes &lt;&lt; "[FAIL] covered-action block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 | * Execute confirmation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 122 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 123 | auto no_execute = getup; | Assignment / declaration | Sets or initializes state with auto no_execute = getup;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | no_execute.explicit_execute = false; | Assignment / declaration | Sets or initializes state with no_execute.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | service.evaluate(no_execute); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 131 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | BLOCKED_EXECUTE_NOT_CONFIRMED) | Statement / continuation | Contributes BLOCKED_EXECUTE_NOT_CONFIRMED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | &lt;&lt; "[FAIL] execute gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] execute gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 137 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 140 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | * Service unavailable | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 145 | auto no_service = getup; | Assignment / declaration | Sets or initializes state with auto no_service = getup;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | no_service.service_available = false; | Assignment / declaration | Sets or initializes state with no_service.service_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | service.evaluate(no_service); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 153 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | BLOCKED_SERVICE_UNAVAILABLE) | Statement / continuation | Contributes BLOCKED_SERVICE_UNAVAILABLE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | &lt;&lt; "[FAIL] service gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] service gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 162 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 | * Unknown mode | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 166 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 167 | auto unknown_mode = getup; | Assignment / declaration | Sets or initializes state with auto unknown_mode = getup;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | unknown_mode.mode_known = false; | Assignment / declaration | Sets or initializes state with unknown_mode.mode_known = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | service.evaluate(unknown_mode); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 175 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | BLOCKED_MODE_UNKNOWN) | Statement / continuation | Contributes BLOCKED_MODE_UNKNOWN) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | &lt;&lt; "[FAIL] mode-known gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] mode-known gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 181 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 187 | * Unacceptable mode | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 188 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 189 | auto bad_mode = getup; | Assignment / declaration | Sets or initializes state with auto bad_mode = getup;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | bad_mode.mode_acceptable = false; | Assignment / declaration | Sets or initializes state with bad_mode.mode_acceptable = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | service.evaluate(bad_mode); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 197 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | BLOCKED_MODE_UNACCEPTABLE) | Statement / continuation | Contributes BLOCKED_MODE_UNACCEPTABLE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | &lt;&lt; "[FAIL] acceptable-mode gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] acceptable-mode gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 206 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | * Load trained trajectory needs artifact. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 210 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 211 | auto load = base; | Assignment / declaration | Sets or initializes state with auto load = base;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | load.action = | Statement / continuation | Contributes load.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | LOAD_CUSTOM_TRAINED_TRAJ; | Statement / continuation | Contributes LOAD_CUSTOM_TRAINED_TRAJ; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | load.artifact_available = false; | Assignment / declaration | Sets or initializes state with load.artifact_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | service.evaluate(load); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 223 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | BLOCKED_MISSING_ARTIFACT) | Statement / continuation | Contributes BLOCKED_MISSING_ARTIFACT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | &lt;&lt; "[FAIL] artifact gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] artifact gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 232 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 | * Activate needs trajectory ID. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 236 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 237 | auto activate = base; | Assignment / declaration | Sets or initializes state with auto activate = base;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | activate.action = | Statement / continuation | Contributes activate.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | ExtendedAction:: | Statement / continuation | Contributes ExtendedAction:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | ACTIVATE_CUSTOM_TRAINED_TRAJ; | Statement / continuation | Contributes ACTIVATE_CUSTOM_TRAINED_TRAJ; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | activate.trajectory_id_available = false; | Assignment / declaration | Sets or initializes state with activate.trajectory_id_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | service.evaluate(activate); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 249 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | BLOCKED_MISSING_TID) | Statement / continuation | Contributes BLOCKED_MISSING_TID) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | &lt;&lt; "[FAIL] trajectory ID gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] trajectory ID gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 255 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 258 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 261 | * Configuration-dependent action. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 263 | auto shoot = base; | Assignment / declaration | Sets or initializes state with auto shoot = base;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | shoot.action = | Statement / continuation | Contributes shoot.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | ExtendedAction::SHOOT; | Statement / continuation | Contributes ExtendedAction::SHOOT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | shoot.configuration_verified = false; | Assignment / declaration | Sets or initializes state with shoot.configuration_verified = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | service.evaluate(shoot); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 274 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | ActionValidationStatus:: | Statement / continuation | Contributes ActionValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | BLOCKED_CONFIGURATION_UNVERIFIED) | Statement / continuation | Contributes BLOCKED_CONFIGURATION_UNVERIFIED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | &lt;&lt; "[FAIL] configuration verification gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] configuration verification gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 280 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 283 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 286 | * Fully verified configuration-dependent action. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 287 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 288 | shoot.configuration_verified = true; | Assignment / declaration | Sets or initializes state with shoot.configuration_verified = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | service.evaluate(shoot); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 294 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | ActionValidationStatus::AUTHORIZED \|\| | Statement / continuation | Contributes ActionValidationStatus::AUTHORIZED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | !result.authorized) | Statement / continuation | Contributes !result.authorized) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | &lt;&lt; "[FAIL] verified configuration-dependent action" | JSX or markup | Contributes &lt;&lt; "[FAIL] verified configuration-dependent action" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 300 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 303 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | ActionValidationStore store; | Statement / continuation | Contributes ActionValidationStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 | store.update(result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | ActionValidationFormatter formatter; | Statement / continuation | Contributes ActionValidationFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 313 | store.snapshot()); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 316 | json.find("\\"AUTHORIZED\\"") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 317 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | &lt;&lt; "[FAIL] validation JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] validation JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 321 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 324 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 328 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | &lt;&lt; "[PASS] supported T2 action authorization" | JSX or markup | Contributes &lt;&lt; "[PASS] supported T2 action authorization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 332 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | &lt;&lt; "[PASS] unsupported T2 block" | JSX or markup | Contributes &lt;&lt; "[PASS] unsupported T2 block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 336 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | &lt;&lt; "[PASS] project-policy block" | JSX or markup | Contributes &lt;&lt; "[PASS] project-policy block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 340 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | &lt;&lt; "[PASS] dedicated-section block" | JSX or markup | Contributes &lt;&lt; "[PASS] dedicated-section block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 344 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 345 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 346 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | &lt;&lt; "[PASS] commands/execute gate" | JSX or markup | Contributes &lt;&lt; "[PASS] commands/execute gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 348 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | &lt;&lt; "[PASS] service gate" | JSX or markup | Contributes &lt;&lt; "[PASS] service gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 352 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | &lt;&lt; "[PASS] mode-known gate" | JSX or markup | Contributes &lt;&lt; "[PASS] mode-known gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 356 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | &lt;&lt; "[PASS] mode-acceptable gate" | JSX or markup | Contributes &lt;&lt; "[PASS] mode-acceptable gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 360 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | &lt;&lt; "[PASS] trained artifact gate" | JSX or markup | Contributes &lt;&lt; "[PASS] trained artifact gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 364 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | &lt;&lt; "[PASS] trajectory ID gate" | JSX or markup | Contributes &lt;&lt; "[PASS] trajectory ID gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 368 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | &lt;&lt; "[PASS] configuration-dependent gate" | JSX or markup | Contributes &lt;&lt; "[PASS] configuration-dependent gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 372 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | &lt;&lt; "[PASS] validation store" | JSX or markup | Contributes &lt;&lt; "[PASS] validation store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 376 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 377 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 378 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | &lt;&lt; "[PASS] validation JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] validation JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 380 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | &lt;&lt; "[PASS] Section 25" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 25" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 384 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 387 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3fadc2db05a27d"></a>

#### 10.1129 Booster_T2/tests/test_application_factory.cpp

- Package and format — · cpp · test/development. 272 lines.
- Role test application factory — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/application.hpp](part_074.md#f-c5b00b3181e157), [Booster_T2/include/booster_t2/config_loader.hpp](part_075.md#f-5bd36cbef09891).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/application.hpp"
    5  #include "booster_t2/config_loader.hpp"
    6  
    7  int main()
    8  {
    9      const std::string config_path =
   10          "../config/booster_profiles.conf";
   11  
   12      booster_t2::ConfigLoader loader;
   13  
   14      booster_t2::ApplicationFactory factory;
   15  
   16      /*
   17       * --------------------------------------------------------
   18       * MOCK
   19       * --------------------------------------------------------
   20       */
   21  
   22      booster_t2::ProfileConfig mock_config;
   23  
   24      std::string error;
   25  
   26      if (!loader.load(
   27              config_path,
   28              booster_t2::StartupProfile::MOCK,
   29              mock_config,
   30              error))
   31      {
   32          std::cerr
   33              << "[FAIL] mock config: "
   34              << error
   35              << std::endl;
   36  
   37          return 1;
   38      }
   39  
   40      auto mock =
   41          factory.create(mock_config);
   42  
   43      std::cout
   44          << "mock.status="
   45          << booster_t2::toString(mock.status)
   46          << std::endl;
   47  
   48      std::cout
   49          << "mock.message="
   50          << mock.message
   51          << std::endl;
   52  
   53      if (
   54          mock.status !=
   55          booster_t2::StartupStatus::READY)
   56      {
   57          std::cerr
   58              << "[FAIL] mock backend not READY"
   59              << std::endl;
   60  
   61          return 1;
   62      }
   63  
   64      if (!mock.robot)
   65      {
   66          std::cerr
   67              << "[FAIL] mock robot missing"
   68              << std::endl;
   69  
   70          return 1;
   71      }
   72  
   73      if (!mock.robot->isConnected())
   74      {
   75          std::cerr
   76              << "[FAIL] mock robot not connected"
   77              << std::endl;
   78  
   79          return 1;
   80      }
   81  
   82      /*
   83       * Commands exist as an interface,
   84       * but mock profile disables them.
   85       */
   86  
   87      if (!mock.command)
   88      {
   89          std::cerr
   90              << "[FAIL] mock command interface missing"
   91              << std::endl;
   92  
   93          return 1;
   94      }
   95  
   96      if (mock.command->commandsEnabled())
   97      {
   98          std::cerr
   99              << "[FAIL] mock commands unexpectedly enabled"
  100              << std::endl;
  101  
  102          return 1;
  103      }
  104  
  105      /*
  106       * --------------------------------------------------------
  107       * REAL READ-ONLY
  108       * --------------------------------------------------------
  109       */
  110  
  111      booster_t2::ProfileConfig readonly_config;
  112  
  113      error.clear();
  114  
  115      if (!loader.load(
  116              config_path,
  117              booster_t2::StartupProfile::REAL_READONLY,
  118              readonly_config,
  119              error))
  120      {
  121          std::cerr
  122              << "[FAIL] readonly config: "
  123              << error
  124              << std::endl;
  125  
  126          return 1;
  127      }
  128  
  129      auto readonly =
  130          factory.create(readonly_config);
  131  
  132      std::cout
  133          << "real-readonly.status="
  134          << booster_t2::toString(readonly.status)
  135          << std::endl;
  136  
  137      std::cout
  138          << "real-readonly.message="
  139          << readonly.message
  140          << std::endl;
  141  
  142      if (
  143          readonly.status !=
  144          booster_t2::StartupStatus::HARDWARE_PENDING)
  145      {
  146          std::cerr
  147              << "[FAIL] real-readonly must be pending"
  148              << std::endl;
  149  
  150          return 1;
  151      }
  152  
  153      if (!readonly.robot)
  154      {
  155          std::cerr
  156              << "[FAIL] readonly adapter missing"
  157              << std::endl;
  158  
  159          return 1;
  160      }
  161  
  162      if (readonly.robot->isConnected())
  163      {
  164          std::cerr
  165              << "[FAIL] readonly robot must not be connected"
  166              << std::endl;
  167  
  168          return 1;
  169      }
  170  
  171      if (!readonly.command)
  172      {
  173          std::cerr
  174              << "[FAIL] readonly command interface missing"
  175              << std::endl;
  176  
  177          return 1;
  178      }
  179  
  180      if (readonly.command->commandsEnabled())
  181      {
  182          std::cerr
  183              << "[FAIL] readonly commands enabled"
  184              << std::endl;
  185  
  186          return 1;
  187      }
  188  
  189      /*
  190       * --------------------------------------------------------
  191       * REAL COMMAND
  192       * --------------------------------------------------------
  193       */
  194  
  195      booster_t2::ProfileConfig command_config;
  196  
  197      error.clear();
  198  
  199      if (!loader.load(
  200              config_path,
  201              booster_t2::StartupProfile::REAL_COMMAND,
  202              command_config,
  203              error))
  204      {
  205          std::cerr
  206              << "[FAIL] command config: "
  207              << error
  208              << std::endl;
  209  
  210          return 1;
  211      }
  212  
  213      auto command =
  214          factory.create(command_config);
  215  
  216      std::cout
  217          << "real-command.status="
  218          << booster_t2::toString(command.status)
  219          << std::endl;
  220  
  221      std::cout
  222          << "real-command.message="
  223          << command.message
  224          << std::endl;
  225  
  226      if (
  227          command.status !=
  228          booster_t2::StartupStatus::COMMAND_PROFILE_BLOCKED)
  229      {
  230          std::cerr
  231              << "[FAIL] real-command was not blocked"
  232              << std::endl;
  233  
  234          return 1;
  235      }
  236  
  237      if (command.robot)
  238      {
  239          std::cerr
  240              << "[FAIL] real-command created hardware backend"
  241              << std::endl;
  242  
  243          return 1;
  244      }
  245  
  246      if (command.command)
  247      {
  248          std::cerr
  249              << "[FAIL] real-command exposed command interface"
  250              << std::endl;
  251  
  252          return 1;
  253      }
  254  
  255      std::cout
  256          << "[PASS] mock backend selected"
  257          << std::endl;
  258  
  259      std::cout
  260          << "[PASS] real-readonly marked hardware pending"
  261          << std::endl;
  262  
  263      std::cout
  264          << "[PASS] real-command completely blocked"
  265          << std::endl;
  266  
  267      std::cout
  268          << "[PASS] Section 05-08 application factory"
  269          << std::endl;
  270  
  271      return 0;
  272  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/application.hpp" | Preprocessor directive | Applies #include "booster_t2/application.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/config_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/config_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | const std::string config_path = | Statement / continuation | Contributes const std::string config_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | "../config/booster_profiles.conf"; | Statement / continuation | Contributes "../config/booster_profiles.conf"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | booster_t2::ConfigLoader loader; | Statement / continuation | Contributes booster_t2::ConfigLoader loader; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | booster_t2::ApplicationFactory factory; | Statement / continuation | Contributes booster_t2::ApplicationFactory factory; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | * MOCK | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | booster_t2::ProfileConfig mock_config; | Statement / continuation | Contributes booster_t2::ProfileConfig mock_config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | std::string error; | Statement / continuation | Contributes std::string error; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | if (!loader.load( | Branch, loop or handler | Controls the following block with if (!loader.load(. | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | config_path, | Statement / continuation | Contributes config_path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | booster_t2::StartupProfile::MOCK, | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | mock_config, | Statement / continuation | Contributes mock_config, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | error)) | Statement / continuation | Contributes error)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "[FAIL] mock config: " | JSX or markup | Contributes &lt;&lt; "[FAIL] mock config: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; error | JSX or markup | Contributes &lt;&lt; error to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | auto mock = | Statement / continuation | Contributes auto mock = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | factory.create(mock_config); | Call, signature or argument list | Uses factory.create in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | factory.create |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;&lt; "mock.status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mock.status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | &lt;&lt; booster_t2::toString(mock.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 46 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | &lt;&lt; "mock.message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mock.message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | &lt;&lt; mock.message | JSX or markup | Contributes &lt;&lt; mock.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | mock.status != | Statement / continuation | Contributes mock.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | booster_t2::StartupStatus::READY) | Statement / continuation | Contributes booster_t2::StartupStatus::READY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; "[FAIL] mock backend not READY" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock backend not READY" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | if (!mock.robot) | Branch, loop or handler | Controls the following block with if (!mock.robot). | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | &lt;&lt; "[FAIL] mock robot missing" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock robot missing" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | if (!mock.robot-&gt;isConnected()) | Branch, loop or handler | Controls the following block with if (!mock.robot-&gt;isConnected()). | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | &lt;&lt; "[FAIL] mock robot not connected" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock robot not connected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 77 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * Commands exist as an interface, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | * but mock profile disables them. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | if (!mock.command) | Branch, loop or handler | Controls the following block with if (!mock.command). | Can change which calls and state updates execute. | Enclosing implementation |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | &lt;&lt; "[FAIL] mock command interface missing" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock command interface missing" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | if (mock.command-&gt;commandsEnabled()) | Branch, loop or handler | Controls the following block with if (mock.command-&gt;commandsEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; "[FAIL] mock commands unexpectedly enabled" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock commands unexpectedly enabled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | * REAL READ-ONLY | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 109 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | booster_t2::ProfileConfig readonly_config; | Statement / continuation | Contributes booster_t2::ProfileConfig readonly_config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | error.clear(); | Call, signature or argument list | Uses error.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | error.clear |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | if (!loader.load( | Branch, loop or handler | Controls the following block with if (!loader.load(. | Can change which calls and state updates execute. | Enclosing implementation |
| 116 | config_path, | Statement / continuation | Contributes config_path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | booster_t2::StartupProfile::REAL_READONLY, | Statement / continuation | Contributes booster_t2::StartupProfile::REAL_READONLY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | readonly_config, | Statement / continuation | Contributes readonly_config, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | error)) | Statement / continuation | Contributes error)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | &lt;&lt; "[FAIL] readonly config: " | JSX or markup | Contributes &lt;&lt; "[FAIL] readonly config: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 | &lt;&lt; error | JSX or markup | Contributes &lt;&lt; error to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | auto readonly = | Statement / continuation | Contributes auto readonly = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | factory.create(readonly_config); | Call, signature or argument list | Uses factory.create in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | factory.create |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | &lt;&lt; "real-readonly.status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "real-readonly.status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 134 | &lt;&lt; booster_t2::toString(readonly.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 135 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | &lt;&lt; "real-readonly.message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "real-readonly.message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 139 | &lt;&lt; readonly.message | JSX or markup | Contributes &lt;&lt; readonly.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 143 | readonly.status != | Statement / continuation | Contributes readonly.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | booster_t2::StartupStatus::HARDWARE_PENDING) | Statement / continuation | Contributes booster_t2::StartupStatus::HARDWARE_PENDING) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | &lt;&lt; "[FAIL] real-readonly must be pending" | JSX or markup | Contributes &lt;&lt; "[FAIL] real-readonly must be pending" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | if (!readonly.robot) | Branch, loop or handler | Controls the following block with if (!readonly.robot). | Can change which calls and state updates execute. | Enclosing implementation |
| 154 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | &lt;&lt; "[FAIL] readonly adapter missing" | JSX or markup | Contributes &lt;&lt; "[FAIL] readonly adapter missing" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 160 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | if (readonly.robot-&gt;isConnected()) | Branch, loop or handler | Controls the following block with if (readonly.robot-&gt;isConnected()). | Can change which calls and state updates execute. | Enclosing implementation |
| 163 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | &lt;&lt; "[FAIL] readonly robot must not be connected" | JSX or markup | Contributes &lt;&lt; "[FAIL] readonly robot must not be connected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 169 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | if (!readonly.command) | Branch, loop or handler | Controls the following block with if (!readonly.command). | Can change which calls and state updates execute. | Enclosing implementation |
| 172 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | &lt;&lt; "[FAIL] readonly command interface missing" | JSX or markup | Contributes &lt;&lt; "[FAIL] readonly command interface missing" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 175 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 178 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | if (readonly.command-&gt;commandsEnabled()) | Branch, loop or handler | Controls the following block with if (readonly.command-&gt;commandsEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 181 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | &lt;&lt; "[FAIL] readonly commands enabled" | JSX or markup | Contributes &lt;&lt; "[FAIL] readonly commands enabled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 187 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 190 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | * REAL COMMAND | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | * -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | booster_t2::ProfileConfig command_config; | Statement / continuation | Contributes booster_t2::ProfileConfig command_config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | error.clear(); | Call, signature or argument list | Uses error.clear in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | error.clear |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | if (!loader.load( | Branch, loop or handler | Controls the following block with if (!loader.load(. | Can change which calls and state updates execute. | Enclosing implementation |
| 200 | config_path, | Statement / continuation | Contributes config_path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | booster_t2::StartupProfile::REAL_COMMAND, | Statement / continuation | Contributes booster_t2::StartupProfile::REAL_COMMAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | command_config, | Statement / continuation | Contributes command_config, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | error)) | Statement / continuation | Contributes error)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | &lt;&lt; "[FAIL] command config: " | JSX or markup | Contributes &lt;&lt; "[FAIL] command config: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 207 | &lt;&lt; error | JSX or markup | Contributes &lt;&lt; error to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 208 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | auto command = | Statement / continuation | Contributes auto command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | factory.create(command_config); | Call, signature or argument list | Uses factory.create in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | factory.create |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | &lt;&lt; "real-command.status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "real-command.status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 218 | &lt;&lt; booster_t2::toString(command.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 219 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 221 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | &lt;&lt; "real-command.message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "real-command.message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 223 | &lt;&lt; command.message | JSX or markup | Contributes &lt;&lt; command.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 227 | command.status != | Statement / continuation | Contributes command.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | booster_t2::StartupStatus::COMMAND_PROFILE_BLOCKED) | Statement / continuation | Contributes booster_t2::StartupStatus::COMMAND_PROFILE_BLOCKED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | &lt;&lt; "[FAIL] real-command was not blocked" | JSX or markup | Contributes &lt;&lt; "[FAIL] real-command was not blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 235 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | if (command.robot) | Branch, loop or handler | Controls the following block with if (command.robot). | Can change which calls and state updates execute. | Enclosing implementation |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | &lt;&lt; "[FAIL] real-command created hardware backend" | JSX or markup | Contributes &lt;&lt; "[FAIL] real-command created hardware backend" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 244 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | if (command.command) | Branch, loop or handler | Controls the following block with if (command.command). | Can change which calls and state updates execute. | Enclosing implementation |
| 247 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | &lt;&lt; "[FAIL] real-command exposed command interface" | JSX or markup | Contributes &lt;&lt; "[FAIL] real-command exposed command interface" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 250 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 253 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | &lt;&lt; "[PASS] mock backend selected" | JSX or markup | Contributes &lt;&lt; "[PASS] mock backend selected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 257 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | &lt;&lt; "[PASS] real-readonly marked hardware pending" | JSX or markup | Contributes &lt;&lt; "[PASS] real-readonly marked hardware pending" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | &lt;&lt; "[PASS] real-command completely blocked" | JSX or markup | Contributes &lt;&lt; "[PASS] real-command completely blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 265 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | &lt;&lt; "[PASS] Section 05-08 application factory" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 05-08 application factory" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 269 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 272 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e5063eeea990b9"></a>

#### 10.1130 Booster_T2/tests/test_application_state_machine.cpp

- Package and format — · cpp · test/development. 286 lines.
- Role test application state machine — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/application_state_formatter.hpp](part_074.md#f-296e857018250d), [Booster_T2/include/booster_t2/application_state_machine.hpp](part_074.md#f-e23360e979be6c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/application_state_machine.hpp"
    5  #include "booster_t2/application_state_formatter.hpp"
    6  
    7  
    8  using namespace booster_t2;
    9  
   10  
   11  namespace
   12  {
   13  
   14  
   15  bool Expect(
   16      bool condition,
   17      const std::string& name
   18  )
   19  {
   20      if(condition)
   21      {
   22          std::cout
   23              << "[PASS] "
   24              << name
   25              << std::endl;
   26  
   27          return true;
   28      }
   29  
   30  
   31      std::cout
   32          << "[FAIL] "
   33          << name
   34          << std::endl;
   35  
   36  
   37      return false;
   38  }
   39  
   40  
   41  }
   42  
   43  
   44  int main()
   45  {
   46      int failures = 0;
   47  
   48  
   49      ApplicationStateMachine machine;
   50  
   51  
   52      if(
   53          !Expect(
   54              machine.State() ==
   55                  ApplicationState::STARTUP,
   56              "initial STARTUP state"))
   57      {
   58          ++failures;
   59      }
   60  
   61  
   62      if(
   63          !Expect(
   64              machine.TransitionTo(
   65                  ApplicationState::IDLE,
   66                  "startup complete"),
   67              "STARTUP -> IDLE"))
   68      {
   69          ++failures;
   70      }
   71  
   72  
   73      if(
   74          !Expect(
   75              machine.TransitionTo(
   76                  ApplicationState::READY,
   77                  "application ready"),
   78              "IDLE -> READY"))
   79      {
   80          ++failures;
   81      }
   82  
   83  
   84      if(
   85          !Expect(
   86              machine.TransitionTo(
   87                  ApplicationState::ACTIVE,
   88                  "task started"),
   89              "READY -> ACTIVE"))
   90      {
   91          ++failures;
   92      }
   93  
   94  
   95      if(
   96          !Expect(
   97              machine.TransitionTo(
   98                  ApplicationState::PAUSED,
   99                  "operator pause"),
  100              "ACTIVE -> PAUSED"))
  101      {
  102          ++failures;
  103      }
  104  
  105  
  106      if(
  107          !Expect(
  108              machine.TransitionTo(
  109                  ApplicationState::ACTIVE,
  110                  "operator resume"),
  111              "PAUSED -> ACTIVE"))
  112      {
  113          ++failures;
  114      }
  115  
  116  
  117      if(
  118          !Expect(
  119              machine.TransitionTo(
  120                  ApplicationState::READY,
  121                  "task completed"),
  122              "ACTIVE -> READY"))
  123      {
  124          ++failures;
  125      }
  126  
  127  
  128      /*
  129       * READY -> PAUSED is intentionally invalid.
  130       */
  131      if(
  132          !Expect(
  133              !machine.TransitionTo(
  134                  ApplicationState::PAUSED,
  135                  "invalid transition test"),
  136              "invalid transition rejected"))
  137      {
  138          ++failures;
  139      }
  140  
  141  
  142      if(
  143          !Expect(
  144              machine.State() ==
  145                  ApplicationState::READY,
  146              "state unchanged after rejection"))
  147      {
  148          ++failures;
  149      }
  150  
  151  
  152      if(
  153          !Expect(
  154              machine.TransitionTo(
  155                  ApplicationState::ERROR,
  156                  "simulated application error"),
  157              "READY -> ERROR"))
  158      {
  159          ++failures;
  160      }
  161  
  162  
  163      if(
  164          !Expect(
  165              machine.TransitionTo(
  166                  ApplicationState::IDLE,
  167                  "error cleared"),
  168              "ERROR -> IDLE"))
  169      {
  170          ++failures;
  171      }
  172  
  173  
  174      if(
  175          !Expect(
  176              machine.TransitionTo(
  177                  ApplicationState::SHUTDOWN,
  178                  "application shutdown"),
  179              "IDLE -> SHUTDOWN"))
  180      {
  181          ++failures;
  182      }
  183  
  184  
  185      if(
  186          !Expect(
  187              machine.IsTerminal(),
  188              "SHUTDOWN terminal"))
  189      {
  190          ++failures;
  191      }
  192  
  193  
  194      if(
  195          !Expect(
  196              !machine.TransitionTo(
  197                  ApplicationState::IDLE,
  198                  "must reject transition from shutdown"),
  199              "transition from SHUTDOWN rejected"))
  200      {
  201          ++failures;
  202      }
  203  
  204  
  205      if(
  206          !Expect(
  207              !machine.History().empty(),
  208              "transition history"))
  209      {
  210          ++failures;
  211      }
  212  
  213  
  214      const std::string json =
  215          ApplicationStateFormatter::FormatState(
  216              machine);
  217  
  218  
  219      std::cout
  220          << json
  221          << std::endl;
  222  
  223  
  224      if(
  225          !Expect(
  226              json.find(
  227                  "\"state\":\"SHUTDOWN\"") !=
  228                  std::string::npos,
  229              "state JSON"))
  230      {
  231          ++failures;
  232      }
  233  
  234  
  235      if(
  236          !Expect(
  237              json.find(
  238                  "\"terminal\":true") !=
  239                  std::string::npos,
  240              "terminal JSON"))
  241      {
  242          ++failures;
  243      }
  244  
  245  
  246      /*
  247       * Reset is deliberately an explicit local application reset,
  248       * not a robot command.
  249       */
  250      if(
  251          !Expect(
  252              machine.Reset(),
  253              "application reset"))
  254      {
  255          ++failures;
  256      }
  257  
  258  
  259      if(
  260          !Expect(
  261              machine.State() ==
  262                  ApplicationState::STARTUP,
  263              "reset -> STARTUP"))
  264      {
  265          ++failures;
  266      }
  267  
  268  
  269      if(failures == 0)
  270      {
  271          std::cout
  272              << "[PASS] Section 32 application state machine"
  273              << std::endl;
  274  
  275          return 0;
  276      }
  277  
  278  
  279      std::cout
  280          << "[FAIL] Section 32 failures="
  281          << failures
  282          << std::endl;
  283  
  284  
  285      return 1;
  286  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/application_state_machine.hpp" | Preprocessor directive | Applies #include "booster_t2/application_state_machine.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/application_state_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/application_state_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | namespace | Statement / continuation | Contributes namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | bool Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 16 | bool condition, | Statement / continuation | Contributes bool condition, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | const std::string& name | Statement / continuation | Contributes const std::string& name to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | if(condition) | Branch, loop or handler | Controls the following block with if(condition). | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | &lt;&lt; "[PASS] " | JSX or markup | Contributes &lt;&lt; "[PASS] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; name | JSX or markup | Contributes &lt;&lt; name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | &lt;&lt; "[FAIL] " | JSX or markup | Contributes &lt;&lt; "[FAIL] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; name | JSX or markup | Contributes &lt;&lt; name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | int failures = 0; | Assignment / declaration | Sets or initializes state with int failures = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | ApplicationStateMachine machine; | Statement / continuation | Contributes ApplicationStateMachine machine; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 54 | machine.State() == | Call, signature or argument list | Uses machine.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.State |
| 55 | ApplicationState::STARTUP, | Statement / continuation | Contributes ApplicationState::STARTUP, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "initial STARTUP state")) | Statement / continuation | Contributes "initial STARTUP state")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 64 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 65 | ApplicationState::IDLE, | Statement / continuation | Contributes ApplicationState::IDLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | "startup complete"), | Statement / continuation | Contributes "startup complete"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | "STARTUP -&gt; IDLE")) | Statement / continuation | Contributes "STARTUP -&gt; IDLE")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 75 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 76 | ApplicationState::READY, | Statement / continuation | Contributes ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | "application ready"), | Statement / continuation | Contributes "application ready"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | "IDLE -&gt; READY")) | Statement / continuation | Contributes "IDLE -&gt; READY")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 86 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 87 | ApplicationState::ACTIVE, | Statement / continuation | Contributes ApplicationState::ACTIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | "task started"), | Statement / continuation | Contributes "task started"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | "READY -&gt; ACTIVE")) | Statement / continuation | Contributes "READY -&gt; ACTIVE")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 96 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 97 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 98 | ApplicationState::PAUSED, | Statement / continuation | Contributes ApplicationState::PAUSED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | "operator pause"), | Statement / continuation | Contributes "operator pause"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | "ACTIVE -&gt; PAUSED")) | Statement / continuation | Contributes "ACTIVE -&gt; PAUSED")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 108 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 109 | ApplicationState::ACTIVE, | Statement / continuation | Contributes ApplicationState::ACTIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | "operator resume"), | Statement / continuation | Contributes "operator resume"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | "PAUSED -&gt; ACTIVE")) | Statement / continuation | Contributes "PAUSED -&gt; ACTIVE")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 119 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 120 | ApplicationState::READY, | Statement / continuation | Contributes ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | "task completed"), | Statement / continuation | Contributes "task completed"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | "ACTIVE -&gt; READY")) | Statement / continuation | Contributes "ACTIVE -&gt; READY")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 129 | * READY -&gt; PAUSED is intentionally invalid. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 130 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 132 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 133 | !machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 134 | ApplicationState::PAUSED, | Statement / continuation | Contributes ApplicationState::PAUSED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | "invalid transition test"), | Statement / continuation | Contributes "invalid transition test"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | "invalid transition rejected")) | Statement / continuation | Contributes "invalid transition rejected")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 143 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 144 | machine.State() == | Call, signature or argument list | Uses machine.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.State |
| 145 | ApplicationState::READY, | Statement / continuation | Contributes ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | "state unchanged after rejection")) | Statement / continuation | Contributes "state unchanged after rejection")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 153 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 154 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 155 | ApplicationState::ERROR, | Statement / continuation | Contributes ApplicationState::ERROR, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | "simulated application error"), | Statement / continuation | Contributes "simulated application error"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | "READY -&gt; ERROR")) | Statement / continuation | Contributes "READY -&gt; ERROR")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 164 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 165 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 166 | ApplicationState::IDLE, | Statement / continuation | Contributes ApplicationState::IDLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | "error cleared"), | Statement / continuation | Contributes "error cleared"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | "ERROR -&gt; IDLE")) | Statement / continuation | Contributes "ERROR -&gt; IDLE")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 175 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 176 | machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 177 | ApplicationState::SHUTDOWN, | Statement / continuation | Contributes ApplicationState::SHUTDOWN, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | "application shutdown"), | Statement / continuation | Contributes "application shutdown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | "IDLE -&gt; SHUTDOWN")) | Statement / continuation | Contributes "IDLE -&gt; SHUTDOWN")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 186 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 187 | machine.IsTerminal(), | Call, signature or argument list | Uses machine.IsTerminal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.IsTerminal |
| 188 | "SHUTDOWN terminal")) | Statement / continuation | Contributes "SHUTDOWN terminal")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 195 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 196 | !machine.TransitionTo( | Call, signature or argument list | Uses machine.TransitionTo in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.TransitionTo |
| 197 | ApplicationState::IDLE, | Statement / continuation | Contributes ApplicationState::IDLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | "must reject transition from shutdown"), | Statement / continuation | Contributes "must reject transition from shutdown"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | "transition from SHUTDOWN rejected")) | Statement / continuation | Contributes "transition from SHUTDOWN rejected")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 206 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 207 | !machine.History().empty(), | Call, signature or argument list | Uses machine.History in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.History |
| 208 | "transition history")) | Statement / continuation | Contributes "transition history")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | const std::string json = | Statement / continuation | Contributes const std::string json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | ApplicationStateFormatter::FormatState( | Call, signature or argument list | Uses ApplicationStateFormatter::FormatState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ApplicationStateFormatter::FormatState |
| 216 | machine); | Statement / continuation | Contributes machine); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 225 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 226 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 227 | "\\"state\\":\\"SHUTDOWN\\"") != | Statement / continuation | Contributes "\\"state\\":\\"SHUTDOWN\\"") != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | std::string::npos, | Statement / continuation | Contributes std::string::npos, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | "state JSON")) | Statement / continuation | Contributes "state JSON")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 236 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 237 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 238 | "\\"terminal\\":true") != | Statement / continuation | Contributes "\\"terminal\\":true") != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | std::string::npos, | Statement / continuation | Contributes std::string::npos, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | "terminal JSON")) | Statement / continuation | Contributes "terminal JSON")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 247 | * Reset is deliberately an explicit local application reset, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | * not a robot command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 249 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 251 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 252 | machine.Reset(), | Call, signature or argument list | Uses machine.Reset in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.Reset |
| 253 | "application reset")) | Statement / continuation | Contributes "application reset")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 260 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 261 | machine.State() == | Call, signature or argument list | Uses machine.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | machine.State |
| 262 | ApplicationState::STARTUP, | Statement / continuation | Contributes ApplicationState::STARTUP, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | "reset -&gt; STARTUP")) | Statement / continuation | Contributes "reset -&gt; STARTUP")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | if(failures == 0) | Branch, loop or handler | Controls the following block with if(failures == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 270 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | &lt;&lt; "[PASS] Section 32 application state machine" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 32 application state machine" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 273 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 276 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | &lt;&lt; "[FAIL] Section 32 failures=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "[FAIL] Section 32 failures=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 281 | &lt;&lt; failures | JSX or markup | Contributes &lt;&lt; failures to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 282 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 286 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-8f027ab20e323c"></a>

#### 10.1131 Booster_T2/tests/test_arm_state.cpp

- Package and format — · cpp · test/development. 217 lines.
- Role test arm state — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/arm_state_formatter.hpp](part_074.md#f-7640f7f3f90aea), [Booster_T2/include/booster_t2/arm_state_monitor.hpp](part_074.md#f-8290a0820cb8df), [Booster_T2/include/booster_t2/arm_state_service.hpp](part_074.md#f-934312b0bc9e21), [Booster_T2/include/booster_t2/arm_state_store.hpp](part_074.md#f-1555367505319e), [Booster_T2/include/booster_t2/arm_state_validator.hpp](part_075.md#f-a1f5012ba642c1), [Booster_T2/include/booster_t2/mock_arm_state_source.hpp](part_075.md#f-52e40df4752307).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <limits>
    3  #include <string>
    4  
    5  #include "booster_t2/arm_state_formatter.hpp"
    6  #include "booster_t2/arm_state_monitor.hpp"
    7  #include "booster_t2/arm_state_service.hpp"
    8  #include "booster_t2/arm_state_store.hpp"
    9  #include "booster_t2/arm_state_validator.hpp"
   10  #include "booster_t2/mock_arm_state_source.hpp"
   11  
   12  int main()
   13  {
   14      booster_t2::MockArmStateSource source;
   15  
   16      booster_t2::ArmStateService service;
   17  
   18      booster_t2::ArmState state;
   19  
   20      if (!service.read(
   21              source,
   22              state))
   23      {
   24          std::cerr
   25              << "[FAIL] mock arm state read"
   26              << std::endl;
   27  
   28          return 1;
   29      }
   30  
   31      if (
   32          state.left.size() != 7 ||
   33          state.right.size() != 7)
   34      {
   35          std::cerr
   36              << "[FAIL] T2 arm joint counts"
   37              << std::endl;
   38  
   39          return 1;
   40      }
   41  
   42      if (
   43          state.left.front().joint_index != 2 ||
   44          state.left.back().joint_index != 8 ||
   45          state.right.front().joint_index != 9 ||
   46          state.right.back().joint_index != 15)
   47      {
   48          std::cerr
   49              << "[FAIL] T2 arm joint mapping"
   50              << std::endl;
   51  
   52          return 1;
   53      }
   54  
   55      if (
   56          state.left[4].name !=
   57              "LeftWristPitch" ||
   58          state.left[5].name !=
   59              "LeftWristYaw" ||
   60          state.left[6].name !=
   61              "LeftHandRoll")
   62      {
   63          std::cerr
   64              << "[FAIL] left 7-DOF wrist mapping"
   65              << std::endl;
   66  
   67          return 1;
   68      }
   69  
   70      if (
   71          state.right[4].name !=
   72              "RightWristPitch" ||
   73          state.right[5].name !=
   74              "RightWristYaw" ||
   75          state.right[6].name !=
   76              "RightHandRoll")
   77      {
   78          std::cerr
   79              << "[FAIL] right 7-DOF wrist mapping"
   80              << std::endl;
   81  
   82          return 1;
   83      }
   84  
   85      booster_t2::ArmStateValidator validator;
   86  
   87      const auto validation =
   88          validator.validate(state);
   89  
   90      if (!validation.overall_valid)
   91      {
   92          std::cerr
   93              << "[FAIL] arm state validation"
   94              << std::endl;
   95  
   96          return 1;
   97      }
   98  
   99      booster_t2::ArmStateStore store;
  100  
  101      store.update(state);
  102  
  103      const auto snapshot =
  104          store.snapshot();
  105  
  106      if (
  107          snapshot.left.size() != 7 ||
  108          snapshot.right.size() != 7)
  109      {
  110          std::cerr
  111              << "[FAIL] arm state store"
  112              << std::endl;
  113  
  114          return 1;
  115      }
  116  
  117      booster_t2::ArmStateMonitor monitor;
  118  
  119      if (
  120          monitor.evaluate(
  121              true,
  122              true,
  123              100000000ULL) !=
  124          booster_t2::ArmStateHealth::OK)
  125      {
  126          std::cerr
  127              << "[FAIL] arm freshness"
  128              << std::endl;
  129  
  130          return 1;
  131      }
  132  
  133      if (
  134          monitor.evaluate(
  135              true,
  136              true,
  137              2000000000ULL) !=
  138          booster_t2::ArmStateHealth::STALE)
  139      {
  140          std::cerr
  141              << "[FAIL] arm stale detection"
  142              << std::endl;
  143  
  144          return 1;
  145      }
  146  
  147      if (
  148          monitor.evaluate(
  149              false,
  150              false,
  151              0) !=
  152          booster_t2::ArmStateHealth::DISCONNECTED)
  153      {
  154          std::cerr
  155              << "[FAIL] arm disconnected detection"
  156              << std::endl;
  157  
  158          return 1;
  159      }
  160  
  161      auto bad =
  162          state;
  163  
  164      bad.left[0].dq =
  165          std::numeric_limits<double>::quiet_NaN();
  166  
  167      if (
  168          validator.validate(bad).overall_valid)
  169      {
  170          std::cerr
  171              << "[FAIL] non-finite arm rejection"
  172              << std::endl;
  173  
  174          return 1;
  175      }
  176  
  177      booster_t2::ArmStateFormatter formatter;
  178  
  179      const auto json =
  180          formatter.toJson(snapshot);
  181  
  182      std::cout
  183          << json
  184          << std::endl;
  185  
  186      if (
  187          json.find(
  188              "\"LeftShoulderPitch\"") ==
  189              std::string::npos ||
  190          json.find(
  191              "\"RightHandRoll\"") ==
  192              std::string::npos)
  193      {
  194          std::cerr
  195              << "[FAIL] arm JSON"
  196              << std::endl;
  197  
  198          return 1;
  199      }
  200  
  201      std::cout << "[PASS] mock arm state" << std::endl;
  202      std::cout << "[PASS] left arm 7 joints" << std::endl;
  203      std::cout << "[PASS] right arm 7 joints" << std::endl;
  204      std::cout << "[PASS] T2 arm indices 2-15" << std::endl;
  205      std::cout << "[PASS] wrist pitch/yaw included" << std::endl;
  206      std::cout << "[PASS] hand-roll included" << std::endl;
  207      std::cout << "[PASS] arm state validation" << std::endl;
  208      std::cout << "[PASS] arm state store" << std::endl;
  209      std::cout << "[PASS] freshness" << std::endl;
  210      std::cout << "[PASS] stale detection" << std::endl;
  211      std::cout << "[PASS] disconnected detection" << std::endl;
  212      std::cout << "[PASS] non-finite rejection" << std::endl;
  213      std::cout << "[PASS] arm JSON" << std::endl;
  214      std::cout << "[PASS] Section 19" << std::endl;
  215  
  216      return 0;
  217  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/arm_state_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/arm_state_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/arm_state_service.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/arm_state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/arm_state_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "booster_t2/mock_arm_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_arm_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | booster_t2::MockArmStateSource source; | Statement / continuation | Contributes booster_t2::MockArmStateSource source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | booster_t2::ArmStateService service; | Statement / continuation | Contributes booster_t2::ArmStateService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | booster_t2::ArmState state; | Statement / continuation | Contributes booster_t2::ArmState state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | if (!service.read( | Branch, loop or handler | Controls the following block with if (!service.read(. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | source, | Statement / continuation | Contributes source, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | state)) | Statement / continuation | Contributes state)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | &lt;&lt; "[FAIL] mock arm state read" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock arm state read" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | state.left.size() != 7 \|\| | Call, signature or argument list | Uses state.left.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.size |
| 33 | state.right.size() != 7) | Call, signature or argument list | Uses state.right.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.size |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | &lt;&lt; "[FAIL] T2 arm joint counts" | JSX or markup | Contributes &lt;&lt; "[FAIL] T2 arm joint counts" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | state.left.front().joint_index != 2 \|\| | Call, signature or argument list | Uses state.left.front in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.front |
| 44 | state.left.back().joint_index != 8 \|\| | Call, signature or argument list | Uses state.left.back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.left.back |
| 45 | state.right.front().joint_index != 9 \|\| | Call, signature or argument list | Uses state.right.front in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.front |
| 46 | state.right.back().joint_index != 15) | Call, signature or argument list | Uses state.right.back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.right.back |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | &lt;&lt; "[FAIL] T2 arm joint mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] T2 arm joint mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | state.left[4].name != | Statement / continuation | Contributes state.left[4].name != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "LeftWristPitch" \|\| | Statement / continuation | Contributes "LeftWristPitch" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | state.left[5].name != | Statement / continuation | Contributes state.left[5].name != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | "LeftWristYaw" \|\| | Statement / continuation | Contributes "LeftWristYaw" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | state.left[6].name != | Statement / continuation | Contributes state.left[6].name != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | "LeftHandRoll") | Statement / continuation | Contributes "LeftHandRoll") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "[FAIL] left 7-DOF wrist mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] left 7-DOF wrist mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 71 | state.right[4].name != | Statement / continuation | Contributes state.right[4].name != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | "RightWristPitch" \|\| | Statement / continuation | Contributes "RightWristPitch" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | state.right[5].name != | Statement / continuation | Contributes state.right[5].name != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | "RightWristYaw" \|\| | Statement / continuation | Contributes "RightWristYaw" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | state.right[6].name != | Statement / continuation | Contributes state.right[6].name != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | "RightHandRoll") | Statement / continuation | Contributes "RightHandRoll") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | &lt;&lt; "[FAIL] right 7-DOF wrist mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] right 7-DOF wrist mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | booster_t2::ArmStateValidator validator; | Statement / continuation | Contributes booster_t2::ArmStateValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | validator.validate(state); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | &lt;&lt; "[FAIL] arm state validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] arm state validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | booster_t2::ArmStateStore store; | Statement / continuation | Contributes booster_t2::ArmStateStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | store.update(state); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | snapshot.left.size() != 7 \|\| | Call, signature or argument list | Uses snapshot.left.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot.left.size |
| 108 | snapshot.right.size() != 7) | Call, signature or argument list | Uses snapshot.right.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | snapshot.right.size |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "[FAIL] arm state store" | JSX or markup | Contributes &lt;&lt; "[FAIL] arm state store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | booster_t2::ArmStateMonitor monitor; | Statement / continuation | Contributes booster_t2::ArmStateMonitor monitor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 120 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 121 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | 100000000ULL) != | Statement / continuation | Contributes 100000000ULL) != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | booster_t2::ArmStateHealth::OK) | Statement / continuation | Contributes booster_t2::ArmStateHealth::OK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | &lt;&lt; "[FAIL] arm freshness" | JSX or markup | Contributes &lt;&lt; "[FAIL] arm freshness" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 134 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 135 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | 2000000000ULL) != | Statement / continuation | Contributes 2000000000ULL) != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | booster_t2::ArmStateHealth::STALE) | Statement / continuation | Contributes booster_t2::ArmStateHealth::STALE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;&lt; "[FAIL] arm stale detection" | JSX or markup | Contributes &lt;&lt; "[FAIL] arm stale detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 148 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 149 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | 0) != | Statement / continuation | Contributes 0) != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | booster_t2::ArmStateHealth::DISCONNECTED) | Statement / continuation | Contributes booster_t2::ArmStateHealth::DISCONNECTED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | &lt;&lt; "[FAIL] arm disconnected detection" | JSX or markup | Contributes &lt;&lt; "[FAIL] arm disconnected detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | auto bad = | Statement / continuation | Contributes auto bad = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | state; | Statement / continuation | Contributes state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | bad.left[0].dq = | Statement / continuation | Contributes bad.left[0].dq = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | std::numeric_limits&lt;double&gt;::quiet_NaN(); | Call, signature or argument list | Uses double&gt;::quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt;::quiet_NaN |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 168 | validator.validate(bad).overall_valid) | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 169 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | &lt;&lt; "[FAIL] non-finite arm rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] non-finite arm rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 175 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | booster_t2::ArmStateFormatter formatter; | Statement / continuation | Contributes booster_t2::ArmStateFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 184 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 187 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 188 | "\\"LeftShoulderPitch\\"") == | Statement / continuation | Contributes "\\"LeftShoulderPitch\\"") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | std::string::npos \|\| | Statement / continuation | Contributes std::string::npos \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 191 | "\\"RightHandRoll\\"") == | Statement / continuation | Contributes "\\"RightHandRoll\\"") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | &lt;&lt; "[FAIL] arm JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] arm JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 199 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | std::cout &lt;&lt; "[PASS] mock arm state" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] mock arm state" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | std::cout &lt;&lt; "[PASS] left arm 7 joints" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] left arm 7 joints" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | std::cout &lt;&lt; "[PASS] right arm 7 joints" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] right arm 7 joints" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | std::cout &lt;&lt; "[PASS] T2 arm indices 2-15" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] T2 arm indices 2-15" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | std::cout &lt;&lt; "[PASS] wrist pitch/yaw included" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] wrist pitch/yaw included" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | std::cout &lt;&lt; "[PASS] hand-roll included" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] hand-roll included" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | std::cout &lt;&lt; "[PASS] arm state validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] arm state validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | std::cout &lt;&lt; "[PASS] arm state store" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] arm state store" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | std::cout &lt;&lt; "[PASS] freshness" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] freshness" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | std::cout &lt;&lt; "[PASS] stale detection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] stale detection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | std::cout &lt;&lt; "[PASS] disconnected detection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] disconnected detection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | std::cout &lt;&lt; "[PASS] arm JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] arm JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | std::cout &lt;&lt; "[PASS] Section 19" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 19" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 217 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-78b732fc4fe9d4"></a>

#### 10.1132 Booster_T2/tests/test_booster_sdk_robot.cpp

- Package and format — · cpp · test/development. 137 lines.
- Role test booster sdk robot — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_sdk_robot.hpp](part_075.md#f-b37410d3f4cd2b).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  #include "booster_t2/booster_sdk_robot.hpp"
    4  
    5  int main()
    6  {
    7      booster_t2::RobotConfig config;
    8  
    9      config.network_interface = "";
   10      config.robot_name = "";
   11      config.domain_id = 0;
   12  
   13      config.enable_hardware = false;
   14      config.enable_commands = false;
   15  
   16      booster_t2::BoosterSdkRobot robot;
   17  
   18      std::cout
   19          << "============================================================"
   20          << std::endl;
   21  
   22      std::cout
   23          << " BoosterSdkRobot compile-only test"
   24          << std::endl;
   25  
   26      std::cout
   27          << "============================================================"
   28          << std::endl;
   29  
   30      if (!robot.initialize(config))
   31      {
   32          std::cerr
   33              << "[FAIL] software-only initialization"
   34              << std::endl;
   35  
   36          return 1;
   37      }
   38  
   39      if (robot.hardwareEnabled())
   40      {
   41          std::cerr
   42              << "[FAIL] hardware must remain disabled"
   43              << std::endl;
   44  
   45          return 1;
   46      }
   47  
   48      if (robot.sdkTransportInitialized())
   49      {
   50          std::cerr
   51              << "[FAIL] DDS transport must NOT initialize"
   52              << std::endl;
   53  
   54          return 1;
   55      }
   56  
   57      if (robot.isConnected())
   58      {
   59          std::cerr
   60              << "[FAIL] robot must not report connected"
   61              << std::endl;
   62  
   63          return 1;
   64      }
   65  
   66      if (robot.commandsEnabled())
   67      {
   68          std::cerr
   69              << "[FAIL] commands must remain disabled"
   70              << std::endl;
   71  
   72          return 1;
   73      }
   74  
   75      if (robot.move(0.1, 0.0, 0.0))
   76      {
   77          std::cerr
   78              << "[FAIL] move() bypassed command gate"
   79              << std::endl;
   80  
   81          return 1;
   82      }
   83  
   84      if (robot.stop())
   85      {
   86          std::cerr
   87              << "[FAIL] stop() bypassed command gate"
   88              << std::endl;
   89  
   90          return 1;
   91      }
   92  
   93      auto state = robot.getState();
   94  
   95      std::cout
   96          << "Hardware enabled: "
   97          << robot.hardwareEnabled()
   98          << std::endl;
   99  
  100      std::cout
  101          << "DDS initialized: "
  102          << robot.sdkTransportInitialized()
  103          << std::endl;
  104  
  105      std::cout
  106          << "Connected: "
  107          << robot.isConnected()
  108          << std::endl;
  109  
  110      std::cout
  111          << "Commands enabled: "
  112          << robot.commandsEnabled()
  113          << std::endl;
  114  
  115      std::cout
  116          << "Status: "
  117          << state.status
  118          << std::endl;
  119  
  120      std::cout
  121          << "[PASS] Real Booster SDK adapter compiled"
  122          << std::endl;
  123  
  124      std::cout
  125          << "[PASS] Hardware path remained disabled"
  126          << std::endl;
  127  
  128      std::cout
  129          << "[PASS] DDS was not initialized"
  130          << std::endl;
  131  
  132      std::cout
  133          << "[PASS] Motion commands were blocked"
  134          << std::endl;
  135  
  136      return 0;
  137  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/booster_sdk_robot.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_sdk_robot.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 6 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 | booster_t2::RobotConfig config; | Statement / continuation | Contributes booster_t2::RobotConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | config.network_interface = ""; | Assignment / declaration | Sets or initializes state with config.network_interface = "";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | config.robot_name = ""; | Assignment / declaration | Sets or initializes state with config.robot_name = "";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | config.domain_id = 0; | Assignment / declaration | Sets or initializes state with config.domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | config.enable_hardware = false; | Assignment / declaration | Sets or initializes state with config.enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | config.enable_commands = false; | Assignment / declaration | Sets or initializes state with config.enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | booster_t2::BoosterSdkRobot robot; | Statement / continuation | Contributes booster_t2::BoosterSdkRobot robot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | &lt;&lt; " BoosterSdkRobot compile-only test" | JSX or markup | Contributes &lt;&lt; " BoosterSdkRobot compile-only test" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | if (!robot.initialize(config)) | Branch, loop or handler | Controls the following block with if (!robot.initialize(config)). | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "[FAIL] software-only initialization" | JSX or markup | Contributes &lt;&lt; "[FAIL] software-only initialization" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | if (robot.hardwareEnabled()) | Branch, loop or handler | Controls the following block with if (robot.hardwareEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;&lt; "[FAIL] hardware must remain disabled" | JSX or markup | Contributes &lt;&lt; "[FAIL] hardware must remain disabled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | if (robot.sdkTransportInitialized()) | Branch, loop or handler | Controls the following block with if (robot.sdkTransportInitialized()). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | &lt;&lt; "[FAIL] DDS transport must NOT initialize" | JSX or markup | Contributes &lt;&lt; "[FAIL] DDS transport must NOT initialize" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | if (robot.isConnected()) | Branch, loop or handler | Controls the following block with if (robot.isConnected()). | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | &lt;&lt; "[FAIL] robot must not report connected" | JSX or markup | Contributes &lt;&lt; "[FAIL] robot must not report connected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | if (robot.commandsEnabled()) | Branch, loop or handler | Controls the following block with if (robot.commandsEnabled()). | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &lt;&lt; "[FAIL] commands must remain disabled" | JSX or markup | Contributes &lt;&lt; "[FAIL] commands must remain disabled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | if (robot.move(0.1, 0.0, 0.0)) | Branch, loop or handler | Controls the following block with if (robot.move(0.1, 0.0, 0.0)). | Can change which calls and state updates execute. | Enclosing implementation |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | &lt;&lt; "[FAIL] move() bypassed command gate" | Call, signature or argument list | Uses move in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | move |
| 79 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | if (robot.stop()) | Branch, loop or handler | Controls the following block with if (robot.stop()). | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | &lt;&lt; "[FAIL] stop() bypassed command gate" | Call, signature or argument list | Uses stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | stop |
| 88 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | auto state = robot.getState(); | Assignment / declaration | Sets or initializes state with auto state = robot.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | &lt;&lt; "Hardware enabled: " | JSX or markup | Contributes &lt;&lt; "Hardware enabled: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; robot.hardwareEnabled() | Call, signature or argument list | Uses robot.hardwareEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot.hardwareEnabled |
| 98 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | &lt;&lt; "DDS initialized: " | JSX or markup | Contributes &lt;&lt; "DDS initialized: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; robot.sdkTransportInitialized() | Call, signature or argument list | Uses robot.sdkTransportInitialized in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot.sdkTransportInitialized |
| 103 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | &lt;&lt; "Connected: " | JSX or markup | Contributes &lt;&lt; "Connected: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; robot.isConnected() | Call, signature or argument list | Uses robot.isConnected in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot.isConnected |
| 108 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "Commands enabled: " | JSX or markup | Contributes &lt;&lt; "Commands enabled: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; robot.commandsEnabled() | Call, signature or argument list | Uses robot.commandsEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot.commandsEnabled |
| 113 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | &lt;&lt; "Status: " | JSX or markup | Contributes &lt;&lt; "Status: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; state.status | JSX or markup | Contributes &lt;&lt; state.status to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | &lt;&lt; "[PASS] Real Booster SDK adapter compiled" | JSX or markup | Contributes &lt;&lt; "[PASS] Real Booster SDK adapter compiled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | &lt;&lt; "[PASS] Hardware path remained disabled" | JSX or markup | Contributes &lt;&lt; "[PASS] Hardware path remained disabled" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | &lt;&lt; "[PASS] DDS was not initialized" | JSX or markup | Contributes &lt;&lt; "[PASS] DDS was not initialized" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 130 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | &lt;&lt; "[PASS] Motion commands were blocked" | JSX or markup | Contributes &lt;&lt; "[PASS] Motion commands were blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 137 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-efa2f76b9bd314"></a>

#### 10.1133 Booster_T2/tests/test_booster_t2_wrapper.cpp

- Package and format — · cpp · test/development. 424 lines.
- Role test booster t2 wrapper — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/booster_t2_wrapper.hpp](part_075.md#f-3993faa9c5616f), [Booster_T2/include/booster_t2/booster_t2_wrapper_formatter.hpp](part_075.md#f-f642e0f782461a).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <limits>
    3  #include <string>
    4  
    5  #include "booster_t2/booster_t2_wrapper.hpp"
    6  #include "booster_t2/booster_t2_wrapper_formatter.hpp"
    7  
    8  
    9  using namespace booster_t2;
   10  
   11  
   12  namespace
   13  {
   14  
   15  
   16  bool Expect(
   17      bool condition,
   18      const std::string& name
   19  )
   20  {
   21      if(condition)
   22      {
   23          std::cout
   24              << "[PASS] "
   25              << name
   26              << std::endl;
   27  
   28          return true;
   29      }
   30  
   31  
   32      std::cout
   33          << "[FAIL] "
   34          << name
   35          << std::endl;
   36  
   37  
   38      return false;
   39  }
   40  
   41  
   42  }
   43  
   44  
   45  int main()
   46  {
   47      int failures = 0;
   48  
   49  
   50      BoosterT2Wrapper wrapper;
   51  
   52  
   53      WrapperOperationRequest request;
   54  
   55      request.operation =
   56          WrapperOperation::LOCOMOTION;
   57  
   58  
   59      auto result =
   60          wrapper.Request(request);
   61  
   62  
   63      if(
   64          !Expect(
   65              result.code ==
   66                  WrapperResultCode::NOT_INITIALIZED,
   67              "request rejected before initialization"))
   68      {
   69          ++failures;
   70      }
   71  
   72  
   73      if(
   74          !Expect(
   75              wrapper.Initialize(
   76                  "mock-official-backend"),
   77              "wrapper initialization"))
   78      {
   79          ++failures;
   80      }
   81  
   82  
   83      if(
   84          !Expect(
   85              wrapper.ApplicationStateValue() ==
   86                  ApplicationState::IDLE,
   87              "initialization -> IDLE"))
   88      {
   89          ++failures;
   90      }
   91  
   92  
   93      WrapperCapabilities capabilities;
   94  
   95      capabilities.read_only_state = true;
   96      capabilities.posture = true;
   97      capabilities.locomotion = true;
   98      capabilities.builtin_action = true;
   99      capabilities.head = true;
  100  
  101      wrapper.SetCapabilities(
  102          capabilities);
  103  
  104  
  105      if(
  106          !Expect(
  107              wrapper.Capabilities().locomotion,
  108              "locomotion capability"))
  109      {
  110          ++failures;
  111      }
  112  
  113  
  114      request.execute = false;
  115  
  116  
  117      result =
  118          wrapper.Request(request);
  119  
  120  
  121      if(
  122          !Expect(
  123              result.code ==
  124                  WrapperResultCode::
  125                      APPLICATION_STATE_REJECTED,
  126              "non-ACTIVE operation rejection"))
  127      {
  128          ++failures;
  129      }
  130  
  131  
  132      if(
  133          !Expect(
  134              wrapper.SetApplicationState(
  135                  ApplicationState::READY,
  136                  "wrapper ready"),
  137              "IDLE -> READY"))
  138      {
  139          ++failures;
  140      }
  141  
  142  
  143      if(
  144          !Expect(
  145              wrapper.SetApplicationState(
  146                  ApplicationState::ACTIVE,
  147                  "wrapper active"),
  148              "READY -> ACTIVE"))
  149      {
  150          ++failures;
  151      }
  152  
  153  
  154      result =
  155          wrapper.Request(request);
  156  
  157  
  158      if(
  159          !Expect(
  160              result.accepted &&
  161              !result.executed &&
  162              result.code ==
  163                  WrapperResultCode::SUCCESS,
  164              "dry-run high-level request"))
  165      {
  166          ++failures;
  167      }
  168  
  169  
  170      bool backend_called = false;
  171  
  172  
  173      wrapper.SetBackend(
  174          WrapperOperation::LOCOMOTION,
  175          [&backend_called](
  176              const WrapperOperationRequest& backend_request,
  177              std::string& reason)
  178          {
  179              backend_called = true;
  180  
  181              if(
  182                  backend_request.duration_ms >
  183                  3000)
  184              {
  185                  reason =
  186                      "backend duration rejection";
  187  
  188                  return false;
  189              }
  190  
  191              reason =
  192                  "mock official backend accepted";
  193  
  194              return true;
  195          });
  196  
  197  
  198      request.execute = true;
  199      request.duration_ms = 1000;
  200  
  201  
  202      result =
  203          wrapper.Request(request);
  204  
  205  
  206      if(
  207          !Expect(
  208              result.code ==
  209                  WrapperResultCode::
  210                      EXECUTION_DISABLED &&
  211              !backend_called,
  212              "execution-disabled gate"))
  213      {
  214          ++failures;
  215      }
  216  
  217  
  218      if(
  219          !Expect(
  220              wrapper.SetExecutionEnabled(true),
  221              "execution enable"))
  222      {
  223          ++failures;
  224      }
  225  
  226  
  227      result =
  228          wrapper.Request(request);
  229  
  230  
  231      if(
  232          !Expect(
  233              result.accepted &&
  234              result.executed &&
  235              backend_called &&
  236              result.code ==
  237                  WrapperResultCode::SUCCESS,
  238              "injected backend execution"))
  239      {
  240          ++failures;
  241      }
  242  
  243  
  244      request.duration_ms = 5000;
  245  
  246  
  247      result =
  248          wrapper.Request(request);
  249  
  250  
  251      if(
  252          !Expect(
  253              result.code ==
  254                  WrapperResultCode::
  255                      BACKEND_REJECTED &&
  256              !result.executed,
  257              "backend rejection propagation"))
  258      {
  259          ++failures;
  260      }
  261  
  262  
  263      WrapperOperationRequest unavailable;
  264  
  265      unavailable.operation =
  266          WrapperOperation::GRIPPER;
  267  
  268      unavailable.execute = false;
  269  
  270  
  271      result =
  272          wrapper.Request(unavailable);
  273  
  274  
  275      if(
  276          !Expect(
  277              result.code ==
  278                  WrapperResultCode::
  279                      BACKEND_UNAVAILABLE,
  280              "capability unavailable rejection"))
  281      {
  282          ++failures;
  283      }
  284  
  285  
  286      WrapperOperationRequest invalid;
  287  
  288      invalid.operation =
  289          WrapperOperation::LOCOMOTION;
  290  
  291      invalid.value_a =
  292          std::numeric_limits<double>::quiet_NaN();
  293  
  294  
  295      result =
  296          wrapper.Request(invalid);
  297  
  298  
  299      if(
  300          !Expect(
  301              result.code ==
  302                  WrapperResultCode::
  303                      INVALID_REQUEST,
  304              "non-finite request rejection"))
  305      {
  306          ++failures;
  307      }
  308  
  309  
  310      WrapperOperationRequest stop;
  311  
  312      stop.operation =
  313          WrapperOperation::STOP;
  314  
  315      stop.execute = false;
  316  
  317  
  318      if(
  319          !wrapper.SetApplicationState(
  320              ApplicationState::READY,
  321              "task finished"))
  322      {
  323          ++failures;
  324      }
  325  
  326  
  327      result =
  328          wrapper.Request(stop);
  329  
  330  
  331      if(
  332          !Expect(
  333              result.accepted &&
  334              !result.executed,
  335              "STOP dry-run allowed outside ACTIVE"))
  336      {
  337          ++failures;
  338      }
  339  
  340  
  341      const auto status =
  342          wrapper.Status();
  343  
  344  
  345      const auto status_json =
  346          BoosterT2WrapperFormatter::
  347              FormatStatus(status);
  348  
  349  
  350      const auto capability_json =
  351          BoosterT2WrapperFormatter::
  352              FormatCapabilities(
  353                  wrapper.Capabilities());
  354  
  355  
  356      const auto result_json =
  357          BoosterT2WrapperFormatter::
  358              FormatResult(result);
  359  
  360  
  361      std::cout
  362          << status_json
  363          << std::endl;
  364  
  365  
  366      std::cout
  367          << capability_json
  368          << std::endl;
  369  
  370  
  371      std::cout
  372          << result_json
  373          << std::endl;
  374  
  375  
  376      if(
  377          !Expect(
  378              status_json.find(
  379                  "\"initialized\":true") !=
  380                  std::string::npos,
  381              "status JSON"))
  382      {
  383          ++failures;
  384      }
  385  
  386  
  387      if(
  388          !Expect(
  389              capability_json.find(
  390                  "\"locomotion\":true") !=
  391                  std::string::npos,
  392              "capability JSON"))
  393      {
  394          ++failures;
  395      }
  396  
  397  
  398      if(
  399          !Expect(
  400              !wrapper.History().empty(),
  401              "operation history"))
  402      {
  403          ++failures;
  404      }
  405  
  406  
  407      if(failures == 0)
  408      {
  409          std::cout
  410              << "[PASS] Section 33 reusable wrapper"
  411              << std::endl;
  412  
  413          return 0;
  414      }
  415  
  416  
  417      std::cout
  418          << "[FAIL] Section 33 failures="
  419          << failures
  420          << std::endl;
  421  
  422  
  423      return 1;
  424  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/booster_t2_wrapper.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/booster_t2_wrapper_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/booster_t2_wrapper_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | namespace | Statement / continuation | Contributes namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | bool Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 17 | bool condition, | Statement / continuation | Contributes bool condition, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | const std::string& name | Statement / continuation | Contributes const std::string& name to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | if(condition) | Branch, loop or handler | Controls the following block with if(condition). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | &lt;&lt; "[PASS] " | JSX or markup | Contributes &lt;&lt; "[PASS] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; name | JSX or markup | Contributes &lt;&lt; name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "[FAIL] " | JSX or markup | Contributes &lt;&lt; "[FAIL] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; name | JSX or markup | Contributes &lt;&lt; name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | int failures = 0; | Assignment / declaration | Sets or initializes state with int failures = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | BoosterT2Wrapper wrapper; | Statement / continuation | Contributes BoosterT2Wrapper wrapper; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | WrapperOperationRequest request; | Statement / continuation | Contributes WrapperOperationRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | request.operation = | Statement / continuation | Contributes request.operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | WrapperOperation::LOCOMOTION; | Statement / continuation | Contributes WrapperOperation::LOCOMOTION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | wrapper.Request(request); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 65 | result.code == | Statement / continuation | Contributes result.code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | WrapperResultCode::NOT_INITIALIZED, | Statement / continuation | Contributes WrapperResultCode::NOT_INITIALIZED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | "request rejected before initialization")) | Statement / continuation | Contributes "request rejected before initialization")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 74 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 75 | wrapper.Initialize( | Call, signature or argument list | Uses wrapper.Initialize in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Initialize |
| 76 | "mock-official-backend"), | Statement / continuation | Contributes "mock-official-backend"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | "wrapper initialization")) | Statement / continuation | Contributes "wrapper initialization")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 84 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 85 | wrapper.ApplicationStateValue() == | Call, signature or argument list | Uses wrapper.ApplicationStateValue in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.ApplicationStateValue |
| 86 | ApplicationState::IDLE, | Statement / continuation | Contributes ApplicationState::IDLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | "initialization -&gt; IDLE")) | Statement / continuation | Contributes "initialization -&gt; IDLE")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | WrapperCapabilities capabilities; | Statement / continuation | Contributes WrapperCapabilities capabilities; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | capabilities.read_only_state = true; | Assignment / declaration | Sets or initializes state with capabilities.read_only_state = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | capabilities.posture = true; | Assignment / declaration | Sets or initializes state with capabilities.posture = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | capabilities.locomotion = true; | Assignment / declaration | Sets or initializes state with capabilities.locomotion = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | capabilities.builtin_action = true; | Assignment / declaration | Sets or initializes state with capabilities.builtin_action = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | capabilities.head = true; | Assignment / declaration | Sets or initializes state with capabilities.head = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | wrapper.SetCapabilities( | Call, signature or argument list | Uses wrapper.SetCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetCapabilities |
| 102 | capabilities); | Statement / continuation | Contributes capabilities); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 106 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 107 | wrapper.Capabilities().locomotion, | Call, signature or argument list | Uses wrapper.Capabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Capabilities |
| 108 | "locomotion capability")) | Statement / continuation | Contributes "locomotion capability")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | request.execute = false; | Assignment / declaration | Sets or initializes state with request.execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | wrapper.Request(request); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 122 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 123 | result.code == | Statement / continuation | Contributes result.code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | APPLICATION_STATE_REJECTED, | Statement / continuation | Contributes APPLICATION_STATE_REJECTED, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | "non-ACTIVE operation rejection")) | Statement / continuation | Contributes "non-ACTIVE operation rejection")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 133 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 134 | wrapper.SetApplicationState( | Call, signature or argument list | Uses wrapper.SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetApplicationState |
| 135 | ApplicationState::READY, | Statement / continuation | Contributes ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | "wrapper ready"), | Statement / continuation | Contributes "wrapper ready"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | "IDLE -&gt; READY")) | Statement / continuation | Contributes "IDLE -&gt; READY")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 144 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 145 | wrapper.SetApplicationState( | Call, signature or argument list | Uses wrapper.SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetApplicationState |
| 146 | ApplicationState::ACTIVE, | Statement / continuation | Contributes ApplicationState::ACTIVE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | "wrapper active"), | Statement / continuation | Contributes "wrapper active"), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | "READY -&gt; ACTIVE")) | Statement / continuation | Contributes "READY -&gt; ACTIVE")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | wrapper.Request(request); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 159 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 160 | result.accepted && | Statement / continuation | Contributes result.accepted && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | !result.executed && | Statement / continuation | Contributes !result.executed && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | result.code == | Statement / continuation | Contributes result.code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | WrapperResultCode::SUCCESS, | Statement / continuation | Contributes WrapperResultCode::SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | "dry-run high-level request")) | Statement / continuation | Contributes "dry-run high-level request")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | bool backend_called = false; | Assignment / declaration | Sets or initializes state with bool backend_called = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | wrapper.SetBackend( | Call, signature or argument list | Uses wrapper.SetBackend in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetBackend |
| 174 | WrapperOperation::LOCOMOTION, | Statement / continuation | Contributes WrapperOperation::LOCOMOTION, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | [&backend_called]( | Statement / continuation | Contributes [&backend_called]( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | const WrapperOperationRequest& backend_request, | Statement / continuation | Contributes const WrapperOperationRequest& backend_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | std::string& reason) | Statement / continuation | Contributes std::string& reason) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | backend_called = true; | Assignment / declaration | Sets or initializes state with backend_called = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 182 | backend_request.duration_ms &gt; | Statement / continuation | Contributes backend_request.duration_ms &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | 3000) | Statement / continuation | Contributes 3000) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | "backend duration rejection"; | Statement / continuation | Contributes "backend duration rejection"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | return false; | Control transfer | Executes return false; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 189 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | reason = | Statement / continuation | Contributes reason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | "mock official backend accepted"; | Statement / continuation | Contributes "mock official backend accepted"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | return true; | Control transfer | Executes return true; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 195 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | request.execute = true; | Assignment / declaration | Sets or initializes state with request.execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 199 | request.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with request.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | wrapper.Request(request); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 207 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 208 | result.code == | Statement / continuation | Contributes result.code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | EXECUTION_DISABLED && | Statement / continuation | Contributes EXECUTION_DISABLED && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | !backend_called, | Statement / continuation | Contributes !backend_called, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | "execution-disabled gate")) | Statement / continuation | Contributes "execution-disabled gate")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 219 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 220 | wrapper.SetExecutionEnabled(true), | Call, signature or argument list | Uses wrapper.SetExecutionEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetExecutionEnabled |
| 221 | "execution enable")) | Statement / continuation | Contributes "execution enable")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | wrapper.Request(request); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 232 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 233 | result.accepted && | Statement / continuation | Contributes result.accepted && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | result.executed && | Statement / continuation | Contributes result.executed && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | backend_called && | Statement / continuation | Contributes backend_called && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | result.code == | Statement / continuation | Contributes result.code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | WrapperResultCode::SUCCESS, | Statement / continuation | Contributes WrapperResultCode::SUCCESS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | "injected backend execution")) | Statement / continuation | Contributes "injected backend execution")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | request.duration_ms = 5000; | Assignment / declaration | Sets or initializes state with request.duration_ms = 5000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | wrapper.Request(request); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 252 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 253 | result.code == | Statement / continuation | Contributes result.code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | BACKEND_REJECTED && | Statement / continuation | Contributes BACKEND_REJECTED && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | !result.executed, | Statement / continuation | Contributes !result.executed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | "backend rejection propagation")) | Statement / continuation | Contributes "backend rejection propagation")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | WrapperOperationRequest unavailable; | Statement / continuation | Contributes WrapperOperationRequest unavailable; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | unavailable.operation = | Statement / continuation | Contributes unavailable.operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | WrapperOperation::GRIPPER; | Statement / continuation | Contributes WrapperOperation::GRIPPER; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | unavailable.execute = false; | Assignment / declaration | Sets or initializes state with unavailable.execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | wrapper.Request(unavailable); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 276 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 277 | result.code == | Statement / continuation | Contributes result.code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | BACKEND_UNAVAILABLE, | Statement / continuation | Contributes BACKEND_UNAVAILABLE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | "capability unavailable rejection")) | Statement / continuation | Contributes "capability unavailable rejection")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 282 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | WrapperOperationRequest invalid; | Statement / continuation | Contributes WrapperOperationRequest invalid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | invalid.operation = | Statement / continuation | Contributes invalid.operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | WrapperOperation::LOCOMOTION; | Statement / continuation | Contributes WrapperOperation::LOCOMOTION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | invalid.value_a = | Statement / continuation | Contributes invalid.value_a = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | std::numeric_limits&lt;double&gt;::quiet_NaN(); | Call, signature or argument list | Uses double&gt;::quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt;::quiet_NaN |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | wrapper.Request(invalid); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 300 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 301 | result.code == | Statement / continuation | Contributes result.code == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | WrapperResultCode:: | Statement / continuation | Contributes WrapperResultCode:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | INVALID_REQUEST, | Statement / continuation | Contributes INVALID_REQUEST, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | "non-finite request rejection")) | Statement / continuation | Contributes "non-finite request rejection")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | WrapperOperationRequest stop; | Statement / continuation | Contributes WrapperOperationRequest stop; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | stop.operation = | Statement / continuation | Contributes stop.operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | WrapperOperation::STOP; | Statement / continuation | Contributes WrapperOperation::STOP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | stop.execute = false; | Assignment / declaration | Sets or initializes state with stop.execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 319 | !wrapper.SetApplicationState( | Call, signature or argument list | Uses wrapper.SetApplicationState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.SetApplicationState |
| 320 | ApplicationState::READY, | Statement / continuation | Contributes ApplicationState::READY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | "task finished")) | Statement / continuation | Contributes "task finished")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | result = | Statement / continuation | Contributes result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | wrapper.Request(stop); | Call, signature or argument list | Uses wrapper.Request in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Request |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 332 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 333 | result.accepted && | Statement / continuation | Contributes result.accepted && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | !result.executed, | Statement / continuation | Contributes !result.executed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | "STOP dry-run allowed outside ACTIVE")) | Statement / continuation | Contributes "STOP dry-run allowed outside ACTIVE")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | const auto status = | Statement / continuation | Contributes const auto status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | wrapper.Status(); | Call, signature or argument list | Uses wrapper.Status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Status |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | const auto status_json = | Statement / continuation | Contributes const auto status_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | BoosterT2WrapperFormatter:: | Statement / continuation | Contributes BoosterT2WrapperFormatter:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | FormatStatus(status); | Call, signature or argument list | Uses FormatStatus in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatStatus |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | const auto capability_json = | Statement / continuation | Contributes const auto capability_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | BoosterT2WrapperFormatter:: | Statement / continuation | Contributes BoosterT2WrapperFormatter:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | FormatCapabilities( | Call, signature or argument list | Uses FormatCapabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatCapabilities |
| 353 | wrapper.Capabilities()); | Call, signature or argument list | Uses wrapper.Capabilities in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.Capabilities |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | const auto result_json = | Statement / continuation | Contributes const auto result_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | BoosterT2WrapperFormatter:: | Statement / continuation | Contributes BoosterT2WrapperFormatter:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | FormatResult(result); | Call, signature or argument list | Uses FormatResult in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | FormatResult |
| 359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | &lt;&lt; status_json | JSX or markup | Contributes &lt;&lt; status_json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 363 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | &lt;&lt; capability_json | JSX or markup | Contributes &lt;&lt; capability_json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 368 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 369 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | &lt;&lt; result_json | JSX or markup | Contributes &lt;&lt; result_json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 373 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 376 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 377 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 378 | status_json.find( | Call, signature or argument list | Uses status_json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | status_json.find |
| 379 | "\\"initialized\\":true") != | Statement / continuation | Contributes "\\"initialized\\":true") != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | std::string::npos, | Statement / continuation | Contributes std::string::npos, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | "status JSON")) | Statement / continuation | Contributes "status JSON")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 383 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 388 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 389 | capability_json.find( | Call, signature or argument list | Uses capability_json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | capability_json.find |
| 390 | "\\"locomotion\\":true") != | Statement / continuation | Contributes "\\"locomotion\\":true") != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | std::string::npos, | Statement / continuation | Contributes std::string::npos, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | "capability JSON")) | Statement / continuation | Contributes "capability JSON")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 394 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 398 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 399 | !Expect( | Call, signature or argument list | Uses Expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Expect |
| 400 | !wrapper.History().empty(), | Call, signature or argument list | Uses wrapper.History in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | wrapper.History |
| 401 | "operation history")) | Statement / continuation | Contributes "operation history")) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 403 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 404 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 | if(failures == 0) | Branch, loop or handler | Controls the following block with if(failures == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 408 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 409 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | &lt;&lt; "[PASS] Section 33 reusable wrapper" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 33 reusable wrapper" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 411 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 414 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 418 | &lt;&lt; "[FAIL] Section 33 failures=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "[FAIL] Section 33 failures=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 419 | &lt;&lt; failures | JSX or markup | Contributes &lt;&lt; failures to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 420 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 424 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b9cfb4de96fa28"></a>

#### 10.1134 Booster_T2/tests/test_builtin_action.cpp

- Package and format — · cpp · test/development. 124 lines.
- Role test builtin action — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/builtin_action_formatter.hpp](part_075.md#f-7d66c2d83c3f25), [Booster_T2/include/booster_t2/builtin_action_gate.hpp](part_075.md#f-1b20d6874bbb56), [Booster_T2/include/booster_t2/builtin_action_service.hpp](part_075.md#f-1b9ec43d2fd040), [Booster_T2/include/booster_t2/builtin_action_store.hpp](part_075.md#f-73941afd3bb083), [Booster_T2/include/booster_t2/mock_builtin_action_controller.hpp](part_075.md#f-fca04a407e59f9).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/builtin_action_formatter.hpp"
    5  #include "booster_t2/builtin_action_gate.hpp"
    6  #include "booster_t2/builtin_action_service.hpp"
    7  #include "booster_t2/builtin_action_store.hpp"
    8  #include "booster_t2/mock_builtin_action_controller.hpp"
    9  
   10  int main()
   11  {
   12      booster_t2::BuiltinActionGate gate;
   13  
   14      booster_t2::BuiltinActionRequest blocked;
   15  
   16      blocked.type =
   17          booster_t2::BuiltinActionType::WAVE_HAND;
   18  
   19      blocked.enable_hardware = true;
   20      blocked.enable_commands = true;
   21      blocked.explicit_execute = false;
   22  
   23      if (gate.authorize(blocked))
   24      {
   25          std::cerr
   26              << "[FAIL] explicit execute gate"
   27              << std::endl;
   28  
   29          return 1;
   30      }
   31  
   32      booster_t2::MockBuiltinActionController controller;
   33      booster_t2::BuiltinActionService service;
   34  
   35      const booster_t2::BuiltinActionType actions[] = {
   36          booster_t2::BuiltinActionType::WAVE_HAND,
   37          booster_t2::BuiltinActionType::HANDSHAKE,
   38          booster_t2::BuiltinActionType::HAND_ON_CHEST_GREETING,
   39          booster_t2::BuiltinActionType::BOW_AND_ARROW,
   40          booster_t2::BuiltinActionType::CHARLESTON_DANCE
   41      };
   42  
   43      booster_t2::BuiltinActionResult last;
   44  
   45      for (const auto action : actions)
   46      {
   47          booster_t2::BuiltinActionRequest req;
   48  
   49          req.type = action;
   50          req.enable_hardware = true;
   51          req.enable_commands = true;
   52          req.explicit_execute = true;
   53  
   54          const auto result =
   55              service.execute(
   56                  controller,
   57                  req);
   58  
   59          if (
   60              result.status !=
   61                  booster_t2::BuiltinActionStatus::SUCCESS ||
   62              !result.sent)
   63          {
   64              std::cerr
   65                  << "[FAIL] mock action "
   66                  << booster_t2::builtinActionTypeToString(action)
   67                  << std::endl;
   68  
   69              return 1;
   70          }
   71  
   72          last = result;
   73      }
   74  
   75      booster_t2::BuiltinActionStore store;
   76  
   77      store.update(last);
   78  
   79      const auto snapshot =
   80          store.snapshot();
   81  
   82      if (
   83          snapshot.type !=
   84          booster_t2::BuiltinActionType::CHARLESTON_DANCE)
   85      {
   86          std::cerr
   87              << "[FAIL] built-in action store"
   88              << std::endl;
   89  
   90          return 1;
   91      }
   92  
   93      booster_t2::BuiltinActionFormatter formatter;
   94  
   95      const auto json =
   96          formatter.toJson(snapshot);
   97  
   98      if (
   99          json.find("CHARLESTON_DANCE") ==
  100          std::string::npos)
  101      {
  102          std::cerr
  103              << "[FAIL] built-in action JSON"
  104              << std::endl;
  105  
  106          return 1;
  107      }
  108  
  109      std::cout
  110          << json
  111          << std::endl;
  112  
  113      std::cout << "[PASS] explicit execute gate" << std::endl;
  114      std::cout << "[PASS] WaveHand model" << std::endl;
  115      std::cout << "[PASS] Handshake model" << std::endl;
  116      std::cout << "[PASS] HandOnChestGreeting model" << std::endl;
  117      std::cout << "[PASS] BowAndArrow model" << std::endl;
  118      std::cout << "[PASS] CharlestonDance model" << std::endl;
  119      std::cout << "[PASS] built-in action store" << std::endl;
  120      std::cout << "[PASS] built-in action JSON" << std::endl;
  121      std::cout << "[PASS] Section 20" << std::endl;
  122  
  123      return 0;
  124  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/builtin_action_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/builtin_action_gate.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_gate.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/builtin_action_service.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/builtin_action_store.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/mock_builtin_action_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_builtin_action_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | booster_t2::BuiltinActionGate gate; | Statement / continuation | Contributes booster_t2::BuiltinActionGate gate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | booster_t2::BuiltinActionRequest blocked; | Statement / continuation | Contributes booster_t2::BuiltinActionRequest blocked; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | blocked.type = | Statement / continuation | Contributes blocked.type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | booster_t2::BuiltinActionType::WAVE_HAND; | Statement / continuation | Contributes booster_t2::BuiltinActionType::WAVE_HAND; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | blocked.enable_hardware = true; | Assignment / declaration | Sets or initializes state with blocked.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | blocked.enable_commands = true; | Assignment / declaration | Sets or initializes state with blocked.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | blocked.explicit_execute = false; | Assignment / declaration | Sets or initializes state with blocked.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | if (gate.authorize(blocked)) | Branch, loop or handler | Controls the following block with if (gate.authorize(blocked)). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | &lt;&lt; "[FAIL] explicit execute gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] explicit execute gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | booster_t2::MockBuiltinActionController controller; | Statement / continuation | Contributes booster_t2::MockBuiltinActionController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | booster_t2::BuiltinActionService service; | Statement / continuation | Contributes booster_t2::BuiltinActionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | const booster_t2::BuiltinActionType actions[] = { | Assignment / declaration | Sets or initializes state with const booster_t2::BuiltinActionType actions[] = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | booster_t2::BuiltinActionType::WAVE_HAND, | Statement / continuation | Contributes booster_t2::BuiltinActionType::WAVE_HAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | booster_t2::BuiltinActionType::HANDSHAKE, | Statement / continuation | Contributes booster_t2::BuiltinActionType::HANDSHAKE, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | booster_t2::BuiltinActionType::HAND_ON_CHEST_GREETING, | Statement / continuation | Contributes booster_t2::BuiltinActionType::HAND_ON_CHEST_GREETING, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | booster_t2::BuiltinActionType::BOW_AND_ARROW, | Statement / continuation | Contributes booster_t2::BuiltinActionType::BOW_AND_ARROW, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | booster_t2::BuiltinActionType::CHARLESTON_DANCE | Statement / continuation | Contributes booster_t2::BuiltinActionType::CHARLESTON_DANCE to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | booster_t2::BuiltinActionResult last; | Statement / continuation | Contributes booster_t2::BuiltinActionResult last; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | for (const auto action : actions) | Branch, loop or handler | Controls the following block with for (const auto action : actions). | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | booster_t2::BuiltinActionRequest req; | Statement / continuation | Contributes booster_t2::BuiltinActionRequest req; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | req.type = action; | Assignment / declaration | Sets or initializes state with req.type = action;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | req.enable_hardware = true; | Assignment / declaration | Sets or initializes state with req.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | req.enable_commands = true; | Assignment / declaration | Sets or initializes state with req.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | req.explicit_execute = true; | Assignment / declaration | Sets or initializes state with req.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 56 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | req); | Statement / continuation | Contributes req); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | booster_t2::BuiltinActionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::BuiltinActionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | !result.sent) | Statement / continuation | Contributes !result.sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; "[FAIL] mock action " | JSX or markup | Contributes &lt;&lt; "[FAIL] mock action " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; booster_t2::builtinActionTypeToString(action) | Call, signature or argument list | Uses booster_t2::builtinActionTypeToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::builtinActionTypeToString |
| 67 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | last = result; | Assignment / declaration | Sets or initializes state with last = result;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | booster_t2::BuiltinActionStore store; | Statement / continuation | Contributes booster_t2::BuiltinActionStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | store.update(last); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 83 | snapshot.type != | Statement / continuation | Contributes snapshot.type != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | booster_t2::BuiltinActionType::CHARLESTON_DANCE) | Statement / continuation | Contributes booster_t2::BuiltinActionType::CHARLESTON_DANCE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | &lt;&lt; "[FAIL] built-in action store" | JSX or markup | Contributes &lt;&lt; "[FAIL] built-in action store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | booster_t2::BuiltinActionFormatter formatter; | Statement / continuation | Contributes booster_t2::BuiltinActionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | json.find("CHARLESTON_DANCE") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 100 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | &lt;&lt; "[FAIL] built-in action JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] built-in action JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | std::cout &lt;&lt; "[PASS] explicit execute gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] explicit execute gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | std::cout &lt;&lt; "[PASS] WaveHand model" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] WaveHand model" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | std::cout &lt;&lt; "[PASS] Handshake model" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Handshake model" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | std::cout &lt;&lt; "[PASS] HandOnChestGreeting model" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] HandOnChestGreeting model" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | std::cout &lt;&lt; "[PASS] BowAndArrow model" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] BowAndArrow model" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | std::cout &lt;&lt; "[PASS] CharlestonDance model" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] CharlestonDance model" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | std::cout &lt;&lt; "[PASS] built-in action store" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] built-in action store" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | std::cout &lt;&lt; "[PASS] built-in action JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] built-in action JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | std::cout &lt;&lt; "[PASS] Section 20" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 20" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 124 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-82bd60d7009e77"></a>

#### 10.1135 Booster_T2/tests/test_config_loader.cpp

- Package and format — · cpp · test/development. 108 lines.
- Role test config loader — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/config_loader.hpp](part_075.md#f-5bd36cbef09891).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/config_loader.hpp"
    5  
    6  int main()
    7  {
    8      const std::string path =
    9          "../config/booster_profiles.conf";
   10  
   11      booster_t2::ConfigLoader loader;
   12  
   13      struct TestCase
   14      {
   15          booster_t2::StartupProfile profile;
   16  
   17          bool expected_hardware;
   18  
   19          bool expected_commands;
   20      };
   21  
   22      const TestCase cases[] =
   23      {
   24          {
   25              booster_t2::StartupProfile::MOCK,
   26              false,
   27              false
   28          },
   29  
   30          {
   31              booster_t2::StartupProfile::REAL_READONLY,
   32              true,
   33              false
   34          },
   35  
   36          {
   37              booster_t2::StartupProfile::REAL_COMMAND,
   38              true,
   39              true
   40          }
   41      };
   42  
   43      for (const auto& test : cases)
   44      {
   45          booster_t2::ProfileConfig config;
   46  
   47          std::string error;
   48  
   49          if (!loader.load(
   50                  path,
   51                  test.profile,
   52                  config,
   53                  error))
   54          {
   55              std::cerr
   56                  << "[FAIL] "
   57                  << booster_t2::toString(test.profile)
   58                  << ": "
   59                  << error
   60                  << std::endl;
   61  
   62              return 1;
   63          }
   64  
   65          std::cout
   66              << "Profile: "
   67              << booster_t2::toString(config.profile)
   68              << std::endl;
   69  
   70          std::cout
   71              << "  hardware="
   72              << config.robot.enable_hardware
   73              << std::endl;
   74  
   75          std::cout
   76              << "  commands="
   77              << config.robot.enable_commands
   78              << std::endl;
   79  
   80          if (
   81              config.robot.enable_hardware !=
   82              test.expected_hardware)
   83          {
   84              std::cerr
   85                  << "[FAIL] hardware flag"
   86                  << std::endl;
   87  
   88              return 1;
   89          }
   90  
   91          if (
   92              config.robot.enable_commands !=
   93              test.expected_commands)
   94          {
   95              std::cerr
   96                  << "[FAIL] command flag"
   97                  << std::endl;
   98  
   99              return 1;
  100          }
  101      }
  102  
  103      std::cout
  104          << "[PASS] Section 05-07 profile loader"
  105          << std::endl;
  106  
  107      return 0;
  108  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/config_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/config_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | const std::string path = | Statement / continuation | Contributes const std::string path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | "../config/booster_profiles.conf"; | Statement / continuation | Contributes "../config/booster_profiles.conf"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | booster_t2::ConfigLoader loader; | Statement / continuation | Contributes booster_t2::ConfigLoader loader; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | struct TestCase | Type, namespace or function declaration | Introduces struct TestCase. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | booster_t2::StartupProfile profile; | Statement / continuation | Contributes booster_t2::StartupProfile profile; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | bool expected_hardware; | Statement / continuation | Contributes bool expected_hardware; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | bool expected_commands; | Statement / continuation | Contributes bool expected_commands; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | const TestCase cases[] = | Statement / continuation | Contributes const TestCase cases[] = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | booster_t2::StartupProfile::MOCK, | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | false, | Statement / continuation | Contributes false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | booster_t2::StartupProfile::REAL_READONLY, | Statement / continuation | Contributes booster_t2::StartupProfile::REAL_READONLY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | false | Statement / continuation | Contributes false to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | booster_t2::StartupProfile::REAL_COMMAND, | Statement / continuation | Contributes booster_t2::StartupProfile::REAL_COMMAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | true, | Statement / continuation | Contributes true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | true | Statement / continuation | Contributes true to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | for (const auto& test : cases) | Branch, loop or handler | Controls the following block with for (const auto& test : cases). | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | booster_t2::ProfileConfig config; | Statement / continuation | Contributes booster_t2::ProfileConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | std::string error; | Statement / continuation | Contributes std::string error; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | if (!loader.load( | Branch, loop or handler | Controls the following block with if (!loader.load(. | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | path, | Statement / continuation | Contributes path, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | test.profile, | Statement / continuation | Contributes test.profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | config, | Statement / continuation | Contributes config, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | error)) | Statement / continuation | Contributes error)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | &lt;&lt; "[FAIL] " | JSX or markup | Contributes &lt;&lt; "[FAIL] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | &lt;&lt; booster_t2::toString(test.profile) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 58 | &lt;&lt; ": " | JSX or markup | Contributes &lt;&lt; ": " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; error | JSX or markup | Contributes &lt;&lt; error to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | &lt;&lt; "Profile: " | JSX or markup | Contributes &lt;&lt; "Profile: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | &lt;&lt; booster_t2::toString(config.profile) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 68 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;&lt; "  hardware=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " hardware=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | &lt;&lt; config.robot.enable_hardware | JSX or markup | Contributes &lt;&lt; config.robot.enable_hardware to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | &lt;&lt; "  commands=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " commands=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | &lt;&lt; config.robot.enable_commands | JSX or markup | Contributes &lt;&lt; config.robot.enable_commands to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | config.robot.enable_hardware != | Statement / continuation | Contributes config.robot.enable_hardware != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | test.expected_hardware) | Statement / continuation | Contributes test.expected_hardware) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | &lt;&lt; "[FAIL] hardware flag" | JSX or markup | Contributes &lt;&lt; "[FAIL] hardware flag" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 92 | config.robot.enable_commands != | Statement / continuation | Contributes config.robot.enable_commands != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | test.expected_commands) | Statement / continuation | Contributes test.expected_commands) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | &lt;&lt; "[FAIL] command flag" | JSX or markup | Contributes &lt;&lt; "[FAIL] command flag" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 97 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | &lt;&lt; "[PASS] Section 05-07 profile loader" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 05-07 profile loader" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-bbb284064b9f44"></a>

#### 10.1136 Booster_T2/tests/test_dexterous_hand.cpp

- Package and format — · cpp · test/development. 263 lines.
- Role test dexterous hand — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand_formatter.hpp](part_075.md#f-37e65d90f1263a), [Booster_T2/include/booster_t2/dexterous_hand_service.hpp](part_075.md#f-a3770a818da147), [Booster_T2/include/booster_t2/dexterous_hand_store.hpp](part_075.md#f-4b2d9fa7331b34), [Booster_T2/include/booster_t2/dexterous_hand_validator.hpp](part_075.md#f-e0e7299f408b57), [Booster_T2/include/booster_t2/mock_dexterous_hand_controller.hpp](part_075.md#f-91e8d58bde12ab).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/dexterous_hand_formatter.hpp"
    5  #include "booster_t2/dexterous_hand_service.hpp"
    6  #include "booster_t2/dexterous_hand_store.hpp"
    7  #include "booster_t2/dexterous_hand_validator.hpp"
    8  #include "booster_t2/mock_dexterous_hand_controller.hpp"
    9  
   10  int main()
   11  {
   12      const auto command =
   13          booster_t2::
   14              makeOfficialInspireGraspProfile(
   15                  booster_t2::DexterousSide::RIGHT);
   16  
   17      booster_t2::DexterousHandValidator validator;
   18  
   19      if (
   20          validator.validate(command) !=
   21          booster_t2::DexterousStatus::READY)
   22      {
   23          std::cerr
   24              << "[FAIL] official Inspire grasp profile"
   25              << std::endl;
   26  
   27          return 1;
   28      }
   29  
   30      if (command.axes.size() != 6)
   31      {
   32          std::cerr
   33              << "[FAIL] six-axis contract"
   34              << std::endl;
   35  
   36          return 1;
   37      }
   38  
   39      for (int i = 0; i < 6; ++i)
   40      {
   41          if (
   42              command.axes[i].seq != i ||
   43              command.axes[i].angle != 350 ||
   44              command.axes[i].force != 400 ||
   45              command.axes[i].speed != 800)
   46          {
   47              std::cerr
   48                  << "[FAIL] official example values"
   49                  << std::endl;
   50  
   51              return 1;
   52          }
   53      }
   54  
   55      auto bad_count = command;
   56  
   57      bad_count.axes.pop_back();
   58  
   59      if (
   60          validator.validate(bad_count) !=
   61          booster_t2::DexterousStatus::
   62              INVALID_AXIS_COUNT)
   63      {
   64          std::cerr
   65              << "[FAIL] axis count validation"
   66              << std::endl;
   67  
   68          return 1;
   69      }
   70  
   71      auto bad_seq = command;
   72  
   73      bad_seq.axes[5].seq = 4;
   74  
   75      if (
   76          validator.validate(bad_seq) !=
   77          booster_t2::DexterousStatus::
   78              INVALID_SEQUENCE)
   79      {
   80          std::cerr
   81              << "[FAIL] sequence validation"
   82              << std::endl;
   83  
   84          return 1;
   85      }
   86  
   87      auto bad_angle = command;
   88  
   89      bad_angle.axes[0].angle = 1001;
   90  
   91      if (
   92          validator.validate(bad_angle) !=
   93          booster_t2::DexterousStatus::
   94              INVALID_ANGLE)
   95      {
   96          std::cerr
   97              << "[FAIL] angle validation"
   98              << std::endl;
   99  
  100          return 1;
  101      }
  102  
  103      auto revo = command;
  104  
  105      revo.hand_type =
  106          booster_t2::DexterousHandType::REVO;
  107  
  108      if (
  109          validator.validate(revo) !=
  110          booster_t2::DexterousStatus::
  111              HAND_TYPE_UNVERIFIED)
  112      {
  113          std::cerr
  114              << "[FAIL] Revo must remain blocked"
  115              << std::endl;
  116  
  117          return 1;
  118      }
  119  
  120      booster_t2::DexterousRequest request;
  121  
  122      request.command = command;
  123  
  124      request.hardware_enabled = true;
  125      request.commands_enabled = true;
  126      request.explicit_execute = true;
  127      request.service_available = true;
  128      request.hand_catalog_available = true;
  129      request.compatible_hand_confirmed = true;
  130      request.mode_query_valid = true;
  131      request.damping_mode = false;
  132  
  133      booster_t2::MockDexterousHandController controller;
  134      booster_t2::DexterousHandService service;
  135  
  136      const auto result =
  137          service.execute(
  138              controller,
  139              request);
  140  
  141      if (
  142          result.status !=
  143              booster_t2::DexterousStatus::SUCCESS ||
  144          !result.sent)
  145      {
  146          std::cerr
  147              << "[FAIL] mock dexterous RPC"
  148              << std::endl;
  149  
  150          return 1;
  151      }
  152  
  153      auto damping = request;
  154  
  155      damping.damping_mode = true;
  156  
  157      const auto damping_result =
  158          service.execute(
  159              controller,
  160              damping);
  161  
  162      if (
  163          damping_result.status !=
  164          booster_t2::DexterousStatus::
  165              DAMPING_MODE)
  166      {
  167          std::cerr
  168              << "[FAIL] damping block"
  169              << std::endl;
  170  
  171          return 1;
  172      }
  173  
  174      auto missing = request;
  175  
  176      missing.compatible_hand_confirmed = false;
  177  
  178      const auto missing_result =
  179          service.execute(
  180              controller,
  181              missing);
  182  
  183      if (
  184          missing_result.status !=
  185          booster_t2::DexterousStatus::
  186              HARDWARE_UNAVAILABLE)
  187      {
  188          std::cerr
  189              << "[FAIL] hand hardware gate"
  190              << std::endl;
  191  
  192          return 1;
  193      }
  194  
  195      booster_t2::DexterousHandStore store;
  196  
  197      store.update(result);
  198  
  199      booster_t2::DexterousHandFormatter formatter;
  200  
  201      const auto json =
  202          formatter.toJson(
  203              store.snapshot());
  204  
  205      if (
  206          json.find("\"seq\":5") ==
  207              std::string::npos ||
  208          json.find("\"angle\":350") ==
  209              std::string::npos)
  210      {
  211          std::cerr
  212              << "[FAIL] JSON"
  213              << std::endl;
  214  
  215          return 1;
  216      }
  217  
  218      std::cout
  219          << json
  220          << std::endl;
  221  
  222      std::cout
  223          << "[PASS] six-axis Inspire contract"
  224          << std::endl;
  225  
  226      std::cout
  227          << "[PASS] seq 0..5"
  228          << std::endl;
  229  
  230      std::cout
  231          << "[PASS] angle 0..1000 validation"
  232          << std::endl;
  233  
  234      std::cout
  235          << "[PASS] official grasp values 350/400/800"
  236          << std::endl;
  237  
  238      std::cout
  239          << "[PASS] unverified hand types blocked"
  240          << std::endl;
  241  
  242      std::cout
  243          << "[PASS] damping blocked"
  244          << std::endl;
  245  
  246      std::cout
  247          << "[PASS] GetHands hardware gate"
  248          << std::endl;
  249  
  250      std::cout
  251          << "[PASS] dexterous-hand store"
  252          << std::endl;
  253  
  254      std::cout
  255          << "[PASS] dexterous-hand JSON"
  256          << std::endl;
  257  
  258      std::cout
  259          << "[PASS] Section 23"
  260          << std::endl;
  261  
  262      return 0;
  263  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/dexterous_hand_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/dexterous_hand_service.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/dexterous_hand_store.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/dexterous_hand_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/mock_dexterous_hand_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_dexterous_hand_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | const auto command = | Statement / continuation | Contributes const auto command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | booster_t2:: | Statement / continuation | Contributes booster_t2:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | makeOfficialInspireGraspProfile( | Call, signature or argument list | Uses makeOfficialInspireGraspProfile in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeOfficialInspireGraspProfile |
| 15 | booster_t2::DexterousSide::RIGHT); | Statement / continuation | Contributes booster_t2::DexterousSide::RIGHT); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | booster_t2::DexterousHandValidator validator; | Statement / continuation | Contributes booster_t2::DexterousHandValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | validator.validate(command) != | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 21 | booster_t2::DexterousStatus::READY) | Statement / continuation | Contributes booster_t2::DexterousStatus::READY) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | &lt;&lt; "[FAIL] official Inspire grasp profile" | JSX or markup | Contributes &lt;&lt; "[FAIL] official Inspire grasp profile" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | if (command.axes.size() != 6) | Branch, loop or handler | Controls the following block with if (command.axes.size() != 6). | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "[FAIL] six-axis contract" | JSX or markup | Contributes &lt;&lt; "[FAIL] six-axis contract" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | for (int i = 0; i &lt; 6; ++i) | Branch, loop or handler | Controls the following block with for (int i = 0; i &lt; 6; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | command.axes[i].seq != i \|\| | Statement / continuation | Contributes command.axes[i].seq != i \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | command.axes[i].angle != 350 \|\| | Statement / continuation | Contributes command.axes[i].angle != 350 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | command.axes[i].force != 400 \|\| | Statement / continuation | Contributes command.axes[i].force != 400 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | command.axes[i].speed != 800) | Statement / continuation | Contributes command.axes[i].speed != 800) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | &lt;&lt; "[FAIL] official example values" | JSX or markup | Contributes &lt;&lt; "[FAIL] official example values" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | auto bad_count = command; | Assignment / declaration | Sets or initializes state with auto bad_count = command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | bad_count.axes.pop_back(); | Call, signature or argument list | Uses bad_count.axes.pop_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | bad_count.axes.pop_back |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | validator.validate(bad_count) != | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 61 | booster_t2::DexterousStatus:: | Statement / continuation | Contributes booster_t2::DexterousStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | INVALID_AXIS_COUNT) | Statement / continuation | Contributes INVALID_AXIS_COUNT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; "[FAIL] axis count validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] axis count validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | auto bad_seq = command; | Assignment / declaration | Sets or initializes state with auto bad_seq = command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | bad_seq.axes[5].seq = 4; | Assignment / declaration | Sets or initializes state with bad_seq.axes[5].seq = 4;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 76 | validator.validate(bad_seq) != | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 77 | booster_t2::DexterousStatus:: | Statement / continuation | Contributes booster_t2::DexterousStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | INVALID_SEQUENCE) | Statement / continuation | Contributes INVALID_SEQUENCE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | &lt;&lt; "[FAIL] sequence validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] sequence validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | auto bad_angle = command; | Assignment / declaration | Sets or initializes state with auto bad_angle = command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | bad_angle.axes[0].angle = 1001; | Assignment / declaration | Sets or initializes state with bad_angle.axes[0].angle = 1001;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 92 | validator.validate(bad_angle) != | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 93 | booster_t2::DexterousStatus:: | Statement / continuation | Contributes booster_t2::DexterousStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | INVALID_ANGLE) | Statement / continuation | Contributes INVALID_ANGLE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | &lt;&lt; "[FAIL] angle validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] angle validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | auto revo = command; | Assignment / declaration | Sets or initializes state with auto revo = command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | revo.hand_type = | Statement / continuation | Contributes revo.hand_type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | booster_t2::DexterousHandType::REVO; | Statement / continuation | Contributes booster_t2::DexterousHandType::REVO; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 109 | validator.validate(revo) != | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 110 | booster_t2::DexterousStatus:: | Statement / continuation | Contributes booster_t2::DexterousStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | HAND_TYPE_UNVERIFIED) | Statement / continuation | Contributes HAND_TYPE_UNVERIFIED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | &lt;&lt; "[FAIL] Revo must remain blocked" | JSX or markup | Contributes &lt;&lt; "[FAIL] Revo must remain blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | booster_t2::DexterousRequest request; | Statement / continuation | Contributes booster_t2::DexterousRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | request.command = command; | Assignment / declaration | Sets or initializes state with request.command = command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 125 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 126 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 127 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 128 | request.hand_catalog_available = true; | Assignment / declaration | Sets or initializes state with request.hand_catalog_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 | request.compatible_hand_confirmed = true; | Assignment / declaration | Sets or initializes state with request.compatible_hand_confirmed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 130 | request.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with request.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 131 | request.damping_mode = false; | Assignment / declaration | Sets or initializes state with request.damping_mode = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | booster_t2::MockDexterousHandController controller; | Statement / continuation | Contributes booster_t2::MockDexterousHandController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | booster_t2::DexterousHandService service; | Statement / continuation | Contributes booster_t2::DexterousHandService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 138 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 142 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | booster_t2::DexterousStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::DexterousStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | !result.sent) | Statement / continuation | Contributes !result.sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | &lt;&lt; "[FAIL] mock dexterous RPC" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock dexterous RPC" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | auto damping = request; | Assignment / declaration | Sets or initializes state with auto damping = request;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | damping.damping_mode = true; | Assignment / declaration | Sets or initializes state with damping.damping_mode = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | const auto damping_result = | Statement / continuation | Contributes const auto damping_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 159 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | damping); | Statement / continuation | Contributes damping); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 163 | damping_result.status != | Statement / continuation | Contributes damping_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | booster_t2::DexterousStatus:: | Statement / continuation | Contributes booster_t2::DexterousStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | DAMPING_MODE) | Statement / continuation | Contributes DAMPING_MODE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | &lt;&lt; "[FAIL] damping block" | JSX or markup | Contributes &lt;&lt; "[FAIL] damping block" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 169 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 172 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | auto missing = request; | Assignment / declaration | Sets or initializes state with auto missing = request;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | missing.compatible_hand_confirmed = false; | Assignment / declaration | Sets or initializes state with missing.compatible_hand_confirmed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | const auto missing_result = | Statement / continuation | Contributes const auto missing_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 180 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | missing); | Statement / continuation | Contributes missing); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 184 | missing_result.status != | Statement / continuation | Contributes missing_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | booster_t2::DexterousStatus:: | Statement / continuation | Contributes booster_t2::DexterousStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | HARDWARE_UNAVAILABLE) | Statement / continuation | Contributes HARDWARE_UNAVAILABLE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | &lt;&lt; "[FAIL] hand hardware gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] hand hardware gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 190 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | booster_t2::DexterousHandStore store; | Statement / continuation | Contributes booster_t2::DexterousHandStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | store.update(result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | booster_t2::DexterousHandFormatter formatter; | Statement / continuation | Contributes booster_t2::DexterousHandFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 203 | store.snapshot()); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 206 | json.find("\\"seq\\":5") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 207 | std::string::npos \|\| | Statement / continuation | Contributes std::string::npos \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | json.find("\\"angle\\":350") == | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 209 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | &lt;&lt; "[FAIL] JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 220 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | &lt;&lt; "[PASS] six-axis Inspire contract" | JSX or markup | Contributes &lt;&lt; "[PASS] six-axis Inspire contract" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | &lt;&lt; "[PASS] seq 0..5" | JSX or markup | Contributes &lt;&lt; "[PASS] seq 0..5" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 228 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | &lt;&lt; "[PASS] angle 0..1000 validation" | JSX or markup | Contributes &lt;&lt; "[PASS] angle 0..1000 validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | &lt;&lt; "[PASS] official grasp values 350/400/800" | JSX or markup | Contributes &lt;&lt; "[PASS] official grasp values 350/400/800" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 236 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | &lt;&lt; "[PASS] unverified hand types blocked" | JSX or markup | Contributes &lt;&lt; "[PASS] unverified hand types blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 240 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | &lt;&lt; "[PASS] damping blocked" | JSX or markup | Contributes &lt;&lt; "[PASS] damping blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | &lt;&lt; "[PASS] GetHands hardware gate" | JSX or markup | Contributes &lt;&lt; "[PASS] GetHands hardware gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 248 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | &lt;&lt; "[PASS] dexterous-hand store" | JSX or markup | Contributes &lt;&lt; "[PASS] dexterous-hand store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | &lt;&lt; "[PASS] dexterous-hand JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] dexterous-hand JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 256 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | &lt;&lt; "[PASS] Section 23" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 23" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 260 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 263 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f930264d5b0e58"></a>

#### 10.1137 Booster_T2/tests/test_diagnostics.cpp

- Package and format — · cpp · test/development. 114 lines.
- Role test diagnostics — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/diagnostics.hpp](part_075.md#f-40c10200704f03), [Booster_T2/include/booster_t2/health_monitor.hpp](part_075.md#f-5ff034d18536ef), [Booster_T2/include/booster_t2/mock_state_source.hpp](part_076.md#f-82c21391adc352), [Booster_T2/include/booster_t2/state_store.hpp](part_076.md#f-76d7ca1632c363).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/diagnostics.hpp"
    5  #include "booster_t2/health_monitor.hpp"
    6  #include "booster_t2/mock_state_source.hpp"
    7  #include "booster_t2/state_store.hpp"
    8  
    9  int main()
   10  {
   11      booster_t2::StateStore store;
   12  
   13      booster_t2::MockStateSource source(store);
   14  
   15      source.publishTestState();
   16  
   17      const auto state =
   18          store.snapshot();
   19  
   20      booster_t2::HealthMonitor monitor;
   21  
   22      const uint64_t now_ns =
   23          1200000000ULL;
   24  
   25      const auto health =
   26          monitor.evaluate(
   27              state,
   28              now_ns);
   29  
   30      booster_t2::DiagnosticsBuilder builder;
   31  
   32      const auto snapshot =
   33          builder.build(
   34              state,
   35              health,
   36              now_ns);
   37  
   38      const auto text =
   39          builder.toText(snapshot);
   40  
   41      const auto json =
   42          builder.toJson(snapshot);
   43  
   44      std::cout
   45          << "---------------- TEXT ----------------"
   46          << std::endl;
   47  
   48      std::cout
   49          << text
   50          << std::endl;
   51  
   52      std::cout
   53          << "---------------- JSON ----------------"
   54          << std::endl;
   55  
   56      std::cout
   57          << json
   58          << std::endl;
   59  
   60      if (snapshot.overall_health != "OK")
   61      {
   62          std::cerr
   63              << "[FAIL] overall health"
   64              << std::endl;
   65  
   66          return 1;
   67      }
   68  
   69      if (!snapshot.connected)
   70      {
   71          std::cerr
   72              << "[FAIL] connected flag"
   73              << std::endl;
   74  
   75          return 1;
   76      }
   77  
   78      if (snapshot.joint_count != 31)
   79      {
   80          std::cerr
   81              << "[FAIL] joint count"
   82              << std::endl;
   83  
   84          return 1;
   85      }
   86  
   87      if (
   88          json.find("\"overall_health\":\"OK\"")
   89          == std::string::npos)
   90      {
   91          std::cerr
   92              << "[FAIL] JSON health field"
   93              << std::endl;
   94  
   95          return 1;
   96      }
   97  
   98      if (
   99          json.find("\"joint_count\":31")
  100          == std::string::npos)
  101      {
  102          std::cerr
  103              << "[FAIL] JSON joint count"
  104              << std::endl;
  105  
  106          return 1;
  107      }
  108  
  109      std::cout
  110          << "[PASS] Section 05-06 diagnostics"
  111          << std::endl;
  112  
  113      return 0;
  114  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/diagnostics.hpp" | Preprocessor directive | Applies #include "booster_t2/diagnostics.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/health_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/health_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mock_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | booster_t2::StateStore store; | Statement / continuation | Contributes booster_t2::StateStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | booster_t2::MockStateSource source(store); | Call, signature or argument list | Uses source in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | source.publishTestState(); | Call, signature or argument list | Uses source.publishTestState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source.publishTestState |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | const auto state = | Statement / continuation | Contributes const auto state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | booster_t2::HealthMonitor monitor; | Statement / continuation | Contributes booster_t2::HealthMonitor monitor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | const uint64_t now_ns = | Statement / continuation | Contributes const uint64_t now_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | 1200000000ULL; | Statement / continuation | Contributes 1200000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | const auto health = | Statement / continuation | Contributes const auto health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 27 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | booster_t2::DiagnosticsBuilder builder; | Statement / continuation | Contributes booster_t2::DiagnosticsBuilder builder; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | builder.build( | Call, signature or argument list | Uses builder.build in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builder.build |
| 34 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | health, | Statement / continuation | Contributes health, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | const auto text = | Statement / continuation | Contributes const auto text = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | builder.toText(snapshot); | Call, signature or argument list | Uses builder.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builder.toText |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | builder.toJson(snapshot); | Call, signature or argument list | Uses builder.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builder.toJson |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; "---------------- TEXT ----------------" | JSX or markup | Contributes &lt;&lt; "---------------- TEXT ----------------" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | &lt;&lt; text | JSX or markup | Contributes &lt;&lt; text to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | &lt;&lt; "---------------- JSON ----------------" | JSX or markup | Contributes &lt;&lt; "---------------- JSON ----------------" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | if (snapshot.overall_health != "OK") | Branch, loop or handler | Controls the following block with if (snapshot.overall_health != "OK"). | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | &lt;&lt; "[FAIL] overall health" | JSX or markup | Contributes &lt;&lt; "[FAIL] overall health" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | if (!snapshot.connected) | Branch, loop or handler | Controls the following block with if (!snapshot.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | &lt;&lt; "[FAIL] connected flag" | JSX or markup | Contributes &lt;&lt; "[FAIL] connected flag" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | if (snapshot.joint_count != 31) | Branch, loop or handler | Controls the following block with if (snapshot.joint_count != 31). | Can change which calls and state updates execute. | Enclosing implementation |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | &lt;&lt; "[FAIL] joint count" | JSX or markup | Contributes &lt;&lt; "[FAIL] joint count" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 88 | json.find("\\"overall_health\\":\\"OK\\"") | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 89 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | &lt;&lt; "[FAIL] JSON health field" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON health field" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 99 | json.find("\\"joint_count\\":31") | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 100 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | &lt;&lt; "[FAIL] JSON joint count" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON joint count" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | &lt;&lt; "[PASS] Section 05-06 diagnostics" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 05-06 diagnostics" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 114 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-581229a63b8ba9"></a>

#### 10.1138 Booster_T2/tests/test_discovery.cpp

- Package and format — · cpp · test/development. 232 lines.
- Role test discovery — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/discovery_formatter.hpp](part_075.md#f-7f161c823f2637), [Booster_T2/include/booster_t2/discovery_service.hpp](part_075.md#f-d832b04501c7c8), [Booster_T2/include/booster_t2/identity_store.hpp](part_075.md#f-05ce2e9f17cf2c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/discovery_formatter.hpp"
    5  #include "booster_t2/discovery_service.hpp"
    6  #include "booster_t2/identity_store.hpp"
    7  
    8  int main()
    9  {
   10      booster_t2::DiscoveryService service;
   11  
   12      /*
   13       * MOCK DISCOVERY
   14       */
   15  
   16      booster_t2::DiscoveryOptions mock_options;
   17  
   18      mock_options.network_interface =
   19          "mock0";
   20  
   21      mock_options.robot_name =
   22          "test_booster_t2";
   23  
   24      mock_options.domain_id = 0;
   25  
   26      mock_options.timeout_ms = 3000;
   27  
   28      mock_options.enable_hardware = false;
   29  
   30      auto mock =
   31          service.discover(
   32              booster_t2::StartupProfile::MOCK,
   33              mock_options);
   34  
   35      std::cout
   36          << "mock.status="
   37          << booster_t2::discoveryStatusToString(
   38              mock.status)
   39          << std::endl;
   40  
   41      if (
   42          mock.status !=
   43          booster_t2::DiscoveryStatus::FOUND)
   44      {
   45          std::cerr
   46              << "[FAIL] mock discovery"
   47              << std::endl;
   48  
   49          return 1;
   50      }
   51  
   52      if (!mock.robot.valid)
   53      {
   54          std::cerr
   55              << "[FAIL] mock identity invalid"
   56              << std::endl;
   57  
   58          return 1;
   59      }
   60  
   61      if (mock.robot.model != "T2")
   62      {
   63          std::cerr
   64              << "[FAIL] mock model"
   65              << std::endl;
   66  
   67          return 1;
   68      }
   69  
   70      /*
   71       * IDENTITY STORE
   72       */
   73  
   74      booster_t2::IdentityStore identity_store;
   75  
   76      identity_store.update(
   77          mock.robot);
   78  
   79      if (!identity_store.valid())
   80      {
   81          std::cerr
   82              << "[FAIL] identity store"
   83              << std::endl;
   84  
   85          return 1;
   86      }
   87  
   88      auto identity =
   89          identity_store.snapshot();
   90  
   91      std::cout
   92          << "identity.model="
   93          << identity.model
   94          << std::endl;
   95  
   96      /*
   97       * TIMEOUT
   98       */
   99  
  100      booster_t2::DiscoveryOptions timeout_options;
  101  
  102      timeout_options.timeout_ms = 0;
  103  
  104      auto timeout =
  105          service.discover(
  106              booster_t2::StartupProfile::MOCK,
  107              timeout_options);
  108  
  109      std::cout
  110          << "timeout.status="
  111          << booster_t2::discoveryStatusToString(
  112              timeout.status)
  113          << std::endl;
  114  
  115      if (
  116          timeout.status !=
  117          booster_t2::DiscoveryStatus::TIMEOUT)
  118      {
  119          std::cerr
  120              << "[FAIL] timeout"
  121              << std::endl;
  122  
  123          return 1;
  124      }
  125  
  126      /*
  127       * REAL READ-ONLY
  128       */
  129  
  130      booster_t2::DiscoveryOptions real_options;
  131  
  132      real_options.enable_hardware =
  133          false;
  134  
  135      auto real =
  136          service.discover(
  137              booster_t2::StartupProfile::REAL_READONLY,
  138              real_options);
  139  
  140      std::cout
  141          << "real-readonly.status="
  142          << booster_t2::discoveryStatusToString(
  143              real.status)
  144          << std::endl;
  145  
  146      if (
  147          real.status !=
  148          booster_t2::DiscoveryStatus::HARDWARE_PENDING)
  149      {
  150          std::cerr
  151              << "[FAIL] real-readonly gate"
  152              << std::endl;
  153  
  154          return 1;
  155      }
  156  
  157      /*
  158       * REAL COMMAND
  159       */
  160  
  161      auto command =
  162          service.discover(
  163              booster_t2::StartupProfile::REAL_COMMAND,
  164              real_options);
  165  
  166      std::cout
  167          << "real-command.status="
  168          << booster_t2::discoveryStatusToString(
  169              command.status)
  170          << std::endl;
  171  
  172      if (
  173          command.status !=
  174          booster_t2::DiscoveryStatus::CONFIG_ERROR)
  175      {
  176          std::cerr
  177              << "[FAIL] real-command discovery gate"
  178              << std::endl;
  179  
  180          return 1;
  181      }
  182  
  183      /*
  184       * JSON
  185       */
  186  
  187      booster_t2::DiscoveryFormatter formatter;
  188  
  189      auto json =
  190          formatter.toJson(mock);
  191  
  192      std::cout
  193          << json
  194          << std::endl;
  195  
  196      if (
  197          json.find("\"model\":\"T2\"")
  198          == std::string::npos)
  199      {
  200          std::cerr
  201              << "[FAIL] discovery JSON"
  202              << std::endl;
  203  
  204          return 1;
  205      }
  206  
  207      std::cout
  208          << "[PASS] mock discovery"
  209          << std::endl;
  210  
  211      std::cout
  212          << "[PASS] identity store"
  213          << std::endl;
  214  
  215      std::cout
  216          << "[PASS] timeout detection"
  217          << std::endl;
  218  
  219      std::cout
  220          << "[PASS] real-readonly hardware gate"
  221          << std::endl;
  222  
  223      std::cout
  224          << "[PASS] real-command discovery blocked"
  225          << std::endl;
  226  
  227      std::cout
  228          << "[PASS] Section 06"
  229          << std::endl;
  230  
  231      return 0;
  232  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/discovery_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/discovery_service.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/identity_store.hpp" | Preprocessor directive | Applies #include "booster_t2/identity_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | booster_t2::DiscoveryService service; | Statement / continuation | Contributes booster_t2::DiscoveryService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * MOCK DISCOVERY | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | booster_t2::DiscoveryOptions mock_options; | Statement / continuation | Contributes booster_t2::DiscoveryOptions mock_options; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | mock_options.network_interface = | Statement / continuation | Contributes mock_options.network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | "mock0"; | Statement / continuation | Contributes "mock0"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | mock_options.robot_name = | Statement / continuation | Contributes mock_options.robot_name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | "test_booster_t2"; | Statement / continuation | Contributes "test_booster_t2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | mock_options.domain_id = 0; | Assignment / declaration | Sets or initializes state with mock_options.domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | mock_options.timeout_ms = 3000; | Assignment / declaration | Sets or initializes state with mock_options.timeout_ms = 3000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | mock_options.enable_hardware = false; | Assignment / declaration | Sets or initializes state with mock_options.enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | auto mock = | Statement / continuation | Contributes auto mock = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | service.discover( | Call, signature or argument list | Uses service.discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.discover |
| 32 | booster_t2::StartupProfile::MOCK, | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | mock_options); | Statement / continuation | Contributes mock_options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | &lt;&lt; "mock.status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mock.status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | &lt;&lt; booster_t2::discoveryStatusToString( | Call, signature or argument list | Uses booster_t2::discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::discoveryStatusToString |
| 38 | mock.status) | Statement / continuation | Contributes mock.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | mock.status != | Statement / continuation | Contributes mock.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | booster_t2::DiscoveryStatus::FOUND) | Statement / continuation | Contributes booster_t2::DiscoveryStatus::FOUND) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | &lt;&lt; "[FAIL] mock discovery" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock discovery" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | if (!mock.robot.valid) | Branch, loop or handler | Controls the following block with if (!mock.robot.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;&lt; "[FAIL] mock identity invalid" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock identity invalid" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if (mock.robot.model != "T2") | Branch, loop or handler | Controls the following block with if (mock.robot.model != "T2"). | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "[FAIL] mock model" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock model" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | * IDENTITY STORE | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | booster_t2::IdentityStore identity_store; | Statement / continuation | Contributes booster_t2::IdentityStore identity_store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | identity_store.update( | Call, signature or argument list | Uses identity_store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | identity_store.update |
| 77 | mock.robot); | Statement / continuation | Contributes mock.robot); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | if (!identity_store.valid()) | Branch, loop or handler | Controls the following block with if (!identity_store.valid()). | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "[FAIL] identity store" | JSX or markup | Contributes &lt;&lt; "[FAIL] identity store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | auto identity = | Statement / continuation | Contributes auto identity = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | identity_store.snapshot(); | Call, signature or argument list | Uses identity_store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | identity_store.snapshot |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | &lt;&lt; "identity.model=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "identity.model=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 | &lt;&lt; identity.model | JSX or markup | Contributes &lt;&lt; identity.model to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 | * TIMEOUT | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | booster_t2::DiscoveryOptions timeout_options; | Statement / continuation | Contributes booster_t2::DiscoveryOptions timeout_options; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | timeout_options.timeout_ms = 0; | Assignment / declaration | Sets or initializes state with timeout_options.timeout_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | auto timeout = | Statement / continuation | Contributes auto timeout = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | service.discover( | Call, signature or argument list | Uses service.discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.discover |
| 106 | booster_t2::StartupProfile::MOCK, | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | timeout_options); | Statement / continuation | Contributes timeout_options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | &lt;&lt; "timeout.status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "timeout.status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 | &lt;&lt; booster_t2::discoveryStatusToString( | Call, signature or argument list | Uses booster_t2::discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::discoveryStatusToString |
| 112 | timeout.status) | Statement / continuation | Contributes timeout.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 116 | timeout.status != | Statement / continuation | Contributes timeout.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | booster_t2::DiscoveryStatus::TIMEOUT) | Statement / continuation | Contributes booster_t2::DiscoveryStatus::TIMEOUT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | &lt;&lt; "[FAIL] timeout" | JSX or markup | Contributes &lt;&lt; "[FAIL] timeout" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 124 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 127 | * REAL READ-ONLY | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 128 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | booster_t2::DiscoveryOptions real_options; | Statement / continuation | Contributes booster_t2::DiscoveryOptions real_options; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | real_options.enable_hardware = | Statement / continuation | Contributes real_options.enable_hardware = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | auto real = | Statement / continuation | Contributes auto real = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | service.discover( | Call, signature or argument list | Uses service.discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.discover |
| 137 | booster_t2::StartupProfile::REAL_READONLY, | Statement / continuation | Contributes booster_t2::StartupProfile::REAL_READONLY, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | real_options); | Statement / continuation | Contributes real_options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;&lt; "real-readonly.status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "real-readonly.status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 142 | &lt;&lt; booster_t2::discoveryStatusToString( | Call, signature or argument list | Uses booster_t2::discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::discoveryStatusToString |
| 143 | real.status) | Statement / continuation | Contributes real.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 147 | real.status != | Statement / continuation | Contributes real.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | booster_t2::DiscoveryStatus::HARDWARE_PENDING) | Statement / continuation | Contributes booster_t2::DiscoveryStatus::HARDWARE_PENDING) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | &lt;&lt; "[FAIL] real-readonly gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] real-readonly gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 155 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 158 | * REAL COMMAND | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 159 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | auto command = | Statement / continuation | Contributes auto command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | service.discover( | Call, signature or argument list | Uses service.discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.discover |
| 163 | booster_t2::StartupProfile::REAL_COMMAND, | Statement / continuation | Contributes booster_t2::StartupProfile::REAL_COMMAND, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | real_options); | Statement / continuation | Contributes real_options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | &lt;&lt; "real-command.status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "real-command.status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 168 | &lt;&lt; booster_t2::discoveryStatusToString( | Call, signature or argument list | Uses booster_t2::discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::discoveryStatusToString |
| 169 | command.status) | Statement / continuation | Contributes command.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 173 | command.status != | Statement / continuation | Contributes command.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | booster_t2::DiscoveryStatus::CONFIG_ERROR) | Statement / continuation | Contributes booster_t2::DiscoveryStatus::CONFIG_ERROR) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | &lt;&lt; "[FAIL] real-command discovery gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] real-command discovery gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | * JSON | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | booster_t2::DiscoveryFormatter formatter; | Statement / continuation | Contributes booster_t2::DiscoveryFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 189 | auto json = | Statement / continuation | Contributes auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | formatter.toJson(mock); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 197 | json.find("\\"model\\":\\"T2\\"") | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 198 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | &lt;&lt; "[FAIL] discovery JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] discovery JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 205 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | &lt;&lt; "[PASS] mock discovery" | JSX or markup | Contributes &lt;&lt; "[PASS] mock discovery" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | &lt;&lt; "[PASS] identity store" | JSX or markup | Contributes &lt;&lt; "[PASS] identity store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | &lt;&lt; "[PASS] timeout detection" | JSX or markup | Contributes &lt;&lt; "[PASS] timeout detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 217 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | &lt;&lt; "[PASS] real-readonly hardware gate" | JSX or markup | Contributes &lt;&lt; "[PASS] real-readonly hardware gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | &lt;&lt; "[PASS] real-command discovery blocked" | JSX or markup | Contributes &lt;&lt; "[PASS] real-command discovery blocked" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 225 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | &lt;&lt; "[PASS] Section 06" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 06" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 231 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 232 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-5d0fc77ef100f3"></a>

#### 10.1139 Booster_T2/tests/test_discovery_model.cpp

- Package and format — · cpp · test/development. 135 lines.
- Role test discovery model — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/discovery.hpp](part_075.md#f-a3c97b8f504bfd).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/discovery.hpp"
    5  
    6  int main()
    7  {
    8      booster_t2::DiscoveryResult result;
    9  
   10      result.status =
   11          booster_t2::DiscoveryStatus::FOUND;
   12  
   13      result.robot.robot_name =
   14          "mock_booster_t2";
   15  
   16      result.robot.model =
   17          "T2";
   18  
   19      result.robot.serial_number =
   20          "MOCK-SERIAL-001";
   21  
   22      result.robot.software_version =
   23          "mock";
   24  
   25      result.robot.sdk_compatible_version =
   26          "1.7.3";
   27  
   28      result.robot.network_interface =
   29          "mock0";
   30  
   31      result.robot.robot_address =
   32          "mock";
   33  
   34      result.robot.domain_id = 0;
   35  
   36      result.robot.valid = true;
   37  
   38      result.started_at_ns =
   39          1000000000ULL;
   40  
   41      result.finished_at_ns =
   42          1200000000ULL;
   43  
   44      result.duration_ns =
   45          result.finished_at_ns -
   46          result.started_at_ns;
   47  
   48      result.message =
   49          "Mock Booster T2 discovered";
   50  
   51      std::cout
   52          << "status="
   53          << booster_t2::discoveryStatusToString(
   54              result.status)
   55          << std::endl;
   56  
   57      std::cout
   58          << "robot_name="
   59          << result.robot.robot_name
   60          << std::endl;
   61  
   62      std::cout
   63          << "model="
   64          << result.robot.model
   65          << std::endl;
   66  
   67      std::cout
   68          << "serial_number="
   69          << result.robot.serial_number
   70          << std::endl;
   71  
   72      std::cout
   73          << "sdk_compatible_version="
   74          << result.robot.sdk_compatible_version
   75          << std::endl;
   76  
   77      std::cout
   78          << "network_interface="
   79          << result.robot.network_interface
   80          << std::endl;
   81  
   82      std::cout
   83          << "domain_id="
   84          << result.robot.domain_id
   85          << std::endl;
   86  
   87      std::cout
   88          << "duration_ns="
   89          << result.duration_ns
   90          << std::endl;
   91  
   92      if (
   93          result.status !=
   94          booster_t2::DiscoveryStatus::FOUND)
   95      {
   96          std::cerr
   97              << "[FAIL] discovery status"
   98              << std::endl;
   99  
  100          return 1;
  101      }
  102  
  103      if (!result.robot.valid)
  104      {
  105          std::cerr
  106              << "[FAIL] robot identity invalid"
  107              << std::endl;
  108  
  109          return 1;
  110      }
  111  
  112      if (result.robot.model != "T2")
  113      {
  114          std::cerr
  115              << "[FAIL] model"
  116              << std::endl;
  117  
  118          return 1;
  119      }
  120  
  121      if (result.duration_ns != 200000000ULL)
  122      {
  123          std::cerr
  124              << "[FAIL] duration calculation"
  125              << std::endl;
  126  
  127          return 1;
  128      }
  129  
  130      std::cout
  131          << "[PASS] Section 06-01 discovery model"
  132          << std::endl;
  133  
  134      return 0;
  135  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/discovery.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | booster_t2::DiscoveryResult result; | Statement / continuation | Contributes booster_t2::DiscoveryResult result; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | result.status = | Statement / continuation | Contributes result.status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | booster_t2::DiscoveryStatus::FOUND; | Statement / continuation | Contributes booster_t2::DiscoveryStatus::FOUND; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | result.robot.robot_name = | Statement / continuation | Contributes result.robot.robot_name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | "mock_booster_t2"; | Statement / continuation | Contributes "mock_booster_t2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | result.robot.model = | Statement / continuation | Contributes result.robot.model = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | "T2"; | Statement / continuation | Contributes "T2"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | result.robot.serial_number = | Statement / continuation | Contributes result.robot.serial_number = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | "MOCK-SERIAL-001"; | Statement / continuation | Contributes "MOCK-SERIAL-001"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | result.robot.software_version = | Statement / continuation | Contributes result.robot.software_version = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | "mock"; | Statement / continuation | Contributes "mock"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | result.robot.sdk_compatible_version = | Statement / continuation | Contributes result.robot.sdk_compatible_version = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | "1.7.3"; | Statement / continuation | Contributes "1.7.3"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | result.robot.network_interface = | Statement / continuation | Contributes result.robot.network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | "mock0"; | Statement / continuation | Contributes "mock0"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | result.robot.robot_address = | Statement / continuation | Contributes result.robot.robot_address = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | "mock"; | Statement / continuation | Contributes "mock"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | result.robot.domain_id = 0; | Assignment / declaration | Sets or initializes state with result.robot.domain_id = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | result.robot.valid = true; | Assignment / declaration | Sets or initializes state with result.robot.valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | result.started_at_ns = | Statement / continuation | Contributes result.started_at_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | 1000000000ULL; | Statement / continuation | Contributes 1000000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | result.finished_at_ns = | Statement / continuation | Contributes result.finished_at_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | 1200000000ULL; | Statement / continuation | Contributes 1200000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | result.duration_ns = | Statement / continuation | Contributes result.duration_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | result.finished_at_ns - | Statement / continuation | Contributes result.finished_at_ns - to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | result.started_at_ns; | Statement / continuation | Contributes result.started_at_ns; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | result.message = | Statement / continuation | Contributes result.message = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | "Mock Booster T2 discovered"; | Statement / continuation | Contributes "Mock Booster T2 discovered"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | &lt;&lt; "status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | &lt;&lt; booster_t2::discoveryStatusToString( | Call, signature or argument list | Uses booster_t2::discoveryStatusToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::discoveryStatusToString |
| 54 | result.status) | Statement / continuation | Contributes result.status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; "robot_name=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_name=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;&lt; result.robot.robot_name | JSX or markup | Contributes &lt;&lt; result.robot.robot_name to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | &lt;&lt; "model=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "model=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 | &lt;&lt; result.robot.model | JSX or markup | Contributes &lt;&lt; result.robot.model to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; "serial_number=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "serial_number=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | &lt;&lt; result.robot.serial_number | JSX or markup | Contributes &lt;&lt; result.robot.serial_number to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | &lt;&lt; "sdk_compatible_version=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "sdk_compatible_version=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | &lt;&lt; result.robot.sdk_compatible_version | JSX or markup | Contributes &lt;&lt; result.robot.sdk_compatible_version to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | &lt;&lt; "network_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "network_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | &lt;&lt; result.robot.network_interface | JSX or markup | Contributes &lt;&lt; result.robot.network_interface to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | &lt;&lt; "domain_id=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "domain_id=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 84 | &lt;&lt; result.robot.domain_id | JSX or markup | Contributes &lt;&lt; result.robot.domain_id to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | &lt;&lt; "duration_ns=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "duration_ns=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | &lt;&lt; result.duration_ns | JSX or markup | Contributes &lt;&lt; result.duration_ns to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | result.status != | Statement / continuation | Contributes result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | booster_t2::DiscoveryStatus::FOUND) | Statement / continuation | Contributes booster_t2::DiscoveryStatus::FOUND) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | &lt;&lt; "[FAIL] discovery status" | JSX or markup | Contributes &lt;&lt; "[FAIL] discovery status" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | if (!result.robot.valid) | Branch, loop or handler | Controls the following block with if (!result.robot.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | &lt;&lt; "[FAIL] robot identity invalid" | JSX or markup | Contributes &lt;&lt; "[FAIL] robot identity invalid" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | if (result.robot.model != "T2") | Branch, loop or handler | Controls the following block with if (result.robot.model != "T2"). | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | &lt;&lt; "[FAIL] model" | JSX or markup | Contributes &lt;&lt; "[FAIL] model" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | if (result.duration_ns != 200000000ULL) | Branch, loop or handler | Controls the following block with if (result.duration_ns != 200000000ULL). | Can change which calls and state updates execute. | Enclosing implementation |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | &lt;&lt; "[FAIL] duration calculation" | JSX or markup | Contributes &lt;&lt; "[FAIL] duration calculation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | &lt;&lt; "[PASS] Section 06-01 discovery model" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 06-01 discovery model" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

