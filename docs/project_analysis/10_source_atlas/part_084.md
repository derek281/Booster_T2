# Source atlas · Part 84

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_083.md) · [Next part](part_085.md)

<a id="f-f34561bfe8d59a"></a>

#### 10.1153 Booster_T2/tests/test_mode_status.cpp

- Package and format — · cpp · test/development. 131 lines.
- Role test mode status — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mode_status_formatter.hpp](part_076.md#f-cf93045ef66ce7), [Booster_T2/include/booster_t2/mode_status_service.hpp](part_076.md#f-dfda2c627109fe), [Booster_T2/include/booster_t2/mode_status_store.hpp](part_076.md#f-d07188e28d3df2).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/mode_status_formatter.hpp"
    5  #include "booster_t2/mode_status_service.hpp"
    6  #include "booster_t2/mode_status_store.hpp"
    7  
    8  int main()
    9  {
   10      booster_t2::ModeStatusService service;
   11  
   12      auto result =
   13          service.query(
   14              booster_t2::StartupProfile::MOCK);
   15  
   16      std::cout
   17          << "query_state="
   18          << booster_t2::modeStatusQueryStateToString(
   19              result.query_state)
   20          << std::endl;
   21  
   22      std::cout
   23          << "mode="
   24          << result.current_mode
   25          << std::endl;
   26  
   27      std::cout
   28          << "body_control="
   29          << result.current_body_control
   30          << std::endl;
   31  
   32      std::cout
   33          << "action_count="
   34          << result.current_actions.size()
   35          << std::endl;
   36  
   37      if (
   38          result.query_state !=
   39          booster_t2::ModeStatusQueryState::OK)
   40      {
   41          std::cerr
   42              << "[FAIL] mock mode/status query"
   43              << std::endl;
   44  
   45          return 1;
   46      }
   47  
   48      if (
   49          !result.mode_valid ||
   50          !result.status_valid)
   51      {
   52          std::cerr
   53              << "[FAIL] mock validity"
   54              << std::endl;
   55  
   56          return 1;
   57      }
   58  
   59      booster_t2::ModeStatusStore store;
   60  
   61      store.update(result);
   62  
   63      auto snapshot =
   64          store.snapshot();
   65  
   66      if (!snapshot.connected)
   67      {
   68          std::cerr
   69              << "[FAIL] mode/status store"
   70              << std::endl;
   71  
   72          return 1;
   73      }
   74  
   75      booster_t2::ModeStatusFormatter formatter;
   76  
   77      auto json =
   78          formatter.toJson(snapshot);
   79  
   80      std::cout
   81          << json
   82          << std::endl;
   83  
   84      if (
   85          json.find("\"current_mode\":2")
   86          == std::string::npos)
   87      {
   88          std::cerr
   89              << "[FAIL] mode/status JSON"
   90              << std::endl;
   91  
   92          return 1;
   93      }
   94  
   95      auto real =
   96          service.query(
   97              booster_t2::StartupProfile::REAL_READONLY);
   98  
   99      if (
  100          real.query_state !=
  101          booster_t2::ModeStatusQueryState::SERVICE_UNAVAILABLE)
  102      {
  103          std::cerr
  104              << "[FAIL] real-readonly gate"
  105              << std::endl;
  106  
  107          return 1;
  108      }
  109  
  110      std::cout
  111          << "[PASS] mock mode/status"
  112          << std::endl;
  113  
  114      std::cout
  115          << "[PASS] mode/status store"
  116          << std::endl;
  117  
  118      std::cout
  119          << "[PASS] mode/status JSON"
  120          << std::endl;
  121  
  122      std::cout
  123          << "[PASS] real-readonly hardware gate"
  124          << std::endl;
  125  
  126      std::cout
  127          << "[PASS] Section 07"
  128          << std::endl;
  129  
  130      return 0;
  131  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/mode_status_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/mode_status_service.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mode_status_store.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | booster_t2::ModeStatusService service; | Statement / continuation | Contributes booster_t2::ModeStatusService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | service.query( | Call, signature or argument list | Uses service.query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.query |
| 14 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | &lt;&lt; "query_state=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "query_state=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | &lt;&lt; booster_t2::modeStatusQueryStateToString( | Call, signature or argument list | Uses booster_t2::modeStatusQueryStateToString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::modeStatusQueryStateToString |
| 19 | result.query_state) | Statement / continuation | Contributes result.query_state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | &lt;&lt; "mode=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mode=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;&lt; result.current_mode | JSX or markup | Contributes &lt;&lt; result.current_mode to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | &lt;&lt; "body_control=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "body_control=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | &lt;&lt; result.current_body_control | JSX or markup | Contributes &lt;&lt; result.current_body_control to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; "action_count=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "action_count=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;&lt; result.current_actions.size() | Call, signature or argument list | Uses result.current_actions.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | result.current_actions.size |
| 35 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | result.query_state != | Statement / continuation | Contributes result.query_state != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | booster_t2::ModeStatusQueryState::OK) | Statement / continuation | Contributes booster_t2::ModeStatusQueryState::OK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;&lt; "[FAIL] mock mode/status query" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock mode/status query" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | !result.mode_valid \|\| | Statement / continuation | Contributes !result.mode_valid \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | !result.status_valid) | Statement / continuation | Contributes !result.status_valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | &lt;&lt; "[FAIL] mock validity" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock validity" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | booster_t2::ModeStatusStore store; | Statement / continuation | Contributes booster_t2::ModeStatusStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | store.update(result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | auto snapshot = | Statement / continuation | Contributes auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | if (!snapshot.connected) | Branch, loop or handler | Controls the following block with if (!snapshot.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &lt;&lt; "[FAIL] mode/status store" | JSX or markup | Contributes &lt;&lt; "[FAIL] mode/status store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | booster_t2::ModeStatusFormatter formatter; | Statement / continuation | Contributes booster_t2::ModeStatusFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | auto json = | Statement / continuation | Contributes auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 82 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | json.find("\\"current_mode\\":2") | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 86 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | &lt;&lt; "[FAIL] mode/status JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] mode/status JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | auto real = | Statement / continuation | Contributes auto real = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | service.query( | Call, signature or argument list | Uses service.query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.query |
| 97 | booster_t2::StartupProfile::REAL_READONLY); | Statement / continuation | Contributes booster_t2::StartupProfile::REAL_READONLY); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 100 | real.query_state != | Statement / continuation | Contributes real.query_state != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | booster_t2::ModeStatusQueryState::SERVICE_UNAVAILABLE) | Statement / continuation | Contributes booster_t2::ModeStatusQueryState::SERVICE_UNAVAILABLE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | &lt;&lt; "[FAIL] real-readonly gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] real-readonly gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "[PASS] mock mode/status" | JSX or markup | Contributes &lt;&lt; "[PASS] mock mode/status" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | &lt;&lt; "[PASS] mode/status store" | JSX or markup | Contributes &lt;&lt; "[PASS] mode/status store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | &lt;&lt; "[PASS] mode/status JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] mode/status JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | &lt;&lt; "[PASS] real-readonly hardware gate" | JSX or markup | Contributes &lt;&lt; "[PASS] real-readonly hardware gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | &lt;&lt; "[PASS] Section 07" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 07" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-afbfa41fe9e90a"></a>

#### 10.1154 Booster_T2/tests/test_odometry.cpp

- Package and format — · cpp · test/development. 271 lines.
- Role test odometry — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/odometry_continuity.hpp](part_076.md#f-ff569257e63c7c), [Booster_T2/include/booster_t2/odometry_formatter.hpp](part_076.md#f-4873a47821cf03), [Booster_T2/include/booster_t2/odometry_monitor.hpp](part_076.md#f-d5d90fd44deb3b), [Booster_T2/include/booster_t2/odometry_service.hpp](part_076.md#f-41e81c2b19ad01), [Booster_T2/include/booster_t2/odometry_store.hpp](part_076.md#f-b912ab53c3a5da), [Booster_T2/include/booster_t2/odometry_validator.hpp](part_076.md#f-7e56b06e5aca69).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <limits>
    3  #include <string>
    4  
    5  #include "booster_t2/odometry_continuity.hpp"
    6  #include "booster_t2/odometry_formatter.hpp"
    7  #include "booster_t2/odometry_monitor.hpp"
    8  #include "booster_t2/odometry_service.hpp"
    9  #include "booster_t2/odometry_store.hpp"
   10  #include "booster_t2/odometry_validator.hpp"
   11  
   12  int main()
   13  {
   14      booster_t2::OdometryService service;
   15  
   16      auto sample =
   17          service.read(
   18              booster_t2::StartupProfile::MOCK);
   19  
   20      if (
   21          !sample.connected ||
   22          !sample.valid)
   23      {
   24          std::cerr
   25              << "[FAIL] mock odometry"
   26              << std::endl;
   27  
   28          return 1;
   29      }
   30  
   31      booster_t2::OdometryStore store;
   32  
   33      store.update(sample);
   34  
   35      const auto snapshot =
   36          store.snapshot();
   37  
   38      if (
   39          snapshot.sequence != 1)
   40      {
   41          std::cerr
   42              << "[FAIL] odometry store"
   43              << std::endl;
   44  
   45          return 1;
   46      }
   47  
   48      booster_t2::OdometryMonitor monitor(
   49          1000000000ULL);
   50  
   51      const auto fresh =
   52          monitor.evaluate(
   53              snapshot,
   54              1200000000ULL);
   55  
   56      if (
   57          fresh.health !=
   58          booster_t2::OdometryHealth::OK)
   59      {
   60          std::cerr
   61              << "[FAIL] fresh odometry"
   62              << std::endl;
   63  
   64          return 1;
   65      }
   66  
   67      const auto stale =
   68          monitor.evaluate(
   69              snapshot,
   70              3000000000ULL);
   71  
   72      if (
   73          stale.health !=
   74          booster_t2::OdometryHealth::STALE)
   75      {
   76          std::cerr
   77              << "[FAIL] stale odometry"
   78              << std::endl;
   79  
   80          return 1;
   81      }
   82  
   83      auto disconnected_sample =
   84          snapshot;
   85  
   86      disconnected_sample.connected =
   87          false;
   88  
   89      const auto disconnected =
   90          monitor.evaluate(
   91              disconnected_sample,
   92              1200000000ULL);
   93  
   94      if (
   95          disconnected.health !=
   96          booster_t2::OdometryHealth::DISCONNECTED)
   97      {
   98          std::cerr
   99              << "[FAIL] disconnected odometry"
  100              << std::endl;
  101  
  102          return 1;
  103      }
  104  
  105      booster_t2::OdometryValidator validator;
  106  
  107      const auto validation =
  108          validator.validate(snapshot);
  109  
  110      if (!validation.overall_valid)
  111      {
  112          std::cerr
  113              << "[FAIL] odometry validation"
  114              << std::endl;
  115  
  116          return 1;
  117      }
  118  
  119      auto invalid =
  120          snapshot;
  121  
  122      invalid.x =
  123          std::numeric_limits<double>::quiet_NaN();
  124  
  125      if (
  126          validator.validate(
  127              invalid).overall_valid)
  128      {
  129          std::cerr
  130              << "[FAIL] non-finite odometry rejection"
  131              << std::endl;
  132  
  133          return 1;
  134      }
  135  
  136      booster_t2::OdometryContinuityChecker continuity;
  137  
  138      auto current =
  139          snapshot;
  140  
  141      current.x += 0.10;
  142  
  143      current.y += 0.05;
  144  
  145      current.theta += 0.02;
  146  
  147      const auto delta =
  148          continuity.compare(
  149              snapshot,
  150              current);
  151  
  152      std::cout
  153          << "dx="
  154          << delta.dx
  155          << std::endl;
  156  
  157      std::cout
  158          << "dy="
  159          << delta.dy
  160          << std::endl;
  161  
  162      std::cout
  163          << "dtheta="
  164          << delta.dtheta
  165          << std::endl;
  166  
  167      std::cout
  168          << "distance="
  169          << delta.distance
  170          << std::endl;
  171  
  172      if (
  173          !delta.valid ||
  174          delta.jump_detected)
  175      {
  176          std::cerr
  177              << "[FAIL] normal continuity"
  178              << std::endl;
  179  
  180          return 1;
  181      }
  182  
  183      auto jumped =
  184          snapshot;
  185  
  186      jumped.x += 100.0;
  187  
  188      const auto jump_delta =
  189          continuity.compare(
  190              snapshot,
  191              jumped);
  192  
  193      if (!jump_delta.jump_detected)
  194      {
  195          std::cerr
  196              << "[FAIL] jump detection"
  197              << std::endl;
  198  
  199          return 1;
  200      }
  201  
  202      booster_t2::OdometryFormatter formatter;
  203  
  204      const auto json =
  205          formatter.toJson(
  206              snapshot,
  207              fresh,
  208              validation);
  209  
  210      std::cout
  211          << json
  212          << std::endl;
  213  
  214      if (
  215          json.find(
  216              "\"validation_pass\":true")
  217          == std::string::npos)
  218      {
  219          std::cerr
  220              << "[FAIL] odometry JSON"
  221              << std::endl;
  222  
  223          return 1;
  224      }
  225  
  226      std::cout
  227          << "[PASS] mock odometry"
  228          << std::endl;
  229  
  230      std::cout
  231          << "[PASS] odometry store"
  232          << std::endl;
  233  
  234      std::cout
  235          << "[PASS] odometry freshness"
  236          << std::endl;
  237  
  238      std::cout
  239          << "[PASS] odometry stale detection"
  240          << std::endl;
  241  
  242      std::cout
  243          << "[PASS] odometry disconnected detection"
  244          << std::endl;
  245  
  246      std::cout
  247          << "[PASS] odometry plausibility"
  248          << std::endl;
  249  
  250      std::cout
  251          << "[PASS] non-finite rejection"
  252          << std::endl;
  253  
  254      std::cout
  255          << "[PASS] continuity check"
  256          << std::endl;
  257  
  258      std::cout
  259          << "[PASS] jump detection"
  260          << std::endl;
  261  
  262      std::cout
  263          << "[PASS] odometry JSON"
  264          << std::endl;
  265  
  266      std::cout
  267          << "[PASS] Section 10"
  268          << std::endl;
  269  
  270      return 0;
  271  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/odometry_continuity.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_continuity.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/odometry_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/odometry_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/odometry_service.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/odometry_store.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "booster_t2/odometry_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | booster_t2::OdometryService service; | Statement / continuation | Contributes booster_t2::OdometryService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | auto sample = | Statement / continuation | Contributes auto sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | service.read( | Call, signature or argument list | Uses service.read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.read |
| 18 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | !sample.connected \|\| | Statement / continuation | Contributes !sample.connected \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | !sample.valid) | Statement / continuation | Contributes !sample.valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | &lt;&lt; "[FAIL] mock odometry" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock odometry" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | booster_t2::OdometryStore store; | Statement / continuation | Contributes booster_t2::OdometryStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | store.update(sample); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | snapshot.sequence != 1) | Statement / continuation | Contributes snapshot.sequence != 1) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;&lt; "[FAIL] odometry store" | JSX or markup | Contributes &lt;&lt; "[FAIL] odometry store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | booster_t2::OdometryMonitor monitor( | Call, signature or argument list | Uses monitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor |
| 49 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | const auto fresh = | Statement / continuation | Contributes const auto fresh = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 53 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | fresh.health != | Statement / continuation | Contributes fresh.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | booster_t2::OdometryHealth::OK) | Statement / continuation | Contributes booster_t2::OdometryHealth::OK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; "[FAIL] fresh odometry" | JSX or markup | Contributes &lt;&lt; "[FAIL] fresh odometry" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | const auto stale = | Statement / continuation | Contributes const auto stale = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 69 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | 3000000000ULL); | Statement / continuation | Contributes 3000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 73 | stale.health != | Statement / continuation | Contributes stale.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | booster_t2::OdometryHealth::STALE) | Statement / continuation | Contributes booster_t2::OdometryHealth::STALE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "[FAIL] stale odometry" | JSX or markup | Contributes &lt;&lt; "[FAIL] stale odometry" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | auto disconnected_sample = | Statement / continuation | Contributes auto disconnected_sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | disconnected_sample.connected = | Statement / continuation | Contributes disconnected_sample.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | const auto disconnected = | Statement / continuation | Contributes const auto disconnected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 91 | disconnected_sample, | Statement / continuation | Contributes disconnected_sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | disconnected.health != | Statement / continuation | Contributes disconnected.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | booster_t2::OdometryHealth::DISCONNECTED) | Statement / continuation | Contributes booster_t2::OdometryHealth::DISCONNECTED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; "[FAIL] disconnected odometry" | JSX or markup | Contributes &lt;&lt; "[FAIL] disconnected odometry" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | booster_t2::OdometryValidator validator; | Statement / continuation | Contributes booster_t2::OdometryValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | validator.validate(snapshot); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 111 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | &lt;&lt; "[FAIL] odometry validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] odometry validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | auto invalid = | Statement / continuation | Contributes auto invalid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | invalid.x = | Statement / continuation | Contributes invalid.x = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | std::numeric_limits&lt;double&gt;::quiet_NaN(); | Call, signature or argument list | Uses double&gt;::quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | double&gt;::quiet_NaN |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 126 | validator.validate( | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 127 | invalid).overall_valid) | Statement / continuation | Contributes invalid).overall_valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | &lt;&lt; "[FAIL] non-finite odometry rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] non-finite odometry rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | booster_t2::OdometryContinuityChecker continuity; | Statement / continuation | Contributes booster_t2::OdometryContinuityChecker continuity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | auto current = | Statement / continuation | Contributes auto current = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | current.x += 0.10; | Assignment / declaration | Sets or initializes state with current.x += 0.10;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | current.y += 0.05; | Assignment / declaration | Sets or initializes state with current.y += 0.05;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | current.theta += 0.02; | Assignment / declaration | Sets or initializes state with current.theta += 0.02;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | const auto delta = | Statement / continuation | Contributes const auto delta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | continuity.compare( | Call, signature or argument list | Uses continuity.compare in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | continuity.compare |
| 149 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | current); | Statement / continuation | Contributes current); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | &lt;&lt; "dx=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "dx=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 154 | &lt;&lt; delta.dx | JSX or markup | Contributes &lt;&lt; delta.dx to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | &lt;&lt; "dy=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "dy=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 159 | &lt;&lt; delta.dy | JSX or markup | Contributes &lt;&lt; delta.dy to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | &lt;&lt; "dtheta=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "dtheta=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | &lt;&lt; delta.dtheta | JSX or markup | Contributes &lt;&lt; delta.dtheta to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 165 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | &lt;&lt; "distance=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "distance=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 169 | &lt;&lt; delta.distance | JSX or markup | Contributes &lt;&lt; delta.distance to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 173 | !delta.valid \|\| | Statement / continuation | Contributes !delta.valid \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | delta.jump_detected) | Statement / continuation | Contributes delta.jump_detected) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | &lt;&lt; "[FAIL] normal continuity" | JSX or markup | Contributes &lt;&lt; "[FAIL] normal continuity" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 178 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | auto jumped = | Statement / continuation | Contributes auto jumped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | jumped.x += 100.0; | Assignment / declaration | Sets or initializes state with jumped.x += 100.0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | const auto jump_delta = | Statement / continuation | Contributes const auto jump_delta = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | continuity.compare( | Call, signature or argument list | Uses continuity.compare in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | continuity.compare |
| 190 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | jumped); | Statement / continuation | Contributes jumped); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | if (!jump_delta.jump_detected) | Branch, loop or handler | Controls the following block with if (!jump_delta.jump_detected). | Can change which calls and state updates execute. | Enclosing implementation |
| 194 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | &lt;&lt; "[FAIL] jump detection" | JSX or markup | Contributes &lt;&lt; "[FAIL] jump detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | booster_t2::OdometryFormatter formatter; | Statement / continuation | Contributes booster_t2::OdometryFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 206 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | fresh, | Statement / continuation | Contributes fresh, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | validation); | Statement / continuation | Contributes validation); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 215 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 216 | "\\"validation_pass\\":true") | Statement / continuation | Contributes "\\"validation_pass\\":true") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | &lt;&lt; "[FAIL] odometry JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] odometry JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 221 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | &lt;&lt; "[PASS] mock odometry" | JSX or markup | Contributes &lt;&lt; "[PASS] mock odometry" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 228 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | &lt;&lt; "[PASS] odometry store" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | &lt;&lt; "[PASS] odometry freshness" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry freshness" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 236 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | &lt;&lt; "[PASS] odometry stale detection" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry stale detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 240 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | &lt;&lt; "[PASS] odometry disconnected detection" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry disconnected detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | &lt;&lt; "[PASS] odometry plausibility" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry plausibility" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 248 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | &lt;&lt; "[PASS] non-finite rejection" | JSX or markup | Contributes &lt;&lt; "[PASS] non-finite rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 252 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | &lt;&lt; "[PASS] continuity check" | JSX or markup | Contributes &lt;&lt; "[PASS] continuity check" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 256 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | &lt;&lt; "[PASS] jump detection" | JSX or markup | Contributes &lt;&lt; "[PASS] jump detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 260 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | &lt;&lt; "[PASS] odometry JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] odometry JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 264 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | &lt;&lt; "[PASS] Section 10" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 10" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 268 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 271 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-8ccb2bb56bb5c1"></a>

#### 10.1155 Booster_T2/tests/test_omni_motion.cpp

- Package and format — · cpp · test/development. 338 lines.
- Role test omni motion — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/omni_motion_formatter.hpp](part_076.md#f-9b7ac2a5390a54), [Booster_T2/include/booster_t2/omni_motion_service.hpp](part_076.md#f-9f3586c95366b5), [Booster_T2/include/booster_t2/omni_motion_store.hpp](part_076.md#f-c8ca714c0f3e03).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cmath>
    2  #include <iostream>
    3  #include <limits>
    4  #include <string>
    5  
    6  #include "booster_t2/omni_motion_formatter.hpp"
    7  #include "booster_t2/omni_motion_service.hpp"
    8  #include "booster_t2/omni_motion_store.hpp"
    9  
   10  namespace {
   11  
   12  bool Near(
   13      float a,
   14      float b,
   15      float epsilon = 1e-5F)
   16  {
   17      return std::fabs(a - b) <= epsilon;
   18  }
   19  
   20  }  // namespace
   21  
   22  int main()
   23  {
   24      booster_t2::OmniMotionService service;
   25  
   26      /*
   27       * Gate block.
   28       */
   29      booster_t2::OmniMotionRequest blocked;
   30  
   31      blocked.vx_mps = 0.08F;
   32      blocked.vy_mps = 0.06F;
   33      blocked.vyaw_rad_s = 0.15F;
   34      blocked.duration_ms = 1000;
   35  
   36      const auto blocked_result =
   37          service.executeMock(blocked);
   38  
   39      if (
   40          blocked_result.status !=
   41              booster_t2::OmniMotionStatus::BLOCKED ||
   42          blocked_result.command_sent)
   43      {
   44          std::cerr
   45              << "[FAIL] command gate"
   46              << std::endl;
   47  
   48          return 1;
   49      }
   50  
   51      /*
   52       * Combined positive command.
   53       */
   54      booster_t2::OmniMotionRequest positive;
   55  
   56      positive.vx_mps = 0.08F;
   57      positive.vy_mps = 0.06F;
   58      positive.vyaw_rad_s = 0.15F;
   59      positive.duration_ms = 1000;
   60  
   61      positive.enable_hardware = true;
   62      positive.enable_commands = true;
   63      positive.explicit_execute = true;
   64  
   65      const auto positive_result =
   66          service.executeMock(positive);
   67  
   68      if (
   69          positive_result.status !=
   70              booster_t2::OmniMotionStatus::SUCCESS ||
   71          !Near(
   72              positive_result.commanded_vx_mps,
   73              0.08F) ||
   74          !Near(
   75              positive_result.commanded_vy_mps,
   76              0.06F) ||
   77          !Near(
   78              positive_result.commanded_vyaw_rad_s,
   79              0.15F) ||
   80          !positive_result.stop_sent)
   81      {
   82          std::cerr
   83              << "[FAIL] combined positive command"
   84              << std::endl;
   85  
   86          return 1;
   87      }
   88  
   89      /*
   90       * Combined negative command.
   91       */
   92      auto negative =
   93          positive;
   94  
   95      negative.vx_mps = -0.08F;
   96      negative.vy_mps = -0.06F;
   97      negative.vyaw_rad_s = -0.15F;
   98  
   99      const auto negative_result =
  100          service.executeMock(negative);
  101  
  102      if (
  103          negative_result.status !=
  104              booster_t2::OmniMotionStatus::SUCCESS ||
  105          !Near(
  106              negative_result.commanded_vx_mps,
  107              -0.08F) ||
  108          !Near(
  109              negative_result.commanded_vy_mps,
  110              -0.06F) ||
  111          !Near(
  112              negative_result.commanded_vyaw_rad_s,
  113              -0.15F) ||
  114          !negative_result.stop_sent)
  115      {
  116          std::cerr
  117              << "[FAIL] combined negative command"
  118              << std::endl;
  119  
  120          return 1;
  121      }
  122  
  123      /*
  124       * Single-axis requests must also remain valid.
  125       */
  126      auto vx_only =
  127          positive;
  128  
  129      vx_only.vy_mps = 0.0F;
  130      vx_only.vyaw_rad_s = 0.0F;
  131  
  132      if (
  133          service.executeMock(vx_only).status !=
  134          booster_t2::OmniMotionStatus::SUCCESS)
  135      {
  136          std::cerr
  137              << "[FAIL] vx-only compatibility"
  138              << std::endl;
  139  
  140          return 1;
  141      }
  142  
  143      auto vy_only =
  144          positive;
  145  
  146      vy_only.vx_mps = 0.0F;
  147      vy_only.vyaw_rad_s = 0.0F;
  148  
  149      if (
  150          service.executeMock(vy_only).status !=
  151          booster_t2::OmniMotionStatus::SUCCESS)
  152      {
  153          std::cerr
  154              << "[FAIL] vy-only compatibility"
  155              << std::endl;
  156  
  157          return 1;
  158      }
  159  
  160      auto yaw_only =
  161          positive;
  162  
  163      yaw_only.vx_mps = 0.0F;
  164      yaw_only.vy_mps = 0.0F;
  165  
  166      if (
  167          service.executeMock(yaw_only).status !=
  168          booster_t2::OmniMotionStatus::SUCCESS)
  169      {
  170          std::cerr
  171              << "[FAIL] yaw-only compatibility"
  172              << std::endl;
  173  
  174          return 1;
  175      }
  176  
  177      /*
  178       * Zero vector should not be treated as a motion request.
  179       */
  180      auto zero =
  181          positive;
  182  
  183      zero.vx_mps = 0.0F;
  184      zero.vy_mps = 0.0F;
  185      zero.vyaw_rad_s = 0.0F;
  186  
  187      if (
  188          service.executeMock(zero).status !=
  189          booster_t2::OmniMotionStatus::INVALID_REQUEST)
  190      {
  191          std::cerr
  192              << "[FAIL] zero-vector rejection"
  193              << std::endl;
  194  
  195          return 1;
  196      }
  197  
  198      /*
  199       * Development limit tests.
  200       */
  201      auto bad_vx =
  202          positive;
  203  
  204      bad_vx.vx_mps = 9.0F;
  205  
  206      if (
  207          service.executeMock(bad_vx).status !=
  208          booster_t2::OmniMotionStatus::INVALID_REQUEST)
  209      {
  210          std::cerr
  211              << "[FAIL] vx limit"
  212              << std::endl;
  213  
  214          return 1;
  215      }
  216  
  217      auto bad_vy =
  218          positive;
  219  
  220      bad_vy.vy_mps = 9.0F;
  221  
  222      if (
  223          service.executeMock(bad_vy).status !=
  224          booster_t2::OmniMotionStatus::INVALID_REQUEST)
  225      {
  226          std::cerr
  227              << "[FAIL] vy limit"
  228              << std::endl;
  229  
  230          return 1;
  231      }
  232  
  233      auto bad_yaw =
  234          positive;
  235  
  236      bad_yaw.vyaw_rad_s = 9.0F;
  237  
  238      if (
  239          service.executeMock(bad_yaw).status !=
  240          booster_t2::OmniMotionStatus::INVALID_REQUEST)
  241      {
  242          std::cerr
  243              << "[FAIL] vyaw limit"
  244              << std::endl;
  245  
  246          return 1;
  247      }
  248  
  249      auto zero_duration =
  250          positive;
  251  
  252      zero_duration.duration_ms = 0;
  253  
  254      if (
  255          service.executeMock(zero_duration).status !=
  256          booster_t2::OmniMotionStatus::INVALID_REQUEST)
  257      {
  258          std::cerr
  259              << "[FAIL] duration validation"
  260              << std::endl;
  261  
  262          return 1;
  263      }
  264  
  265      auto nonfinite =
  266          positive;
  267  
  268      nonfinite.vx_mps =
  269          std::numeric_limits<float>::quiet_NaN();
  270  
  271      if (
  272          service.executeMock(nonfinite).status !=
  273          booster_t2::OmniMotionStatus::INVALID_REQUEST)
  274      {
  275          std::cerr
  276              << "[FAIL] non-finite rejection"
  277              << std::endl;
  278  
  279          return 1;
  280      }
  281  
  282      booster_t2::OmniMotionStore store;
  283  
  284      store.update(negative_result);
  285  
  286      const auto snapshot =
  287          store.snapshot();
  288  
  289      if (
  290          !Near(
  291              snapshot.commanded_vx_mps,
  292              -0.08F))
  293      {
  294          std::cerr
  295              << "[FAIL] omni store"
  296              << std::endl;
  297  
  298          return 1;
  299      }
  300  
  301      booster_t2::OmniMotionFormatter formatter;
  302  
  303      const auto json =
  304          formatter.toJson(snapshot);
  305  
  306      std::cout
  307          << json
  308          << std::endl;
  309  
  310      if (
  311          json.find(
  312              "\"status\":\"SUCCESS\"")
  313          == std::string::npos)
  314      {
  315          std::cerr
  316              << "[FAIL] omni JSON"
  317              << std::endl;
  318  
  319          return 1;
  320      }
  321  
  322      std::cout << "[PASS] command gate" << std::endl;
  323      std::cout << "[PASS] combined positive command" << std::endl;
  324      std::cout << "[PASS] combined negative command" << std::endl;
  325      std::cout << "[PASS] vx-only compatibility" << std::endl;
  326      std::cout << "[PASS] vy-only compatibility" << std::endl;
  327      std::cout << "[PASS] yaw-only compatibility" << std::endl;
  328      std::cout << "[PASS] stop-after-motion" << std::endl;
  329      std::cout << "[PASS] zero-vector rejection" << std::endl;
  330      std::cout << "[PASS] component limits" << std::endl;
  331      std::cout << "[PASS] duration validation" << std::endl;
  332      std::cout << "[PASS] non-finite rejection" << std::endl;
  333      std::cout << "[PASS] omni store" << std::endl;
  334      std::cout << "[PASS] omni JSON" << std::endl;
  335      std::cout << "[PASS] Section 16" << std::endl;
  336  
  337      return 0;
  338  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cmath&gt; | Preprocessor directive | Applies #include &lt;cmath&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/omni_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/omni_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/omni_motion_store.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | bool Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 13 | float a, | Statement / continuation | Contributes float a, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | float b, | Statement / continuation | Contributes float b, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | float epsilon = 1e-5F) | Assignment / declaration | Sets or initializes state with float epsilon = 1e-5F). | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | return std::fabs(a - b) &lt;= epsilon; | Control transfer | Executes return std::fabs(a - b) &lt;= epsilon; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | booster_t2::OmniMotionService service; | Statement / continuation | Contributes booster_t2::OmniMotionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | * Gate block. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | booster_t2::OmniMotionRequest blocked; | Statement / continuation | Contributes booster_t2::OmniMotionRequest blocked; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | blocked.vx_mps = 0.08F; | Assignment / declaration | Sets or initializes state with blocked.vx_mps = 0.08F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | blocked.vy_mps = 0.06F; | Assignment / declaration | Sets or initializes state with blocked.vy_mps = 0.06F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | blocked.vyaw_rad_s = 0.15F; | Assignment / declaration | Sets or initializes state with blocked.vyaw_rad_s = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | blocked.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with blocked.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | const auto blocked_result = | Statement / continuation | Contributes const auto blocked_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | service.executeMock(blocked); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 40 | blocked_result.status != | Statement / continuation | Contributes blocked_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | booster_t2::OmniMotionStatus::BLOCKED \|\| | Statement / continuation | Contributes booster_t2::OmniMotionStatus::BLOCKED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | blocked_result.command_sent) | Statement / continuation | Contributes blocked_result.command_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; "[FAIL] command gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] command gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 52 | * Combined positive command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | booster_t2::OmniMotionRequest positive; | Statement / continuation | Contributes booster_t2::OmniMotionRequest positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | positive.vx_mps = 0.08F; | Assignment / declaration | Sets or initializes state with positive.vx_mps = 0.08F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | positive.vy_mps = 0.06F; | Assignment / declaration | Sets or initializes state with positive.vy_mps = 0.06F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | positive.vyaw_rad_s = 0.15F; | Assignment / declaration | Sets or initializes state with positive.vyaw_rad_s = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | positive.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with positive.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | positive.enable_hardware = true; | Assignment / declaration | Sets or initializes state with positive.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | positive.enable_commands = true; | Assignment / declaration | Sets or initializes state with positive.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | positive.explicit_execute = true; | Assignment / declaration | Sets or initializes state with positive.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | const auto positive_result = | Statement / continuation | Contributes const auto positive_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | service.executeMock(positive); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 69 | positive_result.status != | Statement / continuation | Contributes positive_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | booster_t2::OmniMotionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::OmniMotionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 72 | positive_result.commanded_vx_mps, | Statement / continuation | Contributes positive_result.commanded_vx_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | 0.08F) \|\| | Statement / continuation | Contributes 0.08F) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 75 | positive_result.commanded_vy_mps, | Statement / continuation | Contributes positive_result.commanded_vy_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | 0.06F) \|\| | Statement / continuation | Contributes 0.06F) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 78 | positive_result.commanded_vyaw_rad_s, | Statement / continuation | Contributes positive_result.commanded_vyaw_rad_s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | 0.15F) \|\| | Statement / continuation | Contributes 0.15F) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | !positive_result.stop_sent) | Statement / continuation | Contributes !positive_result.stop_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | &lt;&lt; "[FAIL] combined positive command" | JSX or markup | Contributes &lt;&lt; "[FAIL] combined positive command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | * Combined negative command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 91 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | auto negative = | Statement / continuation | Contributes auto negative = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | negative.vx_mps = -0.08F; | Assignment / declaration | Sets or initializes state with negative.vx_mps = -0.08F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 96 | negative.vy_mps = -0.06F; | Assignment / declaration | Sets or initializes state with negative.vy_mps = -0.06F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | negative.vyaw_rad_s = -0.15F; | Assignment / declaration | Sets or initializes state with negative.vyaw_rad_s = -0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | const auto negative_result = | Statement / continuation | Contributes const auto negative_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | service.executeMock(negative); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | negative_result.status != | Statement / continuation | Contributes negative_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | booster_t2::OmniMotionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::OmniMotionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 106 | negative_result.commanded_vx_mps, | Statement / continuation | Contributes negative_result.commanded_vx_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | -0.08F) \|\| | Statement / continuation | Contributes -0.08F) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 109 | negative_result.commanded_vy_mps, | Statement / continuation | Contributes negative_result.commanded_vy_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | -0.06F) \|\| | Statement / continuation | Contributes -0.06F) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 112 | negative_result.commanded_vyaw_rad_s, | Statement / continuation | Contributes negative_result.commanded_vyaw_rad_s, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | -0.15F) \|\| | Statement / continuation | Contributes -0.15F) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | !negative_result.stop_sent) | Statement / continuation | Contributes !negative_result.stop_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | &lt;&lt; "[FAIL] combined negative command" | JSX or markup | Contributes &lt;&lt; "[FAIL] combined negative command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 121 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 124 | * Single-axis requests must also remain valid. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | auto vx_only = | Statement / continuation | Contributes auto vx_only = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | vx_only.vy_mps = 0.0F; | Assignment / declaration | Sets or initializes state with vx_only.vy_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 130 | vx_only.vyaw_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with vx_only.vyaw_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 133 | service.executeMock(vx_only).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 134 | booster_t2::OmniMotionStatus::SUCCESS) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::SUCCESS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | &lt;&lt; "[FAIL] vx-only compatibility" | JSX or markup | Contributes &lt;&lt; "[FAIL] vx-only compatibility" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | auto vy_only = | Statement / continuation | Contributes auto vy_only = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | vy_only.vx_mps = 0.0F; | Assignment / declaration | Sets or initializes state with vy_only.vx_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 147 | vy_only.vyaw_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with vy_only.vyaw_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 150 | service.executeMock(vy_only).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 151 | booster_t2::OmniMotionStatus::SUCCESS) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::SUCCESS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | &lt;&lt; "[FAIL] vy-only compatibility" | JSX or markup | Contributes &lt;&lt; "[FAIL] vy-only compatibility" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 155 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 158 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | auto yaw_only = | Statement / continuation | Contributes auto yaw_only = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | yaw_only.vx_mps = 0.0F; | Assignment / declaration | Sets or initializes state with yaw_only.vx_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 164 | yaw_only.vy_mps = 0.0F; | Assignment / declaration | Sets or initializes state with yaw_only.vy_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 167 | service.executeMock(yaw_only).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 168 | booster_t2::OmniMotionStatus::SUCCESS) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::SUCCESS) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | &lt;&lt; "[FAIL] yaw-only compatibility" | JSX or markup | Contributes &lt;&lt; "[FAIL] yaw-only compatibility" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 175 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 178 | * Zero vector should not be treated as a motion request. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 179 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 180 | auto zero = | Statement / continuation | Contributes auto zero = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | zero.vx_mps = 0.0F; | Assignment / declaration | Sets or initializes state with zero.vx_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 184 | zero.vy_mps = 0.0F; | Assignment / declaration | Sets or initializes state with zero.vy_mps = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 185 | zero.vyaw_rad_s = 0.0F; | Assignment / declaration | Sets or initializes state with zero.vyaw_rad_s = 0.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 188 | service.executeMock(zero).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 189 | booster_t2::OmniMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | &lt;&lt; "[FAIL] zero-vector rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] zero-vector rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 196 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | * Development limit tests. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 201 | auto bad_vx = | Statement / continuation | Contributes auto bad_vx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | bad_vx.vx_mps = 9.0F; | Assignment / declaration | Sets or initializes state with bad_vx.vx_mps = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 207 | service.executeMock(bad_vx).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 208 | booster_t2::OmniMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | &lt;&lt; "[FAIL] vx limit" | JSX or markup | Contributes &lt;&lt; "[FAIL] vx limit" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 212 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 215 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | auto bad_vy = | Statement / continuation | Contributes auto bad_vy = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | bad_vy.vy_mps = 9.0F; | Assignment / declaration | Sets or initializes state with bad_vy.vy_mps = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 223 | service.executeMock(bad_vy).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 224 | booster_t2::OmniMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | &lt;&lt; "[FAIL] vy limit" | JSX or markup | Contributes &lt;&lt; "[FAIL] vy limit" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 228 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 231 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | auto bad_yaw = | Statement / continuation | Contributes auto bad_yaw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | bad_yaw.vyaw_rad_s = 9.0F; | Assignment / declaration | Sets or initializes state with bad_yaw.vyaw_rad_s = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 239 | service.executeMock(bad_yaw).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 240 | booster_t2::OmniMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | &lt;&lt; "[FAIL] vyaw limit" | JSX or markup | Contributes &lt;&lt; "[FAIL] vyaw limit" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 244 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 247 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | auto zero_duration = | Statement / continuation | Contributes auto zero_duration = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | zero_duration.duration_ms = 0; | Assignment / declaration | Sets or initializes state with zero_duration.duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 255 | service.executeMock(zero_duration).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 256 | booster_t2::OmniMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | &lt;&lt; "[FAIL] duration validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] duration validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 260 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 263 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | auto nonfinite = | Statement / continuation | Contributes auto nonfinite = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | positive; | Statement / continuation | Contributes positive; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | nonfinite.vx_mps = | Statement / continuation | Contributes nonfinite.vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | std::numeric_limits&lt;float&gt;::quiet_NaN(); | Call, signature or argument list | Uses float&gt;::quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt;::quiet_NaN |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 272 | service.executeMock(nonfinite).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 273 | booster_t2::OmniMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::OmniMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | &lt;&lt; "[FAIL] non-finite rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] non-finite rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 277 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 280 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | booster_t2::OmniMotionStore store; | Statement / continuation | Contributes booster_t2::OmniMotionStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | store.update(negative_result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 290 | !Near( | Call, signature or argument list | Uses Near in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Near |
| 291 | snapshot.commanded_vx_mps, | Statement / continuation | Contributes snapshot.commanded_vx_mps, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | -0.08F)) | Statement / continuation | Contributes -0.08F)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 294 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | &lt;&lt; "[FAIL] omni store" | JSX or markup | Contributes &lt;&lt; "[FAIL] omni store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 296 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 299 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | booster_t2::OmniMotionFormatter formatter; | Statement / continuation | Contributes booster_t2::OmniMotionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 308 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 311 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 312 | "\\"status\\":\\"SUCCESS\\"") | Statement / continuation | Contributes "\\"status\\":\\"SUCCESS\\"") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | &lt;&lt; "[FAIL] omni JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] omni JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 317 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 320 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | std::cout &lt;&lt; "[PASS] combined positive command" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] combined positive command" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | std::cout &lt;&lt; "[PASS] combined negative command" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] combined negative command" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | std::cout &lt;&lt; "[PASS] vx-only compatibility" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] vx-only compatibility" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | std::cout &lt;&lt; "[PASS] vy-only compatibility" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] vy-only compatibility" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | std::cout &lt;&lt; "[PASS] yaw-only compatibility" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] yaw-only compatibility" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | std::cout &lt;&lt; "[PASS] stop-after-motion" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] stop-after-motion" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | std::cout &lt;&lt; "[PASS] zero-vector rejection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] zero-vector rejection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | std::cout &lt;&lt; "[PASS] component limits" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] component limits" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | std::cout &lt;&lt; "[PASS] duration validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] duration validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | std::cout &lt;&lt; "[PASS] omni store" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] omni store" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | std::cout &lt;&lt; "[PASS] omni JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] omni JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | std::cout &lt;&lt; "[PASS] Section 16" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 16" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 338 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e44dc71c5a68ba"></a>

#### 10.1156 Booster_T2/tests/test_posture.cpp

- Package and format — · cpp · test/development. 163 lines.
- Role test posture — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/posture_formatter.hpp](part_076.md#f-b4a582a66abb83), [Booster_T2/include/booster_t2/posture_service.hpp](part_076.md#f-bba6b949726bbb), [Booster_T2/include/booster_t2/posture_store.hpp](part_076.md#f-f95f0bd127a443).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/posture_formatter.hpp"
    5  #include "booster_t2/posture_service.hpp"
    6  #include "booster_t2/posture_store.hpp"
    7  
    8  int main()
    9  {
   10      booster_t2::PostureService service;
   11  
   12      /*
   13       * Test 1:
   14       * commands disabled -> must be blocked.
   15       */
   16      booster_t2::PostureCommandRequest blocked;
   17  
   18      blocked.command =
   19          booster_t2::PostureCommand::ENTER_PREPARE;
   20  
   21      blocked.enable_hardware = false;
   22      blocked.enable_commands = false;
   23      blocked.explicit_execute = false;
   24  
   25      auto blocked_result =
   26          service.executeMock(blocked);
   27  
   28      if (
   29          blocked_result.status !=
   30              booster_t2::PostureCommandStatus::BLOCKED ||
   31          blocked_result.command_sent)
   32      {
   33          std::cerr
   34              << "[FAIL] command gate"
   35              << std::endl;
   36  
   37          return 1;
   38      }
   39  
   40      /*
   41       * Test 2:
   42       * prepare command with all gates enabled.
   43       */
   44      booster_t2::PostureCommandRequest prepare;
   45  
   46      prepare.command =
   47          booster_t2::PostureCommand::ENTER_PREPARE;
   48  
   49      prepare.enable_hardware = true;
   50      prepare.enable_commands = true;
   51      prepare.explicit_execute = true;
   52  
   53      auto prepare_result =
   54          service.executeMock(prepare);
   55  
   56      if (
   57          prepare_result.status !=
   58              booster_t2::PostureCommandStatus::SUCCESS ||
   59          !prepare_result.command_sent ||
   60          prepare_result.mode_after != 1 ||
   61          prepare_result.body_control_after != 2)
   62      {
   63          std::cerr
   64              << "[FAIL] prepare command"
   65              << std::endl;
   66  
   67          return 1;
   68      }
   69  
   70      /*
   71       * Test 3:
   72       * GetUp command.
   73       */
   74      booster_t2::PostureCommandRequest get_up;
   75  
   76      get_up.command =
   77          booster_t2::PostureCommand::GET_UP;
   78  
   79      get_up.enable_hardware = true;
   80      get_up.enable_commands = true;
   81      get_up.explicit_execute = true;
   82  
   83      auto get_up_result =
   84          service.executeMock(get_up);
   85  
   86      if (
   87          get_up_result.status !=
   88              booster_t2::PostureCommandStatus::SUCCESS ||
   89          !get_up_result.command_sent ||
   90          get_up_result.body_control_after != 2)
   91      {
   92          std::cerr
   93              << "[FAIL] GetUp command"
   94              << std::endl;
   95  
   96          return 1;
   97      }
   98  
   99      booster_t2::PostureStore store;
  100  
  101      store.update(get_up_result);
  102  
  103      auto snapshot =
  104          store.snapshot();
  105  
  106      if (
  107          snapshot.command !=
  108          booster_t2::PostureCommand::GET_UP)
  109      {
  110          std::cerr
  111              << "[FAIL] posture store"
  112              << std::endl;
  113  
  114          return 1;
  115      }
  116  
  117      booster_t2::PostureFormatter formatter;
  118  
  119      const auto json =
  120          formatter.toJson(snapshot);
  121  
  122      std::cout
  123          << json
  124          << std::endl;
  125  
  126      if (
  127          json.find(
  128              "\"status\":\"SUCCESS\"")
  129          == std::string::npos)
  130      {
  131          std::cerr
  132              << "[FAIL] posture JSON"
  133              << std::endl;
  134  
  135          return 1;
  136      }
  137  
  138      std::cout
  139          << "[PASS] command gate"
  140          << std::endl;
  141  
  142      std::cout
  143          << "[PASS] mock prepare command"
  144          << std::endl;
  145  
  146      std::cout
  147          << "[PASS] mock GetUp command"
  148          << std::endl;
  149  
  150      std::cout
  151          << "[PASS] posture store"
  152          << std::endl;
  153  
  154      std::cout
  155          << "[PASS] posture JSON"
  156          << std::endl;
  157  
  158      std::cout
  159          << "[PASS] Section 12"
  160          << std::endl;
  161  
  162      return 0;
  163  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/posture_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/posture_service.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/posture_store.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | booster_t2::PostureService service; | Statement / continuation | Contributes booster_t2::PostureService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * Test 1: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * commands disabled -&gt; must be blocked. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | booster_t2::PostureCommandRequest blocked; | Statement / continuation | Contributes booster_t2::PostureCommandRequest blocked; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | blocked.command = | Statement / continuation | Contributes blocked.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | booster_t2::PostureCommand::ENTER_PREPARE; | Statement / continuation | Contributes booster_t2::PostureCommand::ENTER_PREPARE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | blocked.enable_hardware = false; | Assignment / declaration | Sets or initializes state with blocked.enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | blocked.enable_commands = false; | Assignment / declaration | Sets or initializes state with blocked.enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | blocked.explicit_execute = false; | Assignment / declaration | Sets or initializes state with blocked.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | auto blocked_result = | Statement / continuation | Contributes auto blocked_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | service.executeMock(blocked); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 29 | blocked_result.status != | Statement / continuation | Contributes blocked_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | booster_t2::PostureCommandStatus::BLOCKED \|\| | Statement / continuation | Contributes booster_t2::PostureCommandStatus::BLOCKED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | blocked_result.command_sent) | Statement / continuation | Contributes blocked_result.command_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | &lt;&lt; "[FAIL] command gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] command gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 | * Test 2: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 42 | * prepare command with all gates enabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | booster_t2::PostureCommandRequest prepare; | Statement / continuation | Contributes booster_t2::PostureCommandRequest prepare; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | prepare.command = | Statement / continuation | Contributes prepare.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | booster_t2::PostureCommand::ENTER_PREPARE; | Statement / continuation | Contributes booster_t2::PostureCommand::ENTER_PREPARE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | prepare.enable_hardware = true; | Assignment / declaration | Sets or initializes state with prepare.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | prepare.enable_commands = true; | Assignment / declaration | Sets or initializes state with prepare.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | prepare.explicit_execute = true; | Assignment / declaration | Sets or initializes state with prepare.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | auto prepare_result = | Statement / continuation | Contributes auto prepare_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | service.executeMock(prepare); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 57 | prepare_result.status != | Statement / continuation | Contributes prepare_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | booster_t2::PostureCommandStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::PostureCommandStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | !prepare_result.command_sent \|\| | Statement / continuation | Contributes !prepare_result.command_sent \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | prepare_result.mode_after != 1 \|\| | Statement / continuation | Contributes prepare_result.mode_after != 1 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | prepare_result.body_control_after != 2) | Statement / continuation | Contributes prepare_result.body_control_after != 2) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &lt;&lt; "[FAIL] prepare command" | JSX or markup | Contributes &lt;&lt; "[FAIL] prepare command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | * Test 3: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | * GetUp command. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | booster_t2::PostureCommandRequest get_up; | Statement / continuation | Contributes booster_t2::PostureCommandRequest get_up; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | get_up.command = | Statement / continuation | Contributes get_up.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | booster_t2::PostureCommand::GET_UP; | Statement / continuation | Contributes booster_t2::PostureCommand::GET_UP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | get_up.enable_hardware = true; | Assignment / declaration | Sets or initializes state with get_up.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | get_up.enable_commands = true; | Assignment / declaration | Sets or initializes state with get_up.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | get_up.explicit_execute = true; | Assignment / declaration | Sets or initializes state with get_up.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | auto get_up_result = | Statement / continuation | Contributes auto get_up_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | service.executeMock(get_up); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 87 | get_up_result.status != | Statement / continuation | Contributes get_up_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | booster_t2::PostureCommandStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::PostureCommandStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | !get_up_result.command_sent \|\| | Statement / continuation | Contributes !get_up_result.command_sent \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | get_up_result.body_control_after != 2) | Statement / continuation | Contributes get_up_result.body_control_after != 2) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | &lt;&lt; "[FAIL] GetUp command" | JSX or markup | Contributes &lt;&lt; "[FAIL] GetUp command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | booster_t2::PostureStore store; | Statement / continuation | Contributes booster_t2::PostureStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | store.update(get_up_result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | auto snapshot = | Statement / continuation | Contributes auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | snapshot.command != | Statement / continuation | Contributes snapshot.command != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | booster_t2::PostureCommand::GET_UP) | Statement / continuation | Contributes booster_t2::PostureCommand::GET_UP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "[FAIL] posture store" | JSX or markup | Contributes &lt;&lt; "[FAIL] posture store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | booster_t2::PostureFormatter formatter; | Statement / continuation | Contributes booster_t2::PostureFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 127 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 128 | "\\"status\\":\\"SUCCESS\\"") | Statement / continuation | Contributes "\\"status\\":\\"SUCCESS\\"") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | &lt;&lt; "[FAIL] posture JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] posture JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | &lt;&lt; "[PASS] command gate" | JSX or markup | Contributes &lt;&lt; "[PASS] command gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | &lt;&lt; "[PASS] mock prepare command" | JSX or markup | Contributes &lt;&lt; "[PASS] mock prepare command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | &lt;&lt; "[PASS] mock GetUp command" | JSX or markup | Contributes &lt;&lt; "[PASS] mock GetUp command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | &lt;&lt; "[PASS] posture store" | JSX or markup | Contributes &lt;&lt; "[PASS] posture store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 152 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | &lt;&lt; "[PASS] posture JSON" | JSX or markup | Contributes &lt;&lt; "[PASS] posture JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 156 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | &lt;&lt; "[PASS] Section 12" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 12" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 163 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-c6b6442255fa57"></a>

#### 10.1157 Booster_T2/tests/test_remote_controller.cpp

- Package and format — · cpp · test/development. 183 lines.
- Role test remote controller — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/remote_controller_formatter.hpp](part_076.md#f-12cbd10ea6350f), [Booster_T2/include/booster_t2/remote_controller_monitor.hpp](part_076.md#f-1f43e5aba84256), [Booster_T2/include/booster_t2/remote_controller_service.hpp](part_076.md#f-9e09f21f89e48f), [Booster_T2/include/booster_t2/remote_controller_store.hpp](part_076.md#f-60ff87f556f31f), [Booster_T2/include/booster_t2/remote_controller_validator.hpp](part_076.md#f-07de86e391abf5).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <limits>
    3  #include <string>
    4  
    5  #include "booster_t2/remote_controller_formatter.hpp"
    6  #include "booster_t2/remote_controller_monitor.hpp"
    7  #include "booster_t2/remote_controller_service.hpp"
    8  #include "booster_t2/remote_controller_store.hpp"
    9  #include "booster_t2/remote_controller_validator.hpp"
   10  
   11  int main()
   12  {
   13      booster_t2::RemoteControllerService service;
   14  
   15      auto sample =
   16          service.read(
   17              booster_t2::StartupProfile::MOCK);
   18  
   19      if (!sample.connected || !sample.valid)
   20      {
   21          std::cerr
   22              << "[FAIL] mock controller"
   23              << std::endl;
   24          return 1;
   25      }
   26  
   27      if (sample.event != 0x600 || !sample.a)
   28      {
   29          std::cerr
   30              << "[FAIL] mock event/button"
   31              << std::endl;
   32          return 1;
   33      }
   34  
   35      booster_t2::RemoteControllerStore store;
   36  
   37      store.update(sample);
   38  
   39      auto snapshot =
   40          store.snapshot();
   41  
   42      if (snapshot.sequence != 1)
   43      {
   44          std::cerr
   45              << "[FAIL] controller store"
   46              << std::endl;
   47          return 1;
   48      }
   49  
   50      booster_t2::RemoteControllerMonitor monitor;
   51  
   52      auto fresh =
   53          monitor.evaluate(
   54              snapshot,
   55              1200000000ULL);
   56  
   57      if (
   58          fresh.health !=
   59          booster_t2::RemoteControllerHealth::OK)
   60      {
   61          std::cerr
   62              << "[FAIL] freshness"
   63              << std::endl;
   64          return 1;
   65      }
   66  
   67      auto stale =
   68          monitor.evaluate(
   69              snapshot,
   70              3000000000ULL);
   71  
   72      if (
   73          stale.health !=
   74          booster_t2::RemoteControllerHealth::STALE)
   75      {
   76          std::cerr
   77              << "[FAIL] stale detection"
   78              << std::endl;
   79          return 1;
   80      }
   81  
   82      auto disconnected_sample =
   83          snapshot;
   84  
   85      disconnected_sample.connected =
   86          false;
   87  
   88      auto disconnected =
   89          monitor.evaluate(
   90              disconnected_sample,
   91              1200000000ULL);
   92  
   93      if (
   94          disconnected.health !=
   95          booster_t2::RemoteControllerHealth::DISCONNECTED)
   96      {
   97          std::cerr
   98              << "[FAIL] disconnect detection"
   99              << std::endl;
  100          return 1;
  101      }
  102  
  103      booster_t2::RemoteControllerValidator validator;
  104  
  105      auto validation =
  106          validator.validate(snapshot);
  107  
  108      if (!validation.overall_valid)
  109      {
  110          std::cerr
  111              << "[FAIL] controller validation"
  112              << std::endl;
  113          return 1;
  114      }
  115  
  116      auto bad_range =
  117          snapshot;
  118  
  119      bad_range.lx = 9.0F;
  120  
  121      if (
  122          validator.validate(
  123              bad_range).overall_valid)
  124      {
  125          std::cerr
  126              << "[FAIL] axis range rejection"
  127              << std::endl;
  128          return 1;
  129      }
  130  
  131      auto bad_nan =
  132          snapshot;
  133  
  134      bad_nan.rx =
  135          std::numeric_limits<float>::quiet_NaN();
  136  
  137      if (
  138          validator.validate(
  139              bad_nan).overall_valid)
  140      {
  141          std::cerr
  142              << "[FAIL] NaN rejection"
  143              << std::endl;
  144          return 1;
  145      }
  146  
  147      booster_t2::RemoteControllerFormatter formatter;
  148  
  149      auto json =
  150          formatter.toJson(
  151              snapshot,
  152              fresh,
  153              validation);
  154  
  155      std::cout
  156          << json
  157          << std::endl;
  158  
  159      if (
  160          json.find(
  161              "\"validation_pass\":true")
  162          == std::string::npos)
  163      {
  164          std::cerr
  165              << "[FAIL] JSON"
  166              << std::endl;
  167          return 1;
  168      }
  169  
  170      std::cout << "[PASS] mock controller" << std::endl;
  171      std::cout << "[PASS] event decoding" << std::endl;
  172      std::cout << "[PASS] controller store" << std::endl;
  173      std::cout << "[PASS] freshness" << std::endl;
  174      std::cout << "[PASS] stale detection" << std::endl;
  175      std::cout << "[PASS] disconnected detection" << std::endl;
  176      std::cout << "[PASS] axis validation" << std::endl;
  177      std::cout << "[PASS] out-of-range rejection" << std::endl;
  178      std::cout << "[PASS] non-finite rejection" << std::endl;
  179      std::cout << "[PASS] controller JSON" << std::endl;
  180      std::cout << "[PASS] Section 11" << std::endl;
  181  
  182      return 0;
  183  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;limits&gt; | Preprocessor directive | Applies #include &lt;limits&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/remote_controller_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/remote_controller_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/remote_controller_service.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/remote_controller_store.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/remote_controller_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/remote_controller_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | booster_t2::RemoteControllerService service; | Statement / continuation | Contributes booster_t2::RemoteControllerService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | auto sample = | Statement / continuation | Contributes auto sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | service.read( | Call, signature or argument list | Uses service.read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.read |
| 17 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | if (!sample.connected \|\| !sample.valid) | Branch, loop or handler | Controls the following block with if (!sample.connected \|\| !sample.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | &lt;&lt; "[FAIL] mock controller" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock controller" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | if (sample.event != 0x600 \|\| !sample.a) | Branch, loop or handler | Controls the following block with if (sample.event != 0x600 \|\| !sample.a). | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | &lt;&lt; "[FAIL] mock event/button" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock event/button" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | booster_t2::RemoteControllerStore store; | Statement / continuation | Contributes booster_t2::RemoteControllerStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | store.update(sample); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | auto snapshot = | Statement / continuation | Contributes auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if (snapshot.sequence != 1) | Branch, loop or handler | Controls the following block with if (snapshot.sequence != 1). | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; "[FAIL] controller store" | JSX or markup | Contributes &lt;&lt; "[FAIL] controller store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | booster_t2::RemoteControllerMonitor monitor; | Statement / continuation | Contributes booster_t2::RemoteControllerMonitor monitor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | auto fresh = | Statement / continuation | Contributes auto fresh = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 54 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | fresh.health != | Statement / continuation | Contributes fresh.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | booster_t2::RemoteControllerHealth::OK) | Statement / continuation | Contributes booster_t2::RemoteControllerHealth::OK) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;&lt; "[FAIL] freshness" | JSX or markup | Contributes &lt;&lt; "[FAIL] freshness" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | auto stale = | Statement / continuation | Contributes auto stale = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 69 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | 3000000000ULL); | Statement / continuation | Contributes 3000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 73 | stale.health != | Statement / continuation | Contributes stale.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | booster_t2::RemoteControllerHealth::STALE) | Statement / continuation | Contributes booster_t2::RemoteControllerHealth::STALE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "[FAIL] stale detection" | JSX or markup | Contributes &lt;&lt; "[FAIL] stale detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | auto disconnected_sample = | Statement / continuation | Contributes auto disconnected_sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | disconnected_sample.connected = | Statement / continuation | Contributes disconnected_sample.connected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | auto disconnected = | Statement / continuation | Contributes auto disconnected = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 90 | disconnected_sample, | Statement / continuation | Contributes disconnected_sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 94 | disconnected.health != | Statement / continuation | Contributes disconnected.health != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | booster_t2::RemoteControllerHealth::DISCONNECTED) | Statement / continuation | Contributes booster_t2::RemoteControllerHealth::DISCONNECTED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | &lt;&lt; "[FAIL] disconnect detection" | JSX or markup | Contributes &lt;&lt; "[FAIL] disconnect detection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | booster_t2::RemoteControllerValidator validator; | Statement / continuation | Contributes booster_t2::RemoteControllerValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | auto validation = | Statement / continuation | Contributes auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | validator.validate(snapshot); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | if (!validation.overall_valid) | Branch, loop or handler | Controls the following block with if (!validation.overall_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "[FAIL] controller validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] controller validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 114 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | auto bad_range = | Statement / continuation | Contributes auto bad_range = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | bad_range.lx = 9.0F; | Assignment / declaration | Sets or initializes state with bad_range.lx = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 122 | validator.validate( | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 123 | bad_range).overall_valid) | Statement / continuation | Contributes bad_range).overall_valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | &lt;&lt; "[FAIL] axis range rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] axis range rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 127 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 128 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | auto bad_nan = | Statement / continuation | Contributes auto bad_nan = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | snapshot; | Statement / continuation | Contributes snapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | bad_nan.rx = | Statement / continuation | Contributes bad_nan.rx = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | std::numeric_limits&lt;float&gt;::quiet_NaN(); | Call, signature or argument list | Uses float&gt;::quiet_NaN in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | float&gt;::quiet_NaN |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 138 | validator.validate( | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 139 | bad_nan).overall_valid) | Statement / continuation | Contributes bad_nan).overall_valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | &lt;&lt; "[FAIL] NaN rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] NaN rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | booster_t2::RemoteControllerFormatter formatter; | Statement / continuation | Contributes booster_t2::RemoteControllerFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | auto json = | Statement / continuation | Contributes auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 151 | snapshot, | Statement / continuation | Contributes snapshot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | fresh, | Statement / continuation | Contributes fresh, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | validation); | Statement / continuation | Contributes validation); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 160 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 161 | "\\"validation_pass\\":true") | Statement / continuation | Contributes "\\"validation_pass\\":true") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | &lt;&lt; "[FAIL] JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 166 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 167 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | std::cout &lt;&lt; "[PASS] mock controller" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] mock controller" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | std::cout &lt;&lt; "[PASS] event decoding" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] event decoding" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | std::cout &lt;&lt; "[PASS] controller store" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] controller store" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | std::cout &lt;&lt; "[PASS] freshness" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] freshness" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | std::cout &lt;&lt; "[PASS] stale detection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] stale detection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | std::cout &lt;&lt; "[PASS] disconnected detection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] disconnected detection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | std::cout &lt;&lt; "[PASS] axis validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] axis validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | std::cout &lt;&lt; "[PASS] out-of-range rejection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] out-of-range rejection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] non-finite rejection" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | std::cout &lt;&lt; "[PASS] controller JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] controller JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | std::cout &lt;&lt; "[PASS] Section 11" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 11" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 183 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-59431d32b0f419"></a>

#### 10.1158 Booster_T2/tests/test_replay_framework.cpp

- Package and format — · cpp · test/development. 344 lines.
- Role test replay framework — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/replay_data.hpp](part_076.md#f-5caef54e77f72b), [Booster_T2/include/booster_t2/replay_engine.hpp](part_076.md#f-c8b1ff1acc8aa5), [Booster_T2/include/booster_t2/replay_formatter.hpp](part_076.md#f-7ba2e92b1dd4f7), [Booster_T2/include/booster_t2/replay_loader.hpp](part_076.md#f-eef388a89a1254), [Booster_T2/include/booster_t2/replay_validator.hpp](part_076.md#f-0feb81e168fc16).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <filesystem>
    2  #include <fstream>
    3  #include <iostream>
    4  #include <string>
    5  #include <vector>
    6  
    7  #include "booster_t2/replay_data.hpp"
    8  #include "booster_t2/replay_loader.hpp"
    9  #include "booster_t2/replay_validator.hpp"
   10  #include "booster_t2/replay_engine.hpp"
   11  #include "booster_t2/replay_formatter.hpp"
   12  
   13  
   14  using namespace booster_t2;
   15  
   16  
   17  int main()
   18  {
   19      const std::filesystem::path path =
   20          "/tmp/booster_t2_section31.jsonl";
   21  
   22      {
   23          std::ofstream out(path);
   24  
   25          out
   26              << "{\"timestamp_ns\":1000000001,"
   27              << "\"sequence\":1,"
   28              << "\"source\":\"imu\","
   29              << "\"payload\":{\"valid\":true,\"roll\":0.01}}\n";
   30  
   31          out
   32              << "{\"timestamp_ns\":1000000002,"
   33              << "\"sequence\":2,"
   34              << "\"source\":\"odometry\","
   35              << "\"payload\":{\"x\":1.0,\"y\":2.0}}\n";
   36  
   37          out
   38              << "{\"timestamp_ns\":1000000003,"
   39              << "\"sequence\":3,"
   40              << "\"source\":\"gamepad_teleop\","
   41              << "\"payload\":{\"motion_authorized\":false,"
   42              << "\"stop_required\":true}}\n";
   43  
   44          out
   45              << "{\"timestamp_ns\":1000000004,"
   46              << "\"sequence\":4,"
   47              << "\"source\":\"locomotion_supervisor\","
   48              << "\"payload\":{\"authorized\":false}}\n";
   49      }
   50  
   51  
   52      ReplayLoader loader;
   53  
   54  
   55      if(!loader.Load(path.string()))
   56      {
   57          std::cout
   58              << "[FAIL] Section 30 JSONL load"
   59              << std::endl;
   60  
   61          return 1;
   62      }
   63  
   64  
   65      if(
   66          !loader.IsLoaded() ||
   67          loader.Frames().size() != 4 ||
   68          loader.Artifact().frame_count != 4)
   69      {
   70          std::cout
   71              << "[FAIL] replay loader state"
   72              << std::endl;
   73  
   74          return 1;
   75      }
   76  
   77  
   78      std::cout
   79          << "[PASS] Section 30 JSONL loading"
   80          << std::endl;
   81  
   82  
   83      const auto& frames =
   84          loader.Frames();
   85  
   86  
   87      if(
   88          frames[0].sequence != 1 ||
   89          frames[0].timestamp != 1000000001ULL ||
   90          frames[0].source != "imu" ||
   91          frames[0].channel != ReplayChannel::IMU)
   92      {
   93          std::cout
   94              << "[FAIL] IMU frame preservation"
   95              << std::endl;
   96  
   97          return 1;
   98      }
   99  
  100  
  101      if(
  102          frames[2].source != "gamepad_teleop" ||
  103          frames[2].channel !=
  104              ReplayChannel::GAMEPAD_TELEOP)
  105      {
  106          std::cout
  107              << "[FAIL] gamepad source mapping"
  108              << std::endl;
  109  
  110          return 1;
  111      }
  112  
  113  
  114      if(
  115          frames[3].source !=
  116              "locomotion_supervisor" ||
  117          frames[3].channel !=
  118              ReplayChannel::LOCOMOTION_SUPERVISOR)
  119      {
  120          std::cout
  121              << "[FAIL] supervisor source mapping"
  122              << std::endl;
  123  
  124          return 1;
  125      }
  126  
  127  
  128      ReplayValidator validator;
  129  
  130  
  131      const auto validation =
  132          validator.Validate(
  133              loader.Artifact(),
  134              frames);
  135  
  136  
  137      if(!validation.valid)
  138      {
  139          std::cout
  140              << "[FAIL] replay validation: "
  141              << validation.reason
  142              << std::endl;
  143  
  144          return 1;
  145      }
  146  
  147  
  148      std::cout
  149          << "[PASS] replay validation"
  150          << std::endl;
  151  
  152  
  153      ReplayEngine engine;
  154  
  155  
  156      if(!engine.Load(frames))
  157      {
  158          std::cout
  159              << "[FAIL] engine load"
  160              << std::endl;
  161  
  162          return 1;
  163      }
  164  
  165  
  166      if(!engine.Start())
  167      {
  168          std::cout
  169              << "[FAIL] engine start"
  170              << std::endl;
  171  
  172          return 1;
  173      }
  174  
  175  
  176      const ReplayFrame* current =
  177          engine.CurrentFrame();
  178  
  179  
  180      if(
  181          current == nullptr ||
  182          current->sequence != 1)
  183      {
  184          std::cout
  185              << "[FAIL] first replay frame"
  186              << std::endl;
  187  
  188          return 1;
  189      }
  190  
  191  
  192      std::cout
  193          << ReplayFormatter::FormatFrame(
  194                 *current)
  195          << std::endl;
  196  
  197  
  198      if(!engine.Step())
  199      {
  200          std::cout
  201              << "[FAIL] replay step 2"
  202              << std::endl;
  203  
  204          return 1;
  205      }
  206  
  207  
  208      current =
  209          engine.CurrentFrame();
  210  
  211  
  212      if(
  213          current == nullptr ||
  214          current->sequence != 2)
  215      {
  216          std::cout
  217              << "[FAIL] replay ordering"
  218              << std::endl;
  219  
  220          return 1;
  221      }
  222  
  223  
  224      while(
  225          engine.State() ==
  226          ReplayRuntimeState::RUNNING)
  227      {
  228          if(!engine.Step())
  229          {
  230              std::cout
  231                  << "[FAIL] replay step"
  232                  << std::endl;
  233  
  234              return 1;
  235          }
  236      }
  237  
  238  
  239      if(
  240          engine.State() !=
  241          ReplayRuntimeState::FINISHED)
  242      {
  243          std::cout
  244              << "[FAIL] finished state"
  245              << std::endl;
  246  
  247          return 1;
  248      }
  249  
  250  
  251      std::cout
  252          << "[PASS] replay ordering"
  253          << std::endl;
  254  
  255      std::cout
  256          << "[PASS] finished state"
  257          << std::endl;
  258  
  259  
  260      /*
  261       * Generic future source must remain replayable.
  262       */
  263      if(
  264          ReplayChannelFromSource(
  265              "future_sensor") !=
  266          ReplayChannel::GENERIC)
  267      {
  268          std::cout
  269              << "[FAIL] generic future source"
  270              << std::endl;
  271  
  272          return 1;
  273      }
  274  
  275  
  276      std::cout
  277          << "[PASS] generic source support"
  278          << std::endl;
  279  
  280  
  281      /*
  282       * Invalid sequence ordering.
  283       */
  284      auto invalid =
  285          frames;
  286  
  287      invalid[2].sequence = 1;
  288  
  289  
  290      if(
  291          validator.Validate(
  292              loader.Artifact(),
  293              invalid).valid)
  294      {
  295          std::cout
  296              << "[FAIL] invalid sequence accepted"
  297              << std::endl;
  298  
  299          return 1;
  300      }
  301  
  302  
  303      std::cout
  304          << "[PASS] invalid sequence rejected"
  305          << std::endl;
  306  
  307  
  308      /*
  309       * Invalid timestamp ordering.
  310       */
  311      invalid =
  312          frames;
  313  
  314      invalid[2].timestamp = 1;
  315  
  316  
  317      if(
  318          validator.Validate(
  319              loader.Artifact(),
  320              invalid).valid)
  321      {
  322          std::cout
  323              << "[FAIL] invalid timestamp accepted"
  324              << std::endl;
  325  
  326          return 1;
  327      }
  328  
  329  
  330      std::cout
  331          << "[PASS] invalid timestamp rejected"
  332          << std::endl;
  333  
  334  
  335      std::filesystem::remove(path);
  336  
  337  
  338      std::cout
  339          << "[PASS] Section 31 replay framework"
  340          << std::endl;
  341  
  342  
  343      return 0;
  344  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;filesystem&gt; | Preprocessor directive | Applies #include &lt;filesystem&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;fstream&gt; | Preprocessor directive | Applies #include &lt;fstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include "booster_t2/replay_data.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_data.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/replay_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/replay_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "booster_t2/replay_engine.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_engine.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 | #include "booster_t2/replay_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/replay_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | const std::filesystem::path path = | Statement / continuation | Contributes const std::filesystem::path path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | "/tmp/booster_t2_section31.jsonl"; | Statement / continuation | Contributes "/tmp/booster_t2_section31.jsonl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::ofstream out(path); | Call, signature or argument list | Uses out in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | out |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | &lt;&lt; "{\\"timestamp_ns\\":1000000001," | JSX or markup | Contributes &lt;&lt; "{\\"timestamp_ns\\":1000000001," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;&lt; "\\"sequence\\":1," | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":1," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\"source\\":\\"imu\\"," | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"imu\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; "\\"payload\\":{\\"valid\\":true,\\"roll\\":0.01}}\\n"; | JSX or markup | Contributes &lt;&lt; "\\"payload\\":{\\"valid\\":true,\\"roll\\":0.01}}\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | &lt;&lt; "{\\"timestamp_ns\\":1000000002," | JSX or markup | Contributes &lt;&lt; "{\\"timestamp_ns\\":1000000002," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; "\\"sequence\\":2," | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":2," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; "\\"source\\":\\"odometry\\"," | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"odometry\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; "\\"payload\\":{\\"x\\":1.0,\\"y\\":2.0}}\\n"; | JSX or markup | Contributes &lt;&lt; "\\"payload\\":{\\"x\\":1.0,\\"y\\":2.0}}\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | &lt;&lt; "{\\"timestamp_ns\\":1000000003," | JSX or markup | Contributes &lt;&lt; "{\\"timestamp_ns\\":1000000003," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; "\\"sequence\\":3," | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":3," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;&lt; "\\"source\\":\\"gamepad_teleop\\"," | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"gamepad_teleop\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | &lt;&lt; "\\"payload\\":{\\"motion_authorized\\":false," | JSX or markup | Contributes &lt;&lt; "\\"payload\\":{\\"motion_authorized\\":false," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | &lt;&lt; "\\"stop_required\\":true}}\\n"; | JSX or markup | Contributes &lt;&lt; "\\"stop_required\\":true}}\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | out | Statement / continuation | Contributes out to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; "{\\"timestamp_ns\\":1000000004," | JSX or markup | Contributes &lt;&lt; "{\\"timestamp_ns\\":1000000004," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | &lt;&lt; "\\"sequence\\":4," | JSX or markup | Contributes &lt;&lt; "\\"sequence\\":4," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; "\\"source\\":\\"locomotion_supervisor\\"," | JSX or markup | Contributes &lt;&lt; "\\"source\\":\\"locomotion_supervisor\\"," to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; "\\"payload\\":{\\"authorized\\":false}}\\n"; | JSX or markup | Contributes &lt;&lt; "\\"payload\\":{\\"authorized\\":false}}\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | ReplayLoader loader; | Statement / continuation | Contributes ReplayLoader loader; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if(!loader.Load(path.string())) | Branch, loop or handler | Controls the following block with if(!loader.Load(path.string())). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; "[FAIL] Section 30 JSONL load" | JSX or markup | Contributes &lt;&lt; "[FAIL] Section 30 JSONL load" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 66 | !loader.IsLoaded() \|\| | Call, signature or argument list | Uses loader.IsLoaded in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.IsLoaded |
| 67 | loader.Frames().size() != 4 \|\| | Call, signature or argument list | Uses loader.Frames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Frames |
| 68 | loader.Artifact().frame_count != 4) | Call, signature or argument list | Uses loader.Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Artifact |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;&lt; "[FAIL] replay loader state" | JSX or markup | Contributes &lt;&lt; "[FAIL] replay loader state" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | &lt;&lt; "[PASS] Section 30 JSONL loading" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 30 JSONL loading" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | const auto& frames = | Statement / continuation | Contributes const auto& frames = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | loader.Frames(); | Call, signature or argument list | Uses loader.Frames in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Frames |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 88 | frames[0].sequence != 1 \|\| | Statement / continuation | Contributes frames[0].sequence != 1 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | frames[0].timestamp != 1000000001ULL \|\| | Statement / continuation | Contributes frames[0].timestamp != 1000000001ULL \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | frames[0].source != "imu" \|\| | Statement / continuation | Contributes frames[0].source != "imu" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | frames[0].channel != ReplayChannel::IMU) | Statement / continuation | Contributes frames[0].channel != ReplayChannel::IMU) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | &lt;&lt; "[FAIL] IMU frame preservation" | JSX or markup | Contributes &lt;&lt; "[FAIL] IMU frame preservation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 102 | frames[2].source != "gamepad_teleop" \|\| | Statement / continuation | Contributes frames[2].source != "gamepad_teleop" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | frames[2].channel != | Statement / continuation | Contributes frames[2].channel != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | ReplayChannel::GAMEPAD_TELEOP) | Statement / continuation | Contributes ReplayChannel::GAMEPAD_TELEOP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | &lt;&lt; "[FAIL] gamepad source mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] gamepad source mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 115 | frames[3].source != | Statement / continuation | Contributes frames[3].source != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | "locomotion_supervisor" \|\| | Statement / continuation | Contributes "locomotion_supervisor" \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | frames[3].channel != | Statement / continuation | Contributes frames[3].channel != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | ReplayChannel::LOCOMOTION_SUPERVISOR) | Statement / continuation | Contributes ReplayChannel::LOCOMOTION_SUPERVISOR) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | &lt;&lt; "[FAIL] supervisor source mapping" | JSX or markup | Contributes &lt;&lt; "[FAIL] supervisor source mapping" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 122 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 125 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | ReplayValidator validator; | Statement / continuation | Contributes ReplayValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | validator.Validate( | Call, signature or argument list | Uses validator.Validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.Validate |
| 133 | loader.Artifact(), | Call, signature or argument list | Uses loader.Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Artifact |
| 134 | frames); | Statement / continuation | Contributes frames); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | if(!validation.valid) | Branch, loop or handler | Controls the following block with if(!validation.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 138 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | &lt;&lt; "[FAIL] replay validation: " | JSX or markup | Contributes &lt;&lt; "[FAIL] replay validation: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | &lt;&lt; validation.reason | JSX or markup | Contributes &lt;&lt; validation.reason to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | &lt;&lt; "[PASS] replay validation" | JSX or markup | Contributes &lt;&lt; "[PASS] replay validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | ReplayEngine engine; | Statement / continuation | Contributes ReplayEngine engine; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | if(!engine.Load(frames)) | Branch, loop or handler | Controls the following block with if(!engine.Load(frames)). | Can change which calls and state updates execute. | Enclosing implementation |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | &lt;&lt; "[FAIL] engine load" | JSX or markup | Contributes &lt;&lt; "[FAIL] engine load" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 163 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | if(!engine.Start()) | Branch, loop or handler | Controls the following block with if(!engine.Start()). | Can change which calls and state updates execute. | Enclosing implementation |
| 167 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | &lt;&lt; "[FAIL] engine start" | JSX or markup | Contributes &lt;&lt; "[FAIL] engine start" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 173 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | const ReplayFrame* current = | Statement / continuation | Contributes const ReplayFrame* current = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | engine.CurrentFrame(); | Call, signature or argument list | Uses engine.CurrentFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | engine.CurrentFrame |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 181 | current == nullptr \|\| | Statement / continuation | Contributes current == nullptr \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | current-&gt;sequence != 1) | Statement / continuation | Contributes current-&gt;sequence != 1) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | &lt;&lt; "[FAIL] first replay frame" | JSX or markup | Contributes &lt;&lt; "[FAIL] first replay frame" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 186 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 189 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | &lt;&lt; ReplayFormatter::FormatFrame( | Call, signature or argument list | Uses ReplayFormatter::FormatFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayFormatter::FormatFrame |
| 194 | *current) | Statement / continuation | Contributes *current) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 198 | if(!engine.Step()) | Branch, loop or handler | Controls the following block with if(!engine.Step()). | Can change which calls and state updates execute. | Enclosing implementation |
| 199 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | &lt;&lt; "[FAIL] replay step 2" | JSX or markup | Contributes &lt;&lt; "[FAIL] replay step 2" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 202 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 205 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | current = | Statement / continuation | Contributes current = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | engine.CurrentFrame(); | Call, signature or argument list | Uses engine.CurrentFrame in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | engine.CurrentFrame |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 213 | current == nullptr \|\| | Statement / continuation | Contributes current == nullptr \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | current-&gt;sequence != 2) | Statement / continuation | Contributes current-&gt;sequence != 2) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | &lt;&lt; "[FAIL] replay ordering" | JSX or markup | Contributes &lt;&lt; "[FAIL] replay ordering" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 218 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 221 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | while( | Branch, loop or handler | Controls the following block with while(. | Can change which calls and state updates execute. | Enclosing implementation |
| 225 | engine.State() == | Call, signature or argument list | Uses engine.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | engine.State |
| 226 | ReplayRuntimeState::RUNNING) | Statement / continuation | Contributes ReplayRuntimeState::RUNNING) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | if(!engine.Step()) | Branch, loop or handler | Controls the following block with if(!engine.Step()). | Can change which calls and state updates execute. | Enclosing implementation |
| 229 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | &lt;&lt; "[FAIL] replay step" | JSX or markup | Contributes &lt;&lt; "[FAIL] replay step" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 232 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 235 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 240 | engine.State() != | Call, signature or argument list | Uses engine.State in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | engine.State |
| 241 | ReplayRuntimeState::FINISHED) | Statement / continuation | Contributes ReplayRuntimeState::FINISHED) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | &lt;&lt; "[FAIL] finished state" | JSX or markup | Contributes &lt;&lt; "[FAIL] finished state" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 245 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 248 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 251 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | &lt;&lt; "[PASS] replay ordering" | JSX or markup | Contributes &lt;&lt; "[PASS] replay ordering" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 253 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | &lt;&lt; "[PASS] finished state" | JSX or markup | Contributes &lt;&lt; "[PASS] finished state" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 257 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 261 | * Generic future source must remain replayable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 263 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 264 | ReplayChannelFromSource( | Call, signature or argument list | Uses ReplayChannelFromSource in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ReplayChannelFromSource |
| 265 | "future_sensor") != | Statement / continuation | Contributes "future_sensor") != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | ReplayChannel::GENERIC) | Statement / continuation | Contributes ReplayChannel::GENERIC) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | &lt;&lt; "[FAIL] generic future source" | JSX or markup | Contributes &lt;&lt; "[FAIL] generic future source" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 270 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | &lt;&lt; "[PASS] generic source support" | JSX or markup | Contributes &lt;&lt; "[PASS] generic source support" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 278 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 282 | * Invalid sequence ordering. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 283 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 284 | auto invalid = | Statement / continuation | Contributes auto invalid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | frames; | Statement / continuation | Contributes frames; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | invalid[2].sequence = 1; | Assignment / declaration | Sets or initializes state with invalid[2].sequence = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 291 | validator.Validate( | Call, signature or argument list | Uses validator.Validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.Validate |
| 292 | loader.Artifact(), | Call, signature or argument list | Uses loader.Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Artifact |
| 293 | invalid).valid) | Statement / continuation | Contributes invalid).valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | &lt;&lt; "[FAIL] invalid sequence accepted" | JSX or markup | Contributes &lt;&lt; "[FAIL] invalid sequence accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 297 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 298 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 299 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 300 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | &lt;&lt; "[PASS] invalid sequence rejected" | JSX or markup | Contributes &lt;&lt; "[PASS] invalid sequence rejected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 305 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 309 | * Invalid timestamp ordering. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 310 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 311 | invalid = | Statement / continuation | Contributes invalid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | frames; | Statement / continuation | Contributes frames; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | invalid[2].timestamp = 1; | Assignment / declaration | Sets or initializes state with invalid[2].timestamp = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | if( | Branch, loop or handler | Controls the following block with if(. | Can change which calls and state updates execute. | Enclosing implementation |
| 318 | validator.Validate( | Call, signature or argument list | Uses validator.Validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.Validate |
| 319 | loader.Artifact(), | Call, signature or argument list | Uses loader.Artifact in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | loader.Artifact |
| 320 | invalid).valid) | Statement / continuation | Contributes invalid).valid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | &lt;&lt; "[FAIL] invalid timestamp accepted" | JSX or markup | Contributes &lt;&lt; "[FAIL] invalid timestamp accepted" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 324 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 327 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | &lt;&lt; "[PASS] invalid timestamp rejected" | JSX or markup | Contributes &lt;&lt; "[PASS] invalid timestamp rejected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 332 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | std::filesystem::remove(path); | Call, signature or argument list | Uses std::filesystem::remove in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::remove |
| 336 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | &lt;&lt; "[PASS] Section 31 replay framework" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 31 replay framework" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 340 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 344 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-bd28e99dc7b4d1"></a>

#### 10.1159 Booster_T2/tests/test_speed_limits.cpp

- Package and format — · cpp · test/development. 126 lines.
- Role test speed limits — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_validator.hpp](part_075.md#f-51cee108aba957), [Booster_T2/include/booster_t2/linear_motion_validator.hpp](part_075.md#f-154adfab525797), [Booster_T2/include/booster_t2/locomotion_supervisor.hpp](part_075.md#f-9f4b437345e5ab), [Booster_T2/include/booster_t2/omni_motion_validator.hpp](part_076.md#f-cfc0fe5b6d0681), [Booster_T2/include/booster_t2/turning_motion_validator.hpp](part_076.md#f-d48d51a1c1b7e2).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/lateral_motion_validator.hpp"
    5  #include "booster_t2/linear_motion_validator.hpp"
    6  #include "booster_t2/locomotion_supervisor.hpp"
    7  #include "booster_t2/omni_motion_validator.hpp"
    8  #include "booster_t2/turning_motion_validator.hpp"
    9  
   10  /*
   11   * Pins the development speed limits at their exact boundaries:
   12   *   vx   ±1.50 m/s
   13   *   vy   ±0.50 m/s
   14   *   vyaw ±1.00 rad/s
   15   * The limit itself is accepted; limit + 0.01 is rejected.
   16   */
   17  
   18  namespace {
   19  
   20  constexpr float kVx = 1.50F;
   21  constexpr float kVy = 0.50F;
   22  constexpr float kVyaw = 1.00F;
   23  constexpr float kOver = 0.01F;
   24  
   25  int failures = 0;
   26  
   27  void Check(bool ok, const std::string& what)
   28  {
   29      if (!ok)
   30      {
   31          std::cerr << "[FAIL] " << what << std::endl;
   32          ++failures;
   33      }
   34  }
   35  
   36  booster_t2::LocomotionSupervisorContext GoodContext()
   37  {
   38      booster_t2::LocomotionSupervisorContext c;
   39      c.enable_hardware = true;
   40      c.enable_commands = true;
   41      c.explicit_execute = true;
   42      c.operator_deadman = true;
   43      c.service_available = true;
   44      c.state_fresh = true;
   45      c.mode_query_valid = true;
   46      c.current_mode = 2;
   47      return c;
   48  }
   49  
   50  bool SupervisorAccepts(float vx, float vy, float vyaw)
   51  {
   52      booster_t2::LocomotionSupervisor supervisor;
   53      booster_t2::LocomotionCommand command;
   54      command.vx_mps = vx;
   55      command.vy_mps = vy;
   56      command.vyaw_rad_s = vyaw;
   57      command.duration_ms = 1000;
   58      return supervisor.evaluate(command, GoodContext()).limits_ok;
   59  }
   60  
   61  }  // namespace
   62  
   63  int main()
   64  {
   65      {
   66          booster_t2::LinearMotionValidator v;
   67          booster_t2::LinearMotionRequest r;
   68          r.direction = booster_t2::LinearMotionDirection::FORWARD;
   69          r.duration_ms = 1000;
   70          r.speed_mps = kVx;
   71          Check(v.validate(r).speed_valid, "linear accepts 1.50");
   72          r.speed_mps = kVx + kOver;
   73          Check(!v.validate(r).speed_valid, "linear rejects 1.51");
   74      }
   75      {
   76          booster_t2::LateralMotionValidator v;
   77          booster_t2::LateralMotionRequest r;
   78          r.direction = booster_t2::LateralDirection::LEFT;
   79          r.duration_ms = 1000;
   80          r.speed_mps = kVy;
   81          Check(v.validate(r).speed_valid, "lateral accepts 0.50");
   82          r.speed_mps = kVy + kOver;
   83          Check(!v.validate(r).speed_valid, "lateral rejects 0.51");
   84      }
   85      {
   86          booster_t2::TurningMotionValidator v;
   87          booster_t2::TurningMotionRequest r;
   88          r.direction = booster_t2::TurningDirection::LEFT;
   89          r.duration_ms = 1000;
   90          r.yaw_rate_rad_s = kVyaw;
   91          Check(v.validate(r).yaw_rate_valid, "turning accepts 1.00");
   92          r.yaw_rate_rad_s = kVyaw + kOver;
   93          Check(!v.validate(r).yaw_rate_valid, "turning rejects 1.01");
   94      }
   95      {
   96          booster_t2::OmniMotionValidator v;
   97          booster_t2::OmniMotionRequest r;
   98          r.duration_ms = 1000;
   99          r.vx_mps = -kVx;
  100          r.vy_mps = kVy;
  101          r.vyaw_rad_s = -kVyaw;
  102          Check(v.validate(r).overall_valid, "omni accepts (-1.50, 0.50, -1.00)");
  103          auto bad = r;
  104          bad.vx_mps = -(kVx + kOver);
  105          Check(!v.validate(bad).vx_valid, "omni rejects vx -1.51");
  106          bad = r;
  107          bad.vy_mps = kVy + kOver;
  108          Check(!v.validate(bad).vy_valid, "omni rejects vy 0.51");
  109          bad = r;
  110          bad.vyaw_rad_s = -(kVyaw + kOver);
  111          Check(!v.validate(bad).vyaw_valid, "omni rejects vyaw -1.01");
  112      }
  113      {
  114          Check(SupervisorAccepts(kVx, -kVy, kVyaw), "supervisor accepts (1.50, -0.50, 1.00)");
  115          Check(!SupervisorAccepts(kVx + kOver, 0.0F, 0.0F), "supervisor rejects vx 1.51");
  116          Check(!SupervisorAccepts(0.0F, -(kVy + kOver), 0.0F), "supervisor rejects vy -0.51");
  117          Check(!SupervisorAccepts(0.0F, 0.0F, kVyaw + kOver), "supervisor rejects vyaw 1.01");
  118      }
  119  
  120      if (failures)
  121      {
  122          return 1;
  123      }
  124      std::cout << "[PASS] speed limits: vx ±1.50 m/s, vy ±0.50 m/s, vyaw ±1.00 rad/s" << std::endl;
  125      return 0;
  126  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/lateral_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/linear_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/locomotion_supervisor.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/omni_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/turning_motion_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | * Pins the development speed limits at their exact boundaries: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | *   vx   ±1.50 m/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | *   vy   ±0.50 m/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | *   vyaw ±1.00 rad/s | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | * The limit itself is accepted; limit + 0.01 is rejected. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | constexpr float kVx = 1.50F; | Assignment / declaration | Sets or initializes state with constexpr float kVx = 1.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | constexpr float kVy = 0.50F; | Assignment / declaration | Sets or initializes state with constexpr float kVy = 0.50F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | constexpr float kVyaw = 1.00F; | Assignment / declaration | Sets or initializes state with constexpr float kVyaw = 1.00F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | constexpr float kOver = 0.01F; | Assignment / declaration | Sets or initializes state with constexpr float kOver = 0.01F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | int failures = 0; | Assignment / declaration | Sets or initializes state with int failures = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | void Check(bool ok, const std::string& what) | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | if (!ok) | Branch, loop or handler | Controls the following block with if (!ok). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | std::cerr &lt;&lt; "[FAIL] " &lt;&lt; what &lt;&lt; std::endl; | Statement / continuation | Contributes std::cerr &lt;&lt; "[FAIL] " &lt;&lt; what &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | ++failures; | Statement / continuation | Contributes ++failures; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | booster_t2::LocomotionSupervisorContext GoodContext() | Call, signature or argument list | Uses GoodContext in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | GoodContext |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | booster_t2::LocomotionSupervisorContext c; | Statement / continuation | Contributes booster_t2::LocomotionSupervisorContext c; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | c.enable_hardware = true; | Assignment / declaration | Sets or initializes state with c.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | c.enable_commands = true; | Assignment / declaration | Sets or initializes state with c.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | c.explicit_execute = true; | Assignment / declaration | Sets or initializes state with c.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | c.operator_deadman = true; | Assignment / declaration | Sets or initializes state with c.operator_deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | c.service_available = true; | Assignment / declaration | Sets or initializes state with c.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | c.state_fresh = true; | Assignment / declaration | Sets or initializes state with c.state_fresh = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | c.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with c.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | c.current_mode = 2; | Assignment / declaration | Sets or initializes state with c.current_mode = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | return c; | Control transfer | Executes return c; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | bool SupervisorAccepts(float vx, float vy, float vyaw) | Call, signature or argument list | Uses SupervisorAccepts in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SupervisorAccepts |
| 51 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | booster_t2::LocomotionSupervisor supervisor; | Statement / continuation | Contributes booster_t2::LocomotionSupervisor supervisor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | booster_t2::LocomotionCommand command; | Statement / continuation | Contributes booster_t2::LocomotionCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | command.vx_mps = vx; | Assignment / declaration | Sets or initializes state with command.vx_mps = vx;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | command.vy_mps = vy; | Assignment / declaration | Sets or initializes state with command.vy_mps = vy;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | command.vyaw_rad_s = vyaw; | Assignment / declaration | Sets or initializes state with command.vyaw_rad_s = vyaw;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | command.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with command.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | return supervisor.evaluate(command, GoodContext()).limits_ok; | Control transfer | Executes return supervisor.evaluate(command, GoodContext()).limits_ok; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | booster_t2::LinearMotionValidator v; | Statement / continuation | Contributes booster_t2::LinearMotionValidator v; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | booster_t2::LinearMotionRequest r; | Statement / continuation | Contributes booster_t2::LinearMotionRequest r; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | r.direction = booster_t2::LinearMotionDirection::FORWARD; | Assignment / declaration | Sets or initializes state with r.direction = booster_t2::LinearMotionDirection::FORWARD;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | r.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with r.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | r.speed_mps = kVx; | Assignment / declaration | Sets or initializes state with r.speed_mps = kVx;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | Check(v.validate(r).speed_valid, "linear accepts 1.50"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 72 | r.speed_mps = kVx + kOver; | Assignment / declaration | Sets or initializes state with r.speed_mps = kVx + kOver;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | Check(!v.validate(r).speed_valid, "linear rejects 1.51"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | booster_t2::LateralMotionValidator v; | Statement / continuation | Contributes booster_t2::LateralMotionValidator v; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | booster_t2::LateralMotionRequest r; | Statement / continuation | Contributes booster_t2::LateralMotionRequest r; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | r.direction = booster_t2::LateralDirection::LEFT; | Assignment / declaration | Sets or initializes state with r.direction = booster_t2::LateralDirection::LEFT;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | r.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with r.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | r.speed_mps = kVy; | Assignment / declaration | Sets or initializes state with r.speed_mps = kVy;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | Check(v.validate(r).speed_valid, "lateral accepts 0.50"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 82 | r.speed_mps = kVy + kOver; | Assignment / declaration | Sets or initializes state with r.speed_mps = kVy + kOver;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | Check(!v.validate(r).speed_valid, "lateral rejects 0.51"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | booster_t2::TurningMotionValidator v; | Statement / continuation | Contributes booster_t2::TurningMotionValidator v; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | booster_t2::TurningMotionRequest r; | Statement / continuation | Contributes booster_t2::TurningMotionRequest r; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | r.direction = booster_t2::TurningDirection::LEFT; | Assignment / declaration | Sets or initializes state with r.direction = booster_t2::TurningDirection::LEFT;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | r.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with r.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | r.yaw_rate_rad_s = kVyaw; | Assignment / declaration | Sets or initializes state with r.yaw_rate_rad_s = kVyaw;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | Check(v.validate(r).yaw_rate_valid, "turning accepts 1.00"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 92 | r.yaw_rate_rad_s = kVyaw + kOver; | Assignment / declaration | Sets or initializes state with r.yaw_rate_rad_s = kVyaw + kOver;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 | Check(!v.validate(r).yaw_rate_valid, "turning rejects 1.01"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | booster_t2::OmniMotionValidator v; | Statement / continuation | Contributes booster_t2::OmniMotionValidator v; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | booster_t2::OmniMotionRequest r; | Statement / continuation | Contributes booster_t2::OmniMotionRequest r; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | r.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with r.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 99 | r.vx_mps = -kVx; | Assignment / declaration | Sets or initializes state with r.vx_mps = -kVx;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | r.vy_mps = kVy; | Assignment / declaration | Sets or initializes state with r.vy_mps = kVy;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | r.vyaw_rad_s = -kVyaw; | Assignment / declaration | Sets or initializes state with r.vyaw_rad_s = -kVyaw;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 | Check(v.validate(r).overall_valid, "omni accepts (-1.50, 0.50, -1.00)"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 103 | auto bad = r; | Assignment / declaration | Sets or initializes state with auto bad = r;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 104 | bad.vx_mps = -(kVx + kOver); | Assignment / declaration | Sets or initializes state with bad.vx_mps = -(kVx + kOver);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | Check(!v.validate(bad).vx_valid, "omni rejects vx -1.51"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 106 | bad = r; | Assignment / declaration | Sets or initializes state with bad = r;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 | bad.vy_mps = kVy + kOver; | Assignment / declaration | Sets or initializes state with bad.vy_mps = kVy + kOver;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 108 | Check(!v.validate(bad).vy_valid, "omni rejects vy 0.51"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 109 | bad = r; | Assignment / declaration | Sets or initializes state with bad = r;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 | bad.vyaw_rad_s = -(kVyaw + kOver); | Assignment / declaration | Sets or initializes state with bad.vyaw_rad_s = -(kVyaw + kOver);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 | Check(!v.validate(bad).vyaw_valid, "omni rejects vyaw -1.01"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | Check(SupervisorAccepts(kVx, -kVy, kVyaw), "supervisor accepts (1.50, -0.50, 1.00)"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 115 | Check(!SupervisorAccepts(kVx + kOver, 0.0F, 0.0F), "supervisor rejects vx 1.51"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 116 | Check(!SupervisorAccepts(0.0F, -(kVy + kOver), 0.0F), "supervisor rejects vy -0.51"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 117 | Check(!SupervisorAccepts(0.0F, 0.0F, kVyaw + kOver), "supervisor rejects vyaw 1.01"); | Call, signature or argument list | Uses Check in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | Check |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | if (failures) | Branch, loop or handler | Controls the following block with if (failures). | Can change which calls and state updates execute. | Enclosing implementation |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | std::cout &lt;&lt; "[PASS] speed limits: vx ±1.50 m/s, vy ±0.50 m/s, vyaw ±1.00 rad/s" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] speed limits: vx ±1.50 m/s, vy ±0.50 m/s, vyaw ±1.00 rad/s" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 126 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-15002ff6fff87e"></a>

#### 10.1160 Booster_T2/tests/test_state_store.cpp

- Package and format — · cpp · test/development. 135 lines.
- Role test state store — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_state_source.hpp](part_076.md#f-82c21391adc352), [Booster_T2/include/booster_t2/state_store.hpp](part_076.md#f-76d7ca1632c363).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  #include "booster_t2/mock_state_source.hpp"
    4  #include "booster_t2/state_store.hpp"
    5  
    6  int main()
    7  {
    8      booster_t2::StateStore store;
    9  
   10      booster_t2::MockStateSource source(store);
   11  
   12      source.publishTestState();
   13  
   14      const auto state = store.snapshot();
   15  
   16      std::cout
   17          << "Connected: "
   18          << state.connected
   19          << std::endl;
   20  
   21      std::cout
   22          << "Mode: "
   23          << state.mode
   24          << std::endl;
   25  
   26      std::cout
   27          << "Status: "
   28          << state.status
   29          << std::endl;
   30  
   31      std::cout
   32          << "IMU valid: "
   33          << state.imu.valid
   34          << std::endl;
   35  
   36      std::cout
   37          << "Battery valid: "
   38          << state.battery.valid
   39          << std::endl;
   40  
   41      std::cout
   42          << "Battery: "
   43          << state.battery.percentage
   44          << "%"
   45          << std::endl;
   46  
   47      std::cout
   48          << "Odometry valid: "
   49          << state.odom.valid
   50          << std::endl;
   51  
   52      std::cout
   53          << "Fall state: "
   54          << state.fall.state
   55          << std::endl;
   56  
   57      std::cout
   58          << "Remote valid: "
   59          << state.remote_controller.valid
   60          << std::endl;
   61  
   62      std::cout
   63          << "Joint count: "
   64          << state.joints.size()
   65          << std::endl;
   66  
   67      if (!state.connected)
   68      {
   69          std::cerr
   70              << "[FAIL] connected"
   71              << std::endl;
   72  
   73          return 1;
   74      }
   75  
   76      if (!state.imu.valid)
   77      {
   78          std::cerr
   79              << "[FAIL] IMU"
   80              << std::endl;
   81  
   82          return 1;
   83      }
   84  
   85      if (!state.battery.valid)
   86      {
   87          std::cerr
   88              << "[FAIL] battery"
   89              << std::endl;
   90  
   91          return 1;
   92      }
   93  
   94      if (!state.odom.valid)
   95      {
   96          std::cerr
   97              << "[FAIL] odometry"
   98              << std::endl;
   99  
  100          return 1;
  101      }
  102  
  103      if (!state.fall.valid)
  104      {
  105          std::cerr
  106              << "[FAIL] fall state"
  107              << std::endl;
  108  
  109          return 1;
  110      }
  111  
  112      if (!state.remote_controller.valid)
  113      {
  114          std::cerr
  115              << "[FAIL] remote controller"
  116              << std::endl;
  117  
  118          return 1;
  119      }
  120  
  121      if (state.joints.size() != 31)
  122      {
  123          std::cerr
  124              << "[FAIL] expected 31 mock joints"
  125              << std::endl;
  126  
  127          return 1;
  128      }
  129  
  130      std::cout
  131          << "[PASS] Section 05-04 read-only state layer"
  132          << std::endl;
  133  
  134      return 0;
  135  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include "booster_t2/mock_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include "booster_t2/state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 7 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | booster_t2::StateStore store; | Statement / continuation | Contributes booster_t2::StateStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | booster_t2::MockStateSource source(store); | Call, signature or argument list | Uses source in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | source.publishTestState(); | Call, signature or argument list | Uses source.publishTestState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source.publishTestState |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | const auto state = store.snapshot(); | Assignment / declaration | Sets or initializes state with const auto state = store.snapshot();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | &lt;&lt; "Connected: " | JSX or markup | Contributes &lt;&lt; "Connected: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 18 | &lt;&lt; state.connected | JSX or markup | Contributes &lt;&lt; state.connected to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 19 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | &lt;&lt; "Mode: " | JSX or markup | Contributes &lt;&lt; "Mode: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; state.mode | JSX or markup | Contributes &lt;&lt; state.mode to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | &lt;&lt; "Status: " | JSX or markup | Contributes &lt;&lt; "Status: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; state.status | JSX or markup | Contributes &lt;&lt; state.status to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | &lt;&lt; "IMU valid: " | JSX or markup | Contributes &lt;&lt; "IMU valid: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;&lt; state.imu.valid | JSX or markup | Contributes &lt;&lt; state.imu.valid to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | &lt;&lt; "Battery valid: " | JSX or markup | Contributes &lt;&lt; "Battery valid: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; state.battery.valid | JSX or markup | Contributes &lt;&lt; state.battery.valid to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;&lt; "Battery: " | JSX or markup | Contributes &lt;&lt; "Battery: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | &lt;&lt; state.battery.percentage | JSX or markup | Contributes &lt;&lt; state.battery.percentage to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 44 | &lt;&lt; "%" | JSX or markup | Contributes &lt;&lt; "%" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 45 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | &lt;&lt; "Odometry valid: " | JSX or markup | Contributes &lt;&lt; "Odometry valid: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 49 | &lt;&lt; state.odom.valid | JSX or markup | Contributes &lt;&lt; state.odom.valid to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | &lt;&lt; "Fall state: " | JSX or markup | Contributes &lt;&lt; "Fall state: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | &lt;&lt; state.fall.state | JSX or markup | Contributes &lt;&lt; state.fall.state to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 55 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; "Remote valid: " | JSX or markup | Contributes &lt;&lt; "Remote valid: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 59 | &lt;&lt; state.remote_controller.valid | JSX or markup | Contributes &lt;&lt; state.remote_controller.valid to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 60 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | &lt;&lt; "Joint count: " | JSX or markup | Contributes &lt;&lt; "Joint count: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;&lt; state.joints.size() | Call, signature or argument list | Uses state.joints.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state.joints.size |
| 65 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | if (!state.connected) | Branch, loop or handler | Controls the following block with if (!state.connected). | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | &lt;&lt; "[FAIL] connected" | JSX or markup | Contributes &lt;&lt; "[FAIL] connected" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 71 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | if (!state.imu.valid) | Branch, loop or handler | Controls the following block with if (!state.imu.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 77 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | &lt;&lt; "[FAIL] IMU" | JSX or markup | Contributes &lt;&lt; "[FAIL] IMU" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | if (!state.battery.valid) | Branch, loop or handler | Controls the following block with if (!state.battery.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | &lt;&lt; "[FAIL] battery" | JSX or markup | Contributes &lt;&lt; "[FAIL] battery" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | if (!state.odom.valid) | Branch, loop or handler | Controls the following block with if (!state.odom.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | &lt;&lt; "[FAIL] odometry" | JSX or markup | Contributes &lt;&lt; "[FAIL] odometry" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 98 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | if (!state.fall.valid) | Branch, loop or handler | Controls the following block with if (!state.fall.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | &lt;&lt; "[FAIL] fall state" | JSX or markup | Contributes &lt;&lt; "[FAIL] fall state" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 107 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | if (!state.remote_controller.valid) | Branch, loop or handler | Controls the following block with if (!state.remote_controller.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | &lt;&lt; "[FAIL] remote controller" | JSX or markup | Contributes &lt;&lt; "[FAIL] remote controller" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 116 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | if (state.joints.size() != 31) | Branch, loop or handler | Controls the following block with if (state.joints.size() != 31). | Can change which calls and state updates execute. | Enclosing implementation |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | &lt;&lt; "[FAIL] expected 31 mock joints" | JSX or markup | Contributes &lt;&lt; "[FAIL] expected 31 mock joints" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | &lt;&lt; "[PASS] Section 05-04 read-only state layer" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 05-04 read-only state layer" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f57e444d603878"></a>

#### 10.1161 Booster_T2/tests/test_telemetry_logger.cpp

- Package and format — · cpp · test/development. 462 lines.
- Role test telemetry logger — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/telemetry_formatter.hpp](part_076.md#f-fe7c642f2cbcea), [Booster_T2/include/booster_t2/telemetry_logger.hpp](part_076.md#f-df5a156069d95c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <filesystem>
    2  #include <fstream>
    3  #include <iostream>
    4  #include <string>
    5  #include <vector>
    6  
    7  #include "booster_t2/telemetry_formatter.hpp"
    8  #include "booster_t2/telemetry_logger.hpp"
    9  
   10  namespace {
   11  
   12  std::vector<std::string>
   13  readLines(
   14      const std::filesystem::path& path)
   15  {
   16      std::vector<std::string> lines;
   17  
   18      std::ifstream input(path);
   19  
   20      std::string line;
   21  
   22      while (std::getline(input, line))
   23      {
   24          if (!line.empty())
   25          {
   26              lines.push_back(line);
   27          }
   28      }
   29  
   30      return lines;
   31  }
   32  
   33  }  // namespace
   34  
   35  int main()
   36  {
   37      using namespace booster_t2;
   38  
   39      const std::filesystem::path root =
   40          "/tmp/booster_t2_section30_test";
   41  
   42      std::error_code ec;
   43  
   44      std::filesystem::remove_all(
   45          root,
   46          ec);
   47  
   48      const auto path =
   49          root /
   50          "telemetry.jsonl";
   51  
   52      TelemetryLoggerConfig config;
   53  
   54      config.path = path;
   55      config.max_file_bytes =
   56          1024ULL * 1024ULL;
   57  
   58      TelemetryLogger logger(config);
   59  
   60      /*
   61       * Timestamp validation.
   62       */
   63      TelemetryRecordInput bad_timestamp;
   64  
   65      bad_timestamp.timestamp_ns = 0;
   66      bad_timestamp.source = "imu";
   67      bad_timestamp.payload_json =
   68          "{\"valid\":true}";
   69  
   70      if (
   71          logger.write(
   72              bad_timestamp).status !=
   73          TelemetryWriteStatus::
   74              INVALID_TIMESTAMP)
   75      {
   76          std::cerr
   77              << "[FAIL] timestamp validation"
   78              << std::endl;
   79  
   80          return 1;
   81      }
   82  
   83      /*
   84       * Empty source rejection.
   85       */
   86      TelemetryRecordInput empty_source;
   87  
   88      empty_source.timestamp_ns = 100;
   89      empty_source.payload_json =
   90          "{\"valid\":true}";
   91  
   92      if (
   93          logger.write(
   94              empty_source).status !=
   95          TelemetryWriteStatus::
   96              EMPTY_SOURCE)
   97      {
   98          std::cerr
   99              << "[FAIL] empty source rejection"
  100              << std::endl;
  101  
  102          return 1;
  103      }
  104  
  105      /*
  106       * Unsupported source characters.
  107       */
  108      TelemetryRecordInput invalid_source;
  109  
  110      invalid_source.timestamp_ns = 101;
  111      invalid_source.source =
  112          "bad source";
  113  
  114      invalid_source.payload_json =
  115          "{\"valid\":true}";
  116  
  117      if (
  118          logger.write(
  119              invalid_source).status !=
  120          TelemetryWriteStatus::
  121              INVALID_SOURCE)
  122      {
  123          std::cerr
  124              << "[FAIL] invalid source rejection"
  125              << std::endl;
  126  
  127          return 1;
  128      }
  129  
  130      /*
  131       * Malformed / incomplete payload.
  132       */
  133      TelemetryRecordInput malformed;
  134  
  135      malformed.timestamp_ns = 102;
  136      malformed.source = "imu";
  137  
  138      malformed.payload_json =
  139          "{\"valid\":true";
  140  
  141      if (
  142          logger.write(
  143              malformed).status !=
  144          TelemetryWriteStatus::
  145              INVALID_PAYLOAD)
  146      {
  147          std::cerr
  148              << "[FAIL] malformed payload rejection"
  149              << std::endl;
  150  
  151          return 1;
  152      }
  153  
  154      /*
  155       * Three different telemetry source schemas.
  156       */
  157      TelemetryRecordInput imu;
  158  
  159      imu.timestamp_ns = 1000000001ULL;
  160      imu.source = "imu";
  161      imu.payload_json =
  162          "{\"valid\":true,\"roll\":0.1}";
  163  
  164      TelemetryRecordInput odom;
  165  
  166      odom.timestamp_ns = 1000000002ULL;
  167      odom.source = "odometry";
  168      odom.payload_json =
  169          "{\"x\":1.25,\"y\":-0.5}";
  170  
  171      TelemetryRecordInput gamepad;
  172  
  173      gamepad.timestamp_ns = 1000000003ULL;
  174      gamepad.source = "gamepad_teleop";
  175      gamepad.payload_json =
  176          "{\"motion_authorized\":false,\"stop_required\":true}";
  177  
  178      const auto r1 =
  179          logger.write(imu);
  180  
  181      const auto r2 =
  182          logger.write(odom);
  183  
  184      const auto r3 =
  185          logger.write(gamepad);
  186  
  187      if (
  188          !r1.written ||
  189          !r2.written ||
  190          !r3.written ||
  191          r1.sequence != 1 ||
  192          r2.sequence != 2 ||
  193          r3.sequence != 3)
  194      {
  195          std::cerr
  196              << "[FAIL] monotonic sequence"
  197              << std::endl;
  198  
  199          return 1;
  200      }
  201  
  202      const auto lines =
  203          readLines(path);
  204  
  205      if (lines.size() != 3)
  206      {
  207          std::cerr
  208              << "[FAIL] JSONL line count"
  209              << std::endl;
  210  
  211          return 1;
  212      }
  213  
  214      if (
  215          lines[0].find(
  216              "\"timestamp_ns\":1000000001") ==
  217              std::string::npos ||
  218          lines[0].find(
  219              "\"sequence\":1") ==
  220              std::string::npos ||
  221          lines[0].find(
  222              "\"source\":\"imu\"") ==
  223              std::string::npos ||
  224          lines[0].find(
  225              "\"payload\":{\"valid\":true,\"roll\":0.1}") ==
  226              std::string::npos)
  227      {
  228          std::cerr
  229              << "[FAIL] record preservation"
  230              << std::endl;
  231  
  232          return 1;
  233      }
  234  
  235      /*
  236       * Reopen logger and continue sequence from file.
  237       */
  238      TelemetryLogger reopened(config);
  239  
  240      TelemetryRecordInput arm;
  241  
  242      arm.timestamp_ns = 1000000004ULL;
  243      arm.source = "arm_state";
  244      arm.payload_json =
  245          "{\"valid\":true}";
  246  
  247      const auto r4 =
  248          reopened.write(arm);
  249  
  250      if (
  251          !r4.written ||
  252          r4.sequence != 4)
  253      {
  254          std::cerr
  255              << "[FAIL] sequence recovery"
  256              << std::endl;
  257  
  258          return 1;
  259      }
  260  
  261      if (
  262          readLines(path).size() != 4)
  263      {
  264          std::cerr
  265              << "[FAIL] append behavior"
  266              << std::endl;
  267  
  268          return 1;
  269      }
  270  
  271      /*
  272       * Deterministic rotation.
  273       */
  274      const auto rotation_path =
  275          root /
  276          "rotation.jsonl";
  277  
  278      TelemetryLoggerConfig rotation_config;
  279  
  280      rotation_config.path =
  281          rotation_path;
  282  
  283      rotation_config.max_file_bytes =
  284          180;
  285  
  286      TelemetryLogger rotating(
  287          rotation_config);
  288  
  289      TelemetryRecordInput large;
  290  
  291      large.timestamp_ns =
  292          2000000001ULL;
  293  
  294      large.source =
  295          "mode_status";
  296  
  297      large.payload_json =
  298          "{\"state\":\"OK\",\"padding\":\"123456789012345678901234567890\"}";
  299  
  300      const auto a =
  301          rotating.write(large);
  302  
  303      large.timestamp_ns =
  304          2000000002ULL;
  305  
  306      const auto b =
  307          rotating.write(large);
  308  
  309      if (
  310          !a.written ||
  311          !b.written)
  312      {
  313          std::cerr
  314              << "[FAIL] rotation writes"
  315              << std::endl;
  316  
  317          return 1;
  318      }
  319  
  320      const auto rotated_path =
  321          std::filesystem::path(
  322              rotation_path.string() +
  323              ".1");
  324  
  325      if (
  326          !std::filesystem::exists(
  327              rotation_path) ||
  328          !std::filesystem::exists(
  329              rotated_path))
  330      {
  331          std::cerr
  332              << "[FAIL] deterministic rotation"
  333              << std::endl;
  334  
  335          return 1;
  336      }
  337  
  338      /*
  339       * Individual record larger than configured file.
  340       */
  341      TelemetryLoggerConfig tiny_config;
  342  
  343      tiny_config.path =
  344          root /
  345          "tiny.jsonl";
  346  
  347      tiny_config.max_file_bytes = 32;
  348  
  349      TelemetryLogger tiny(
  350          tiny_config);
  351  
  352      if (
  353          tiny.write(imu).status !=
  354          TelemetryWriteStatus::
  355              RECORD_TOO_LARGE)
  356      {
  357          std::cerr
  358              << "[FAIL] file size guard"
  359              << std::endl;
  360  
  361          return 1;
  362      }
  363  
  364      /*
  365       * Known unwritable virtual filesystem path.
  366       */
  367      TelemetryLoggerConfig bad_path_config;
  368  
  369      bad_path_config.path =
  370          "/proc/booster_t2_section30/telemetry.jsonl";
  371  
  372      TelemetryLogger bad_path_logger(
  373          bad_path_config);
  374  
  375      const auto bad_path_result =
  376          bad_path_logger.write(imu);
  377  
  378      if (
  379          bad_path_result.written ||
  380          (
  381              bad_path_result.status !=
  382                  TelemetryWriteStatus::
  383                      DIRECTORY_ERROR &&
  384              bad_path_result.status !=
  385                  TelemetryWriteStatus::
  386                      OPEN_ERROR))
  387      {
  388          std::cerr
  389              << "[FAIL] file-open failure handling"
  390              << std::endl;
  391  
  392          return 1;
  393      }
  394  
  395      TelemetryFormatter formatter;
  396  
  397      std::cout
  398          << formatter.resultToJson(r4)
  399          << std::endl;
  400  
  401      std::cout
  402          << "[PASS] telemetry record model"
  403          << std::endl;
  404  
  405      std::cout
  406          << "[PASS] timestamp validation"
  407          << std::endl;
  408  
  409      std::cout
  410          << "[PASS] empty source rejection"
  411          << std::endl;
  412  
  413      std::cout
  414          << "[PASS] source-name validation"
  415          << std::endl;
  416  
  417      std::cout
  418          << "[PASS] malformed payload rejection"
  419          << std::endl;
  420  
  421      std::cout
  422          << "[PASS] monotonic sequence numbering"
  423          << std::endl;
  424  
  425      std::cout
  426          << "[PASS] timestamp/source/payload preservation"
  427          << std::endl;
  428  
  429      std::cout
  430          << "[PASS] JSON Lines append"
  431          << std::endl;
  432  
  433      std::cout
  434          << "[PASS] multiple source schemas"
  435          << std::endl;
  436  
  437      std::cout
  438          << "[PASS] sequence recovery across reopen"
  439          << std::endl;
  440  
  441      std::cout
  442          << "[PASS] deterministic .1 rotation"
  443          << std::endl;
  444  
  445      std::cout
  446          << "[PASS] file-size guard"
  447          << std::endl;
  448  
  449      std::cout
  450          << "[PASS] file-open failure handling"
  451          << std::endl;
  452  
  453      std::cout
  454          << "[PASS] Section 30"
  455          << std::endl;
  456  
  457      std::filesystem::remove_all(
  458          root,
  459          ec);
  460  
  461      return 0;
  462  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;filesystem&gt; | Preprocessor directive | Applies #include &lt;filesystem&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;fstream&gt; | Preprocessor directive | Applies #include &lt;fstream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;vector&gt; | Preprocessor directive | Applies #include &lt;vector&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include "booster_t2/telemetry_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/telemetry_logger.hpp" | Preprocessor directive | Applies #include "booster_t2/telemetry_logger.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | std::vector&lt;std::string&gt; | Statement / continuation | Contributes std::vector&lt;std::string&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | readLines( | Call, signature or argument list | Uses readLines in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | readLines |
| 14 | const std::filesystem::path& path) | Statement / continuation | Contributes const std::filesystem::path& path) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | std::vector&lt;std::string&gt; lines; | Statement / continuation | Contributes std::vector&lt;std::string&gt; lines; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | std::ifstream input(path); | Call, signature or argument list | Uses input in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | input |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | std::string line; | Statement / continuation | Contributes std::string line; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | while (std::getline(input, line)) | Branch, loop or handler | Controls the following block with while (std::getline(input, line)). | Can change which calls and state updates execute. | Enclosing implementation |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | if (!line.empty()) | Branch, loop or handler | Controls the following block with if (!line.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | lines.push_back(line); | Call, signature or argument list | Uses lines.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | lines.push_back |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | return lines; | Control transfer | Executes return lines; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | const std::filesystem::path root = | Statement / continuation | Contributes const std::filesystem::path root = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | "/tmp/booster_t2_section30_test"; | Statement / continuation | Contributes "/tmp/booster_t2_section30_test"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | std::error_code ec; | Statement / continuation | Contributes std::error_code ec; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | std::filesystem::remove_all( | Call, signature or argument list | Uses std::filesystem::remove_all in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::remove_all |
| 45 | root, | Statement / continuation | Contributes root, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | ec); | Statement / continuation | Contributes ec); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | const auto path = | Statement / continuation | Contributes const auto path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | root / | Statement / continuation | Contributes root / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | "telemetry.jsonl"; | Statement / continuation | Contributes "telemetry.jsonl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | TelemetryLoggerConfig config; | Statement / continuation | Contributes TelemetryLoggerConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | config.path = path; | Assignment / declaration | Sets or initializes state with config.path = path;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | config.max_file_bytes = | Statement / continuation | Contributes config.max_file_bytes = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | 1024ULL * 1024ULL; | Statement / continuation | Contributes 1024ULL * 1024ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | TelemetryLogger logger(config); | Call, signature or argument list | Uses logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | * Timestamp validation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 62 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 63 | TelemetryRecordInput bad_timestamp; | Statement / continuation | Contributes TelemetryRecordInput bad_timestamp; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | bad_timestamp.timestamp_ns = 0; | Assignment / declaration | Sets or initializes state with bad_timestamp.timestamp_ns = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | bad_timestamp.source = "imu"; | Assignment / declaration | Sets or initializes state with bad_timestamp.source = "imu";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | bad_timestamp.payload_json = | Statement / continuation | Contributes bad_timestamp.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | "{\\"valid\\":true}"; | Statement / continuation | Contributes "{\\"valid\\":true}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 71 | logger.write( | Call, signature or argument list | Uses logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger.write |
| 72 | bad_timestamp).status != | Statement / continuation | Contributes bad_timestamp).status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | INVALID_TIMESTAMP) | Statement / continuation | Contributes INVALID_TIMESTAMP) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "[FAIL] timestamp validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] timestamp validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | * Empty source rejection. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | TelemetryRecordInput empty_source; | Statement / continuation | Contributes TelemetryRecordInput empty_source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | empty_source.timestamp_ns = 100; | Assignment / declaration | Sets or initializes state with empty_source.timestamp_ns = 100;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 89 | empty_source.payload_json = | Statement / continuation | Contributes empty_source.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | "{\\"valid\\":true}"; | Statement / continuation | Contributes "{\\"valid\\":true}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | logger.write( | Call, signature or argument list | Uses logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger.write |
| 94 | empty_source).status != | Statement / continuation | Contributes empty_source).status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | EMPTY_SOURCE) | Statement / continuation | Contributes EMPTY_SOURCE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; "[FAIL] empty source rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] empty source rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 106 | * Unsupported source characters. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 107 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 108 | TelemetryRecordInput invalid_source; | Statement / continuation | Contributes TelemetryRecordInput invalid_source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | invalid_source.timestamp_ns = 101; | Assignment / declaration | Sets or initializes state with invalid_source.timestamp_ns = 101;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 | invalid_source.source = | Statement / continuation | Contributes invalid_source.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | "bad source"; | Statement / continuation | Contributes "bad source"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | invalid_source.payload_json = | Statement / continuation | Contributes invalid_source.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | "{\\"valid\\":true}"; | Statement / continuation | Contributes "{\\"valid\\":true}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | logger.write( | Call, signature or argument list | Uses logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger.write |
| 119 | invalid_source).status != | Statement / continuation | Contributes invalid_source).status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | INVALID_SOURCE) | Statement / continuation | Contributes INVALID_SOURCE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | &lt;&lt; "[FAIL] invalid source rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] invalid source rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 125 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 131 | * Malformed / incomplete payload. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | TelemetryRecordInput malformed; | Statement / continuation | Contributes TelemetryRecordInput malformed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | malformed.timestamp_ns = 102; | Assignment / declaration | Sets or initializes state with malformed.timestamp_ns = 102;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 | malformed.source = "imu"; | Assignment / declaration | Sets or initializes state with malformed.source = "imu";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | malformed.payload_json = | Statement / continuation | Contributes malformed.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | "{\\"valid\\":true"; | Statement / continuation | Contributes "{\\"valid\\":true"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 142 | logger.write( | Call, signature or argument list | Uses logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger.write |
| 143 | malformed).status != | Statement / continuation | Contributes malformed).status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | INVALID_PAYLOAD) | Statement / continuation | Contributes INVALID_PAYLOAD) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | &lt;&lt; "[FAIL] malformed payload rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] malformed payload rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | * Three different telemetry source schemas. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 157 | TelemetryRecordInput imu; | Statement / continuation | Contributes TelemetryRecordInput imu; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | imu.timestamp_ns = 1000000001ULL; | Assignment / declaration | Sets or initializes state with imu.timestamp_ns = 1000000001ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 160 | imu.source = "imu"; | Assignment / declaration | Sets or initializes state with imu.source = "imu";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 161 | imu.payload_json = | Statement / continuation | Contributes imu.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | "{\\"valid\\":true,\\"roll\\":0.1}"; | Statement / continuation | Contributes "{\\"valid\\":true,\\"roll\\":0.1}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | TelemetryRecordInput odom; | Statement / continuation | Contributes TelemetryRecordInput odom; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | odom.timestamp_ns = 1000000002ULL; | Assignment / declaration | Sets or initializes state with odom.timestamp_ns = 1000000002ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 167 | odom.source = "odometry"; | Assignment / declaration | Sets or initializes state with odom.source = "odometry";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 168 | odom.payload_json = | Statement / continuation | Contributes odom.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | "{\\"x\\":1.25,\\"y\\":-0.5}"; | Statement / continuation | Contributes "{\\"x\\":1.25,\\"y\\":-0.5}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | TelemetryRecordInput gamepad; | Statement / continuation | Contributes TelemetryRecordInput gamepad; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | gamepad.timestamp_ns = 1000000003ULL; | Assignment / declaration | Sets or initializes state with gamepad.timestamp_ns = 1000000003ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 174 | gamepad.source = "gamepad_teleop"; | Assignment / declaration | Sets or initializes state with gamepad.source = "gamepad_teleop";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 175 | gamepad.payload_json = | Statement / continuation | Contributes gamepad.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | "{\\"motion_authorized\\":false,\\"stop_required\\":true}"; | Statement / continuation | Contributes "{\\"motion_authorized\\":false,\\"stop_required\\":true}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | const auto r1 = | Statement / continuation | Contributes const auto r1 = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | logger.write(imu); | Call, signature or argument list | Uses logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger.write |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | const auto r2 = | Statement / continuation | Contributes const auto r2 = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | logger.write(odom); | Call, signature or argument list | Uses logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger.write |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | const auto r3 = | Statement / continuation | Contributes const auto r3 = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | logger.write(gamepad); | Call, signature or argument list | Uses logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | logger.write |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 188 | !r1.written \|\| | Statement / continuation | Contributes !r1.written \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | !r2.written \|\| | Statement / continuation | Contributes !r2.written \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | !r3.written \|\| | Statement / continuation | Contributes !r3.written \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | r1.sequence != 1 \|\| | Statement / continuation | Contributes r1.sequence != 1 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | r2.sequence != 2 \|\| | Statement / continuation | Contributes r2.sequence != 2 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | r3.sequence != 3) | Statement / continuation | Contributes r3.sequence != 3) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | &lt;&lt; "[FAIL] monotonic sequence" | JSX or markup | Contributes &lt;&lt; "[FAIL] monotonic sequence" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 197 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | const auto lines = | Statement / continuation | Contributes const auto lines = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | readLines(path); | Call, signature or argument list | Uses readLines in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | readLines |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | if (lines.size() != 3) | Branch, loop or handler | Controls the following block with if (lines.size() != 3). | Can change which calls and state updates execute. | Enclosing implementation |
| 206 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | &lt;&lt; "[FAIL] JSONL line count" | JSX or markup | Contributes &lt;&lt; "[FAIL] JSONL line count" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 209 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 212 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 215 | lines[0].find( | Call, signature or argument list | Uses .find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .find |
| 216 | "\\"timestamp_ns\\":1000000001") == | Statement / continuation | Contributes "\\"timestamp_ns\\":1000000001") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | std::string::npos \|\| | Statement / continuation | Contributes std::string::npos \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | lines[0].find( | Call, signature or argument list | Uses .find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .find |
| 219 | "\\"sequence\\":1") == | Statement / continuation | Contributes "\\"sequence\\":1") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | std::string::npos \|\| | Statement / continuation | Contributes std::string::npos \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | lines[0].find( | Call, signature or argument list | Uses .find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .find |
| 222 | "\\"source\\":\\"imu\\"") == | Statement / continuation | Contributes "\\"source\\":\\"imu\\"") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | std::string::npos \|\| | Statement / continuation | Contributes std::string::npos \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | lines[0].find( | Call, signature or argument list | Uses .find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .find |
| 225 | "\\"payload\\":{\\"valid\\":true,\\"roll\\":0.1}") == | Statement / continuation | Contributes "\\"payload\\":{\\"valid\\":true,\\"roll\\":0.1}") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | &lt;&lt; "[FAIL] record preservation" | JSX or markup | Contributes &lt;&lt; "[FAIL] record preservation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 230 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 233 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 236 | * Reopen logger and continue sequence from file. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 237 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 238 | TelemetryLogger reopened(config); | Call, signature or argument list | Uses reopened in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reopened |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | TelemetryRecordInput arm; | Statement / continuation | Contributes TelemetryRecordInput arm; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | arm.timestamp_ns = 1000000004ULL; | Assignment / declaration | Sets or initializes state with arm.timestamp_ns = 1000000004ULL;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 243 | arm.source = "arm_state"; | Assignment / declaration | Sets or initializes state with arm.source = "arm_state";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 244 | arm.payload_json = | Statement / continuation | Contributes arm.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | "{\\"valid\\":true}"; | Statement / continuation | Contributes "{\\"valid\\":true}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | const auto r4 = | Statement / continuation | Contributes const auto r4 = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | reopened.write(arm); | Call, signature or argument list | Uses reopened.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | reopened.write |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 251 | !r4.written \|\| | Statement / continuation | Contributes !r4.written \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | r4.sequence != 4) | Statement / continuation | Contributes r4.sequence != 4) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | &lt;&lt; "[FAIL] sequence recovery" | JSX or markup | Contributes &lt;&lt; "[FAIL] sequence recovery" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 256 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 259 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 262 | readLines(path).size() != 4) | Call, signature or argument list | Uses readLines in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | readLines |
| 263 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | &lt;&lt; "[FAIL] append behavior" | JSX or markup | Contributes &lt;&lt; "[FAIL] append behavior" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 266 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 269 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | * Deterministic rotation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 273 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 274 | const auto rotation_path = | Statement / continuation | Contributes const auto rotation_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | root / | Statement / continuation | Contributes root / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | "rotation.jsonl"; | Statement / continuation | Contributes "rotation.jsonl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 278 | TelemetryLoggerConfig rotation_config; | Statement / continuation | Contributes TelemetryLoggerConfig rotation_config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | rotation_config.path = | Statement / continuation | Contributes rotation_config.path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | rotation_path; | Statement / continuation | Contributes rotation_path; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | rotation_config.max_file_bytes = | Statement / continuation | Contributes rotation_config.max_file_bytes = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | 180; | Statement / continuation | Contributes 180; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | TelemetryLogger rotating( | Call, signature or argument list | Uses rotating in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rotating |
| 287 | rotation_config); | Statement / continuation | Contributes rotation_config); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 289 | TelemetryRecordInput large; | Statement / continuation | Contributes TelemetryRecordInput large; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | large.timestamp_ns = | Statement / continuation | Contributes large.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | 2000000001ULL; | Statement / continuation | Contributes 2000000001ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | large.source = | Statement / continuation | Contributes large.source = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | "mode_status"; | Statement / continuation | Contributes "mode_status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | large.payload_json = | Statement / continuation | Contributes large.payload_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | "{\\"state\\":\\"OK\\",\\"padding\\":\\"123456789012345678901234567890\\"}"; | Statement / continuation | Contributes "{\\"state\\":\\"OK\\",\\"padding\\":\\"123456789012345678901234567890\\"}"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | const auto a = | Statement / continuation | Contributes const auto a = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | rotating.write(large); | Call, signature or argument list | Uses rotating.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rotating.write |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | large.timestamp_ns = | Statement / continuation | Contributes large.timestamp_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | 2000000002ULL; | Statement / continuation | Contributes 2000000002ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | const auto b = | Statement / continuation | Contributes const auto b = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | rotating.write(large); | Call, signature or argument list | Uses rotating.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rotating.write |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 310 | !a.written \|\| | Statement / continuation | Contributes !a.written \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | !b.written) | Statement / continuation | Contributes !b.written) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | &lt;&lt; "[FAIL] rotation writes" | JSX or markup | Contributes &lt;&lt; "[FAIL] rotation writes" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 315 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 318 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | const auto rotated_path = | Statement / continuation | Contributes const auto rotated_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | std::filesystem::path( | Call, signature or argument list | Uses std::filesystem::path in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::path |
| 322 | rotation_path.string() + | Call, signature or argument list | Uses rotation_path.string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | rotation_path.string |
| 323 | ".1"); | Statement / continuation | Contributes ".1"); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 326 | !std::filesystem::exists( | Call, signature or argument list | Uses std::filesystem::exists in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::exists |
| 327 | rotation_path) \|\| | Statement / continuation | Contributes rotation_path) \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | !std::filesystem::exists( | Call, signature or argument list | Uses std::filesystem::exists in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::exists |
| 329 | rotated_path)) | Statement / continuation | Contributes rotated_path)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | &lt;&lt; "[FAIL] deterministic rotation" | JSX or markup | Contributes &lt;&lt; "[FAIL] deterministic rotation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 333 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 336 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 339 | * Individual record larger than configured file. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 340 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 341 | TelemetryLoggerConfig tiny_config; | Statement / continuation | Contributes TelemetryLoggerConfig tiny_config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 343 | tiny_config.path = | Statement / continuation | Contributes tiny_config.path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | root / | Statement / continuation | Contributes root / to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | "tiny.jsonl"; | Statement / continuation | Contributes "tiny.jsonl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | tiny_config.max_file_bytes = 32; | Assignment / declaration | Sets or initializes state with tiny_config.max_file_bytes = 32;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | TelemetryLogger tiny( | Call, signature or argument list | Uses tiny in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tiny |
| 350 | tiny_config); | Statement / continuation | Contributes tiny_config); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 353 | tiny.write(imu).status != | Call, signature or argument list | Uses tiny.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tiny.write |
| 354 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | RECORD_TOO_LARGE) | Statement / continuation | Contributes RECORD_TOO_LARGE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 356 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | &lt;&lt; "[FAIL] file size guard" | JSX or markup | Contributes &lt;&lt; "[FAIL] file size guard" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 359 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 362 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 364 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 365 | * Known unwritable virtual filesystem path. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 366 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 367 | TelemetryLoggerConfig bad_path_config; | Statement / continuation | Contributes TelemetryLoggerConfig bad_path_config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 369 | bad_path_config.path = | Statement / continuation | Contributes bad_path_config.path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | "/proc/booster_t2_section30/telemetry.jsonl"; | Statement / continuation | Contributes "/proc/booster_t2_section30/telemetry.jsonl"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | TelemetryLogger bad_path_logger( | Call, signature or argument list | Uses bad_path_logger in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | bad_path_logger |
| 373 | bad_path_config); | Statement / continuation | Contributes bad_path_config); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | const auto bad_path_result = | Statement / continuation | Contributes const auto bad_path_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | bad_path_logger.write(imu); | Call, signature or argument list | Uses bad_path_logger.write in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | bad_path_logger.write |
| 377 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 378 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 379 | bad_path_result.written \|\| | Statement / continuation | Contributes bad_path_result.written \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 381 | bad_path_result.status != | Statement / continuation | Contributes bad_path_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | DIRECTORY_ERROR && | Statement / continuation | Contributes DIRECTORY_ERROR && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | bad_path_result.status != | Statement / continuation | Contributes bad_path_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | TelemetryWriteStatus:: | Statement / continuation | Contributes TelemetryWriteStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | OPEN_ERROR)) | Statement / continuation | Contributes OPEN_ERROR)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 388 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 389 | &lt;&lt; "[FAIL] file-open failure handling" | JSX or markup | Contributes &lt;&lt; "[FAIL] file-open failure handling" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 390 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 391 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 392 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 393 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 | TelemetryFormatter formatter; | Statement / continuation | Contributes TelemetryFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 398 | &lt;&lt; formatter.resultToJson(r4) | Call, signature or argument list | Uses formatter.resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.resultToJson |
| 399 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | &lt;&lt; "[PASS] telemetry record model" | JSX or markup | Contributes &lt;&lt; "[PASS] telemetry record model" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 403 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 405 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 406 | &lt;&lt; "[PASS] timestamp validation" | JSX or markup | Contributes &lt;&lt; "[PASS] timestamp validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 407 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | &lt;&lt; "[PASS] empty source rejection" | JSX or markup | Contributes &lt;&lt; "[PASS] empty source rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 411 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 414 | &lt;&lt; "[PASS] source-name validation" | JSX or markup | Contributes &lt;&lt; "[PASS] source-name validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 415 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 418 | &lt;&lt; "[PASS] malformed payload rejection" | JSX or markup | Contributes &lt;&lt; "[PASS] malformed payload rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 419 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 420 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 421 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 422 | &lt;&lt; "[PASS] monotonic sequence numbering" | JSX or markup | Contributes &lt;&lt; "[PASS] monotonic sequence numbering" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 423 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 426 | &lt;&lt; "[PASS] timestamp/source/payload preservation" | JSX or markup | Contributes &lt;&lt; "[PASS] timestamp/source/payload preservation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 427 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 428 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 429 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 430 | &lt;&lt; "[PASS] JSON Lines append" | JSX or markup | Contributes &lt;&lt; "[PASS] JSON Lines append" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 431 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 434 | &lt;&lt; "[PASS] multiple source schemas" | JSX or markup | Contributes &lt;&lt; "[PASS] multiple source schemas" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 435 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | &lt;&lt; "[PASS] sequence recovery across reopen" | JSX or markup | Contributes &lt;&lt; "[PASS] sequence recovery across reopen" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 439 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | &lt;&lt; "[PASS] deterministic .1 rotation" | JSX or markup | Contributes &lt;&lt; "[PASS] deterministic .1 rotation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 443 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 444 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 445 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | &lt;&lt; "[PASS] file-size guard" | JSX or markup | Contributes &lt;&lt; "[PASS] file-size guard" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 447 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 448 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 449 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 | &lt;&lt; "[PASS] file-open failure handling" | JSX or markup | Contributes &lt;&lt; "[PASS] file-open failure handling" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 451 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 452 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 453 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 454 | &lt;&lt; "[PASS] Section 30" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 30" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 455 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 456 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 457 | std::filesystem::remove_all( | Call, signature or argument list | Uses std::filesystem::remove_all in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::filesystem::remove_all |
| 458 | root, | Statement / continuation | Contributes root, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | ec); | Statement / continuation | Contributes ec); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 462 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-c8e61350ae109c"></a>

#### 10.1162 Booster_T2/tests/test_trained_trajectory.cpp

- Package and format — · cpp · test/development. 325 lines.
- Role test trained trajectory — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mock_trained_trajectory_backend.hpp](part_076.md#f-73d7ed11f6fd4a), [Booster_T2/include/booster_t2/trained_trajectory_formatter.hpp](part_076.md#f-63948c141759c3), [Booster_T2/include/booster_t2/trained_trajectory_service.hpp](part_076.md#f-f32a8154722a2a), [Booster_T2/include/booster_t2/trained_trajectory_validator.hpp](part_076.md#f-58997e3fa1a7c3).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/mock_trained_trajectory_backend.hpp"
    5  #include "booster_t2/trained_trajectory_formatter.hpp"
    6  #include "booster_t2/trained_trajectory_service.hpp"
    7  #include "booster_t2/trained_trajectory_validator.hpp"
    8  
    9  int main()
   10  {
   11      using namespace booster_t2;
   12  
   13      TrainedTrajectoryArtifact artifact;
   14  
   15      artifact.trajectory_file_path =
   16          "/robot/service/example.traj";
   17  
   18      artifact.model_file_path =
   19          "/robot/service/example.model";
   20  
   21      artifact.joint_order =
   22          TrainedJointOrder::MUJOCO;
   23  
   24      /*
   25       * Deliberately 3 elements.
   26       *
   27       * The SDK does not publish a fixed trained-model
   28       * vector length, so Section 27 must not invent
   29       * a "must equal 29" rule.
   30       */
   31      artifact.params.push_back(
   32          {
   33              {0.25, 0.25, 0.25},
   34              {40.0, 40.0, 40.0},
   35              {1.0, 1.0, 1.0}
   36          });
   37  
   38      TrainedTrajectoryValidator validator;
   39  
   40      auto validation =
   41          validator.validate(artifact);
   42  
   43      if (!validation.valid)
   44      {
   45          std::cerr
   46              << "[FAIL] valid artifact metadata"
   47              << std::endl;
   48  
   49          return 1;
   50      }
   51  
   52      /*
   53       * No artificial 29-element restriction.
   54       */
   55      if (
   56          artifact.params[0].
   57              action_scale.size() != 3)
   58      {
   59          std::cerr
   60              << "[FAIL] variable vector length test setup"
   61              << std::endl;
   62  
   63          return 1;
   64      }
   65  
   66      auto bad =
   67          artifact;
   68  
   69      bad.params[0].kd =
   70          {1.0, 1.0};
   71  
   72      validation =
   73          validator.validate(bad);
   74  
   75      if (
   76          validation.valid ||
   77          validation.status !=
   78              TrainedArtifactValidationStatus::
   79                  PARAMETER_VECTOR_SIZE_MISMATCH)
   80      {
   81          std::cerr
   82              << "[FAIL] vector consistency validation"
   83              << std::endl;
   84  
   85          return 1;
   86      }
   87  
   88      ActionValidationRequest request;
   89  
   90      request.hardware_enabled = true;
   91      request.commands_enabled = true;
   92      request.explicit_execute = true;
   93  
   94      request.service_available = true;
   95  
   96      request.mode_known = true;
   97      request.mode_acceptable = true;
   98  
   99      request.artifact_available = true;
  100      request.trajectory_id_available = true;
  101      request.configuration_verified = true;
  102  
  103      MockTrainedTrajectoryBackend backend;
  104  
  105      TrainedTrajectoryService service;
  106  
  107      auto load =
  108          service.load(
  109              artifact,
  110              request,
  111              backend);
  112  
  113      if (
  114          !load.success ||
  115          load.trajectory_id.empty() ||
  116          backend.loadCount() != 1)
  117      {
  118          std::cerr
  119              << "[FAIL] mock load"
  120              << std::endl;
  121  
  122          return 1;
  123      }
  124  
  125      const std::string tid =
  126          load.trajectory_id;
  127  
  128      auto activate =
  129          service.activate(
  130              tid,
  131              request,
  132              backend);
  133  
  134      if (
  135          !activate.success ||
  136          activate.runtime_state !=
  137              TrainedRuntimeState::RUNNING ||
  138          backend.activateCount() != 1)
  139      {
  140          std::cerr
  141              << "[FAIL] mock activate"
  142              << std::endl;
  143  
  144          return 1;
  145      }
  146  
  147      auto status =
  148          service.status(
  149              backend);
  150  
  151      if (
  152          !status.success ||
  153          status.runtime_state !=
  154              TrainedRuntimeState::RUNNING ||
  155          status.trajectory_id != tid)
  156      {
  157          std::cerr
  158              << "[FAIL] mock running status"
  159              << std::endl;
  160  
  161          return 1;
  162      }
  163  
  164      auto unload =
  165          service.unload(
  166              tid,
  167              request,
  168              backend);
  169  
  170      if (
  171          !unload.success ||
  172          backend.unloadCount() != 1)
  173      {
  174          std::cerr
  175              << "[FAIL] mock unload"
  176              << std::endl;
  177  
  178          return 1;
  179      }
  180  
  181      status =
  182          service.status(
  183              backend);
  184  
  185      if (
  186          !status.success ||
  187          status.runtime_state !=
  188              TrainedRuntimeState::IDLE)
  189      {
  190          std::cerr
  191              << "[FAIL] mock idle status"
  192              << std::endl;
  193  
  194          return 1;
  195      }
  196  
  197      /*
  198       * Section 25 execute gate must still apply.
  199       */
  200      auto blocked_request =
  201          request;
  202  
  203      blocked_request.explicit_execute =
  204          false;
  205  
  206      MockTrainedTrajectoryBackend blocked_backend;
  207  
  208      load =
  209          service.load(
  210              artifact,
  211              blocked_request,
  212              blocked_backend);
  213  
  214      if (
  215          load.success ||
  216          load.status !=
  217              TrainedLifecycleStatus::
  218                  BLOCKED_ACTION_VALIDATION ||
  219          blocked_backend.loadCount() != 0)
  220      {
  221          std::cerr
  222              << "[FAIL] Section 25 gate"
  223              << std::endl;
  224  
  225          return 1;
  226      }
  227  
  228      /*
  229       * Both official JointOrder values are representable.
  230       */
  231      artifact.joint_order =
  232          TrainedJointOrder::ISAAC_LAB;
  233  
  234      validation =
  235          validator.validate(artifact);
  236  
  237      if (!validation.valid)
  238      {
  239          std::cerr
  240              << "[FAIL] IsaacLab joint order"
  241              << std::endl;
  242  
  243          return 1;
  244      }
  245  
  246      TrainedTrajectoryFormatter formatter;
  247  
  248      const auto artifact_json =
  249          formatter.artifactToJson(
  250              artifact);
  251  
  252      const auto result_json =
  253          formatter.resultToJson(
  254              status);
  255  
  256      if (
  257          artifact_json.find(
  258              "\"joint_order\":1") ==
  259              std::string::npos)
  260      {
  261          std::cerr
  262              << "[FAIL] artifact JSON"
  263              << std::endl;
  264  
  265          return 1;
  266      }
  267  
  268      std::cout
  269          << artifact_json
  270          << std::endl;
  271  
  272      std::cout
  273          << result_json
  274          << std::endl;
  275  
  276      std::cout
  277          << "[PASS] MuJoCo joint order"
  278          << std::endl;
  279  
  280      std::cout
  281          << "[PASS] IsaacLab joint order"
  282          << std::endl;
  283  
  284      std::cout
  285          << "[PASS] multiple parameter sets supported by model"
  286          << std::endl;
  287  
  288      std::cout
  289          << "[PASS] no invented 29-element trained-vector rule"
  290          << std::endl;
  291  
  292      std::cout
  293          << "[PASS] per-set vector consistency"
  294          << std::endl;
  295  
  296      std::cout
  297          << "[PASS] Section 25 validation integration"
  298          << std::endl;
  299  
  300      std::cout
  301          << "[PASS] mock load"
  302          << std::endl;
  303  
  304      std::cout
  305          << "[PASS] mock activate"
  306          << std::endl;
  307  
  308      std::cout
  309          << "[PASS] mock running status"
  310          << std::endl;
  311  
  312      std::cout
  313          << "[PASS] mock unload"
  314          << std::endl;
  315  
  316      std::cout
  317          << "[PASS] mock idle status"
  318          << std::endl;
  319  
  320      std::cout
  321          << "[PASS] Section 27"
  322          << std::endl;
  323  
  324      return 0;
  325  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/mock_trained_trajectory_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_trained_trajectory_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/trained_trajectory_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/trained_trajectory_service.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/trained_trajectory_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/trained_trajectory_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | TrainedTrajectoryArtifact artifact; | Statement / continuation | Contributes TrainedTrajectoryArtifact artifact; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | artifact.trajectory_file_path = | Statement / continuation | Contributes artifact.trajectory_file_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | "/robot/service/example.traj"; | Statement / continuation | Contributes "/robot/service/example.traj"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | artifact.model_file_path = | Statement / continuation | Contributes artifact.model_file_path = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | "/robot/service/example.model"; | Statement / continuation | Contributes "/robot/service/example.model"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | artifact.joint_order = | Statement / continuation | Contributes artifact.joint_order = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | TrainedJointOrder::MUJOCO; | Statement / continuation | Contributes TrainedJointOrder::MUJOCO; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | * Deliberately 3 elements. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | * The SDK does not publish a fixed trained-model | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * vector length, so Section 27 must not invent | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * a "must equal 29" rule. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | artifact.params.push_back( | Call, signature or argument list | Uses artifact.params.push_back in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | artifact.params.push_back |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | {0.25, 0.25, 0.25}, | Statement / continuation | Contributes {0.25, 0.25, 0.25}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | {40.0, 40.0, 40.0}, | Statement / continuation | Contributes {40.0, 40.0, 40.0}, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | {1.0, 1.0, 1.0} | Statement / continuation | Contributes {1.0, 1.0, 1.0} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | TrainedTrajectoryValidator validator; | Statement / continuation | Contributes TrainedTrajectoryValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | auto validation = | Statement / continuation | Contributes auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | validator.validate(artifact); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | if (!validation.valid) | Branch, loop or handler | Controls the following block with if (!validation.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | &lt;&lt; "[FAIL] valid artifact metadata" | JSX or markup | Contributes &lt;&lt; "[FAIL] valid artifact metadata" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | * No artificial 29-element restriction. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 54 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 55 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | artifact.params[0]. | Statement / continuation | Contributes artifact.params[0]. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | action_scale.size() != 3) | Call, signature or argument list | Uses action_scale.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | action_scale.size |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | &lt;&lt; "[FAIL] variable vector length test setup" | JSX or markup | Contributes &lt;&lt; "[FAIL] variable vector length test setup" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | auto bad = | Statement / continuation | Contributes auto bad = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | artifact; | Statement / continuation | Contributes artifact; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | bad.params[0].kd = | Statement / continuation | Contributes bad.params[0].kd = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | {1.0, 1.0}; | Statement / continuation | Contributes {1.0, 1.0}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | validation = | Statement / continuation | Contributes validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | validator.validate(bad); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 76 | validation.valid \|\| | Statement / continuation | Contributes validation.valid \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | validation.status != | Statement / continuation | Contributes validation.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | TrainedArtifactValidationStatus:: | Statement / continuation | Contributes TrainedArtifactValidationStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | PARAMETER_VECTOR_SIZE_MISMATCH) | Statement / continuation | Contributes PARAMETER_VECTOR_SIZE_MISMATCH) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "[FAIL] vector consistency validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] vector consistency validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | ActionValidationRequest request; | Statement / continuation | Contributes ActionValidationRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | request.mode_known = true; | Assignment / declaration | Sets or initializes state with request.mode_known = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 97 | request.mode_acceptable = true; | Assignment / declaration | Sets or initializes state with request.mode_acceptable = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | request.artifact_available = true; | Assignment / declaration | Sets or initializes state with request.artifact_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | request.trajectory_id_available = true; | Assignment / declaration | Sets or initializes state with request.trajectory_id_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 101 | request.configuration_verified = true; | Assignment / declaration | Sets or initializes state with request.configuration_verified = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | MockTrainedTrajectoryBackend backend; | Statement / continuation | Contributes MockTrainedTrajectoryBackend backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | TrainedTrajectoryService service; | Statement / continuation | Contributes TrainedTrajectoryService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | auto load = | Statement / continuation | Contributes auto load = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | service.load( | Call, signature or argument list | Uses service.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.load |
| 109 | artifact, | Statement / continuation | Contributes artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 114 | !load.success \|\| | Statement / continuation | Contributes !load.success \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | load.trajectory_id.empty() \|\| | Call, signature or argument list | Uses load.trajectory_id.empty in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | load.trajectory_id.empty |
| 116 | backend.loadCount() != 1) | Call, signature or argument list | Uses backend.loadCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backend.loadCount |
| 117 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | &lt;&lt; "[FAIL] mock load" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock load" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 120 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | const std::string tid = | Statement / continuation | Contributes const std::string tid = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | load.trajectory_id; | Statement / continuation | Contributes load.trajectory_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | auto activate = | Statement / continuation | Contributes auto activate = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | service.activate( | Call, signature or argument list | Uses service.activate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.activate |
| 130 | tid, | Statement / continuation | Contributes tid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 135 | !activate.success \|\| | Statement / continuation | Contributes !activate.success \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | activate.runtime_state != | Statement / continuation | Contributes activate.runtime_state != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | TrainedRuntimeState::RUNNING \|\| | Statement / continuation | Contributes TrainedRuntimeState::RUNNING \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | backend.activateCount() != 1) | Call, signature or argument list | Uses backend.activateCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backend.activateCount |
| 139 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;&lt; "[FAIL] mock activate" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock activate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | auto status = | Statement / continuation | Contributes auto status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | service.status( | Call, signature or argument list | Uses service.status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.status |
| 149 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 152 | !status.success \|\| | Statement / continuation | Contributes !status.success \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | status.runtime_state != | Statement / continuation | Contributes status.runtime_state != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | TrainedRuntimeState::RUNNING \|\| | Statement / continuation | Contributes TrainedRuntimeState::RUNNING \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | status.trajectory_id != tid) | Statement / continuation | Contributes status.trajectory_id != tid) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | &lt;&lt; "[FAIL] mock running status" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock running status" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 159 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 162 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | auto unload = | Statement / continuation | Contributes auto unload = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | service.unload( | Call, signature or argument list | Uses service.unload in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.unload |
| 166 | tid, | Statement / continuation | Contributes tid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 171 | !unload.success \|\| | Statement / continuation | Contributes !unload.success \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | backend.unloadCount() != 1) | Call, signature or argument list | Uses backend.unloadCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | backend.unloadCount |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | &lt;&lt; "[FAIL] mock unload" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock unload" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 176 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 179 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | status = | Statement / continuation | Contributes status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | service.status( | Call, signature or argument list | Uses service.status in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.status |
| 183 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 186 | !status.success \|\| | Statement / continuation | Contributes !status.success \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | status.runtime_state != | Statement / continuation | Contributes status.runtime_state != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | TrainedRuntimeState::IDLE) | Statement / continuation | Contributes TrainedRuntimeState::IDLE) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | &lt;&lt; "[FAIL] mock idle status" | JSX or markup | Contributes &lt;&lt; "[FAIL] mock idle status" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 192 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 195 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 198 | * Section 25 execute gate must still apply. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 199 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 200 | auto blocked_request = | Statement / continuation | Contributes auto blocked_request = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | request; | Statement / continuation | Contributes request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | blocked_request.explicit_execute = | Statement / continuation | Contributes blocked_request.explicit_execute = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | MockTrainedTrajectoryBackend blocked_backend; | Statement / continuation | Contributes MockTrainedTrajectoryBackend blocked_backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | load = | Statement / continuation | Contributes load = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | service.load( | Call, signature or argument list | Uses service.load in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.load |
| 210 | artifact, | Statement / continuation | Contributes artifact, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | blocked_request, | Statement / continuation | Contributes blocked_request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | blocked_backend); | Statement / continuation | Contributes blocked_backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 215 | load.success \|\| | Statement / continuation | Contributes load.success \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | load.status != | Statement / continuation | Contributes load.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | TrainedLifecycleStatus:: | Statement / continuation | Contributes TrainedLifecycleStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | BLOCKED_ACTION_VALIDATION \|\| | Statement / continuation | Contributes BLOCKED_ACTION_VALIDATION \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | blocked_backend.loadCount() != 0) | Call, signature or argument list | Uses blocked_backend.loadCount in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | blocked_backend.loadCount |
| 220 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | &lt;&lt; "[FAIL] Section 25 gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] Section 25 gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 223 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 226 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 229 | * Both official JointOrder values are representable. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 230 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 231 | artifact.joint_order = | Statement / continuation | Contributes artifact.joint_order = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | TrainedJointOrder::ISAAC_LAB; | Statement / continuation | Contributes TrainedJointOrder::ISAAC_LAB; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | validation = | Statement / continuation | Contributes validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | validator.validate(artifact); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 236 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 237 | if (!validation.valid) | Branch, loop or handler | Controls the following block with if (!validation.valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | &lt;&lt; "[FAIL] IsaacLab joint order" | JSX or markup | Contributes &lt;&lt; "[FAIL] IsaacLab joint order" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 241 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 244 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | TrainedTrajectoryFormatter formatter; | Statement / continuation | Contributes TrainedTrajectoryFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | const auto artifact_json = | Statement / continuation | Contributes const auto artifact_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | formatter.artifactToJson( | Call, signature or argument list | Uses formatter.artifactToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.artifactToJson |
| 250 | artifact); | Statement / continuation | Contributes artifact); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | const auto result_json = | Statement / continuation | Contributes const auto result_json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | formatter.resultToJson( | Call, signature or argument list | Uses formatter.resultToJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.resultToJson |
| 254 | status); | Statement / continuation | Contributes status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 257 | artifact_json.find( | Call, signature or argument list | Uses artifact_json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | artifact_json.find |
| 258 | "\\"joint_order\\":1") == | Statement / continuation | Contributes "\\"joint_order\\":1") == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | std::string::npos) | Statement / continuation | Contributes std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | &lt;&lt; "[FAIL] artifact JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] artifact JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 263 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 265 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 266 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | &lt;&lt; artifact_json | JSX or markup | Contributes &lt;&lt; artifact_json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 270 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | &lt;&lt; result_json | JSX or markup | Contributes &lt;&lt; result_json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 274 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | &lt;&lt; "[PASS] MuJoCo joint order" | JSX or markup | Contributes &lt;&lt; "[PASS] MuJoCo joint order" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 278 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | &lt;&lt; "[PASS] IsaacLab joint order" | JSX or markup | Contributes &lt;&lt; "[PASS] IsaacLab joint order" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 282 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | &lt;&lt; "[PASS] multiple parameter sets supported by model" | JSX or markup | Contributes &lt;&lt; "[PASS] multiple parameter sets supported by model" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 286 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | &lt;&lt; "[PASS] no invented 29-element trained-vector rule" | JSX or markup | Contributes &lt;&lt; "[PASS] no invented 29-element trained-vector rule" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 290 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | &lt;&lt; "[PASS] per-set vector consistency" | JSX or markup | Contributes &lt;&lt; "[PASS] per-set vector consistency" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 294 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 295 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 296 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | &lt;&lt; "[PASS] Section 25 validation integration" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 25 validation integration" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 298 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | &lt;&lt; "[PASS] mock load" | JSX or markup | Contributes &lt;&lt; "[PASS] mock load" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 302 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | &lt;&lt; "[PASS] mock activate" | JSX or markup | Contributes &lt;&lt; "[PASS] mock activate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 306 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | &lt;&lt; "[PASS] mock running status" | JSX or markup | Contributes &lt;&lt; "[PASS] mock running status" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 310 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | &lt;&lt; "[PASS] mock unload" | JSX or markup | Contributes &lt;&lt; "[PASS] mock unload" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 314 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | &lt;&lt; "[PASS] mock idle status" | JSX or markup | Contributes &lt;&lt; "[PASS] mock idle status" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 318 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | &lt;&lt; "[PASS] Section 27" | JSX or markup | Contributes &lt;&lt; "[PASS] Section 27" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 322 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 325 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e272997bbda49a"></a>

#### 10.1163 Booster_T2/tests/test_turning_motion.cpp

- Package and format — · cpp · test/development. 186 lines.
- Role test turning motion — Behavioral check or test support.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/turning_motion_formatter.hpp](part_076.md#f-32c94ebe3360d3), [Booster_T2/include/booster_t2/turning_motion_service.hpp](part_076.md#f-da2fdfcdf496f0), [Booster_T2/include/booster_t2/turning_motion_store.hpp](part_076.md#f-d68e8180013dfb).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/turning_motion_formatter.hpp"
    5  #include "booster_t2/turning_motion_service.hpp"
    6  #include "booster_t2/turning_motion_store.hpp"
    7  
    8  int main()
    9  {
   10      booster_t2::TurningMotionService service;
   11  
   12      /*
   13       * Gate must block command when authorization
   14       * is not explicitly enabled.
   15       */
   16      booster_t2::TurningMotionRequest blocked;
   17  
   18      blocked.direction =
   19          booster_t2::TurningDirection::LEFT;
   20  
   21      blocked.yaw_rate_rad_s = 0.20F;
   22      blocked.duration_ms = 1000;
   23  
   24      blocked.enable_hardware = false;
   25      blocked.enable_commands = false;
   26      blocked.explicit_execute = false;
   27  
   28      const auto blocked_result =
   29          service.executeMock(blocked);
   30  
   31      if (
   32          blocked_result.status !=
   33              booster_t2::TurningMotionStatus::BLOCKED ||
   34          blocked_result.command_sent)
   35      {
   36          std::cerr
   37              << "[FAIL] command gate"
   38              << std::endl;
   39  
   40          return 1;
   41      }
   42  
   43      /*
   44       * Intended left / CCW.
   45       */
   46      booster_t2::TurningMotionRequest left;
   47  
   48      left.direction =
   49          booster_t2::TurningDirection::LEFT;
   50  
   51      left.yaw_rate_rad_s = 0.20F;
   52      left.duration_ms = 1000;
   53  
   54      left.enable_hardware = true;
   55      left.enable_commands = true;
   56      left.explicit_execute = true;
   57  
   58      const auto left_result =
   59          service.executeMock(left);
   60  
   61      if (
   62          left_result.status !=
   63              booster_t2::TurningMotionStatus::SUCCESS ||
   64          left_result.commanded_vyaw_rad_s <= 0.0F ||
   65          !left_result.stop_sent)
   66      {
   67          std::cerr
   68              << "[FAIL] left turning command"
   69              << std::endl;
   70  
   71          return 1;
   72      }
   73  
   74      /*
   75       * Intended right / CW.
   76       */
   77      auto right = left;
   78  
   79      right.direction =
   80          booster_t2::TurningDirection::RIGHT;
   81  
   82      const auto right_result =
   83          service.executeMock(right);
   84  
   85      if (
   86          right_result.status !=
   87              booster_t2::TurningMotionStatus::SUCCESS ||
   88          right_result.commanded_vyaw_rad_s >= 0.0F ||
   89          !right_result.stop_sent)
   90      {
   91          std::cerr
   92              << "[FAIL] right turning command"
   93              << std::endl;
   94  
   95          return 1;
   96      }
   97  
   98      /*
   99       * Reject excessive application-test yaw rate.
  100       */
  101      auto excessive =
  102          left;
  103  
  104      excessive.yaw_rate_rad_s = 9.0F;
  105  
  106      if (
  107          service.executeMock(excessive).status !=
  108          booster_t2::TurningMotionStatus::INVALID_REQUEST)
  109      {
  110          std::cerr
  111              << "[FAIL] excessive yaw rejection"
  112              << std::endl;
  113  
  114          return 1;
  115      }
  116  
  117      /*
  118       * Reject zero duration.
  119       */
  120      auto zero_duration =
  121          left;
  122  
  123      zero_duration.duration_ms = 0;
  124  
  125      if (
  126          service.executeMock(zero_duration).status !=
  127          booster_t2::TurningMotionStatus::INVALID_REQUEST)
  128      {
  129          std::cerr
  130              << "[FAIL] duration validation"
  131              << std::endl;
  132  
  133          return 1;
  134      }
  135  
  136      booster_t2::TurningMotionStore store;
  137  
  138      store.update(right_result);
  139  
  140      const auto snapshot =
  141          store.snapshot();
  142  
  143      if (
  144          snapshot.direction !=
  145          booster_t2::TurningDirection::RIGHT)
  146      {
  147          std::cerr
  148              << "[FAIL] turning store"
  149              << std::endl;
  150  
  151          return 1;
  152      }
  153  
  154      booster_t2::TurningMotionFormatter formatter;
  155  
  156      const auto json =
  157          formatter.toJson(snapshot);
  158  
  159      std::cout
  160          << json
  161          << std::endl;
  162  
  163      if (
  164          json.find(
  165              "\"status\":\"SUCCESS\"")
  166          == std::string::npos)
  167      {
  168          std::cerr
  169              << "[FAIL] turning JSON"
  170              << std::endl;
  171  
  172          return 1;
  173      }
  174  
  175      std::cout << "[PASS] command gate" << std::endl;
  176      std::cout << "[PASS] mock intended-left turn" << std::endl;
  177      std::cout << "[PASS] mock intended-right turn" << std::endl;
  178      std::cout << "[PASS] stop-after-turn" << std::endl;
  179      std::cout << "[PASS] yaw-rate validation" << std::endl;
  180      std::cout << "[PASS] duration validation" << std::endl;
  181      std::cout << "[PASS] turning store" << std::endl;
  182      std::cout << "[PASS] turning JSON" << std::endl;
  183      std::cout << "[PASS] Section 15" << std::endl;
  184  
  185      return 0;
  186  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/turning_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/turning_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/turning_motion_store.hpp" | Preprocessor directive | Applies #include "booster_t2/turning_motion_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | booster_t2::TurningMotionService service; | Statement / continuation | Contributes booster_t2::TurningMotionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * Gate must block command when authorization | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * is not explicitly enabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | booster_t2::TurningMotionRequest blocked; | Statement / continuation | Contributes booster_t2::TurningMotionRequest blocked; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | blocked.direction = | Statement / continuation | Contributes blocked.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | booster_t2::TurningDirection::LEFT; | Statement / continuation | Contributes booster_t2::TurningDirection::LEFT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | blocked.yaw_rate_rad_s = 0.20F; | Assignment / declaration | Sets or initializes state with blocked.yaw_rate_rad_s = 0.20F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | blocked.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with blocked.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | blocked.enable_hardware = false; | Assignment / declaration | Sets or initializes state with blocked.enable_hardware = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | blocked.enable_commands = false; | Assignment / declaration | Sets or initializes state with blocked.enable_commands = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | blocked.explicit_execute = false; | Assignment / declaration | Sets or initializes state with blocked.explicit_execute = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | const auto blocked_result = | Statement / continuation | Contributes const auto blocked_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | service.executeMock(blocked); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | blocked_result.status != | Statement / continuation | Contributes blocked_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | booster_t2::TurningMotionStatus::BLOCKED \|\| | Statement / continuation | Contributes booster_t2::TurningMotionStatus::BLOCKED \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | blocked_result.command_sent) | Statement / continuation | Contributes blocked_result.command_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | &lt;&lt; "[FAIL] command gate" | JSX or markup | Contributes &lt;&lt; "[FAIL] command gate" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | * Intended left / CCW. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 46 | booster_t2::TurningMotionRequest left; | Statement / continuation | Contributes booster_t2::TurningMotionRequest left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | left.direction = | Statement / continuation | Contributes left.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | booster_t2::TurningDirection::LEFT; | Statement / continuation | Contributes booster_t2::TurningDirection::LEFT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | left.yaw_rate_rad_s = 0.20F; | Assignment / declaration | Sets or initializes state with left.yaw_rate_rad_s = 0.20F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | left.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with left.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | left.enable_hardware = true; | Assignment / declaration | Sets or initializes state with left.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | left.enable_commands = true; | Assignment / declaration | Sets or initializes state with left.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 | left.explicit_execute = true; | Assignment / declaration | Sets or initializes state with left.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | const auto left_result = | Statement / continuation | Contributes const auto left_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | service.executeMock(left); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | left_result.status != | Statement / continuation | Contributes left_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | booster_t2::TurningMotionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::TurningMotionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | left_result.commanded_vyaw_rad_s &lt;= 0.0F \|\| | Statement / continuation | Contributes left_result.commanded_vyaw_rad_s &lt;= 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | !left_result.stop_sent) | Statement / continuation | Contributes !left_result.stop_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; "[FAIL] left turning command" | JSX or markup | Contributes &lt;&lt; "[FAIL] left turning command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 69 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 75 | * Intended right / CW. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | auto right = left; | Assignment / declaration | Sets or initializes state with auto right = left;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | right.direction = | Statement / continuation | Contributes right.direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | booster_t2::TurningDirection::RIGHT; | Statement / continuation | Contributes booster_t2::TurningDirection::RIGHT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | const auto right_result = | Statement / continuation | Contributes const auto right_result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | service.executeMock(right); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | right_result.status != | Statement / continuation | Contributes right_result.status != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | booster_t2::TurningMotionStatus::SUCCESS \|\| | Statement / continuation | Contributes booster_t2::TurningMotionStatus::SUCCESS \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | right_result.commanded_vyaw_rad_s &gt;= 0.0F \|\| | Statement / continuation | Contributes right_result.commanded_vyaw_rad_s &gt;= 0.0F \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | !right_result.stop_sent) | Statement / continuation | Contributes !right_result.stop_sent) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | &lt;&lt; "[FAIL] right turning command" | JSX or markup | Contributes &lt;&lt; "[FAIL] right turning command" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | * Reject excessive application-test yaw rate. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | auto excessive = | Statement / continuation | Contributes auto excessive = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | left; | Statement / continuation | Contributes left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | excessive.yaw_rate_rad_s = 9.0F; | Assignment / declaration | Sets or initializes state with excessive.yaw_rate_rad_s = 9.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | service.executeMock(excessive).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 108 | booster_t2::TurningMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::TurningMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | &lt;&lt; "[FAIL] excessive yaw rejection" | JSX or markup | Contributes &lt;&lt; "[FAIL] excessive yaw rejection" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | * Reject zero duration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 119 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 120 | auto zero_duration = | Statement / continuation | Contributes auto zero_duration = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | left; | Statement / continuation | Contributes left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | zero_duration.duration_ms = 0; | Assignment / declaration | Sets or initializes state with zero_duration.duration_ms = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 126 | service.executeMock(zero_duration).status != | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 127 | booster_t2::TurningMotionStatus::INVALID_REQUEST) | Statement / continuation | Contributes booster_t2::TurningMotionStatus::INVALID_REQUEST) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | &lt;&lt; "[FAIL] duration validation" | JSX or markup | Contributes &lt;&lt; "[FAIL] duration validation" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 131 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | booster_t2::TurningMotionStore store; | Statement / continuation | Contributes booster_t2::TurningMotionStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | store.update(right_result); | Call, signature or argument list | Uses store.update in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.update |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 144 | snapshot.direction != | Statement / continuation | Contributes snapshot.direction != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | booster_t2::TurningDirection::RIGHT) | Statement / continuation | Contributes booster_t2::TurningDirection::RIGHT) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | &lt;&lt; "[FAIL] turning store" | JSX or markup | Contributes &lt;&lt; "[FAIL] turning store" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 149 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | booster_t2::TurningMotionFormatter formatter; | Statement / continuation | Contributes booster_t2::TurningMotionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | const auto json = | Statement / continuation | Contributes const auto json = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | formatter.toJson(snapshot); | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | &lt;&lt; json | JSX or markup | Contributes &lt;&lt; json to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 164 | json.find( | Call, signature or argument list | Uses json.find in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | json.find |
| 165 | "\\"status\\":\\"SUCCESS\\"") | Statement / continuation | Contributes "\\"status\\":\\"SUCCESS\\"") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | == std::string::npos) | Statement / continuation | Contributes == std::string::npos) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | &lt;&lt; "[FAIL] turning JSON" | JSX or markup | Contributes &lt;&lt; "[FAIL] turning JSON" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 170 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 173 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] command gate" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | std::cout &lt;&lt; "[PASS] mock intended-left turn" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] mock intended-left turn" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | std::cout &lt;&lt; "[PASS] mock intended-right turn" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] mock intended-right turn" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | std::cout &lt;&lt; "[PASS] stop-after-turn" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] stop-after-turn" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | std::cout &lt;&lt; "[PASS] yaw-rate validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] yaw-rate validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | std::cout &lt;&lt; "[PASS] duration validation" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] duration validation" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | std::cout &lt;&lt; "[PASS] turning store" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] turning store" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | std::cout &lt;&lt; "[PASS] turning JSON" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] turning JSON" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | std::cout &lt;&lt; "[PASS] Section 15" &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; "[PASS] Section 15" &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 186 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-4ec2afa328070c"></a>

#### 10.1164 Booster_T2/tests/validation/yolo/test_static_yolo.py

- Package and format — · python · test/development. 356 lines.
- Role Validate the reusable YOLO engine on local images..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_engine.py](part_003.md#f-3e15ff1afd850b).
- Referenced by No incoming static filename match.
- Definitions verify_result L43, main L93.

**Original source with line numbers**

```python
    1  """Validate the reusable YOLO engine on local images."""
    2  
    3  import argparse
    4  import json
    5  import math
    6  import socket
    7  import statistics
    8  
    9  from datetime import datetime
   10  from pathlib import Path
   11  
   12  import cv2
   13  import numpy as np
   14  
   15  from booster_t2_perception.yolo_engine import YOLOEngine
   16  
   17  
   18  ROOT = Path(__file__).resolve().parents[3]
   19  
   20  IMAGE_DIR = (
   21      ROOT
   22      / "ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo"
   23  )
   24  
   25  MODEL_PATH = (
   26      ROOT
   27      / "ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt"
   28  )
   29  
   30  OUTPUT_ROOT = (
   31      Path.home()
   32      / "booster_t2_validation/yolo/static_results"
   33  )
   34  
   35  IMAGES = [
   36      "yolo_01_office.jpg",
   37      "yolo_02_bus.jpg",
   38      "yolo_03_people.jpg",
   39      "yolo_05_fasteners.jpg",
   40  ]
   41  
   42  
   43  def verify_result(result, image):
   44  
   45      height, width = image.shape[:2]
   46  
   47      assert result["width"] == width
   48      assert result["height"] == height
   49  
   50      assert result["bbox_format"] == "xyxy"
   51  
   52      assert (
   53          result["bbox_coordinate_space"]
   54          == "input_image"
   55      )
   56  
   57      assert result["detection_count"] == len(
   58          result["detections"]
   59      )
   60  
   61      assert math.isfinite(
   62          result["inference_seconds"]
   63      )
   64  
   65      assert result["inference_seconds"] >= 0
   66  
   67      for detection in result["detections"]:
   68  
   69          assert 0 <= detection["class_id"] < 80
   70  
   71          assert isinstance(
   72              detection["class_name"], str
   73          )
   74  
   75          assert (
   76              0.25 <= detection["confidence"] <= 1.0
   77          )
   78  
   79          x1, y1, x2, y2 = (
   80              detection["bbox_xyxy"]
   81          )
   82  
   83          assert 0 <= x1 < x2 <= width
   84  
   85          assert 0 <= y1 < y2 <= height
   86  
   87      json.dumps(
   88          result,
   89          allow_nan=False,
   90      )
   91  
   92  
   93  def main():
   94  
   95      parser = argparse.ArgumentParser()
   96  
   97      parser.add_argument(
   98          "--device",
   99          choices=["cpu", "cuda:0"],
  100          default="cuda:0",
  101      )
  102  
  103      args = parser.parse_args()
  104  
  105      interfaces = {
  106          name
  107          for _, name in socket.if_nameindex()
  108      }
  109  
  110      assert interfaces == {"lo"}
  111  
  112      print("[PASS] Strict network isolation")
  113  
  114      run_id = datetime.now().strftime(
  115          "%Y%m%d_%H%M%S_%f"
  116      )
  117  
  118      output_dir = OUTPUT_ROOT / run_id
  119  
  120      output_dir.mkdir(
  121          parents=True,
  122          exist_ok=False,
  123      )
  124  
  125      print("\n===== INITIALIZE YOLO ENGINE =====")
  126  
  127      engine = YOLOEngine(
  128          model_path=MODEL_PATH,
  129          device=args.device,
  130          image_size=640,
  131          min_confidence=0.25,
  132          iou_threshold=0.45,
  133          max_detections=100,
  134      )
  135  
  136      assert len(engine.class_names) == 80
  137  
  138      print("Model:", engine.model_path)
  139      print("Device:", engine.device)
  140      print("Classes:", len(engine.class_names))
  141  
  142      print(
  143          "Initialization:",
  144          f"{engine.initialization_time:.3f}s",
  145      )
  146  
  147      print("\n===== WARM-UP =====")
  148  
  149      warmup_image = cv2.imread(
  150          str(IMAGE_DIR / "yolo_02_bus.jpg")
  151      )
  152  
  153      assert warmup_image is not None
  154  
  155      for index in range(3):
  156  
  157          engine.detect(warmup_image)
  158  
  159          print(f"Warm-up {index + 1}/3")
  160  
  161      rows = []
  162  
  163      for filename in IMAGES:
  164  
  165          print(f"\n===== IMAGE: {filename} =====")
  166  
  167          path = IMAGE_DIR / filename
  168  
  169          image = cv2.imread(str(path))
  170  
  171          assert image is not None
  172  
  173          original = image.copy()
  174  
  175          result, raw_result = engine.detect(
  176              image
  177          )
  178  
  179          verify_result(result, image)
  180  
  181          assert np.array_equal(
  182              original,
  183              image,
  184          )
  185  
  186          annotated = engine.annotate(
  187              raw_result
  188          )
  189  
  190          assert annotated.shape == image.shape
  191  
  192          assert annotated.dtype == np.uint8
  193  
  194          assert np.array_equal(
  195              original,
  196              image,
  197          )
  198  
  199          classes = {
  200              item["class_name"]
  201              for item in result["detections"]
  202          }
  203  
  204          if filename == "yolo_02_bus.jpg":
  205  
  206              assert "bus" in classes
  207              assert "person" in classes
  208  
  209          if filename == "yolo_03_people.jpg":
  210  
  211              assert "person" in classes
  212  
  213          case_dir = output_dir / path.stem
  214  
  215          case_dir.mkdir()
  216  
  217          assert cv2.imwrite(
  218              str(case_dir / "annotated.jpg"),
  219              annotated,
  220          )
  221  
  222          (case_dir / "detections.json").write_text(
  223              json.dumps(
  224                  result,
  225                  indent=2,
  226                  ensure_ascii=False,
  227                  allow_nan=False,
  228              ) + "\n",
  229              encoding="utf-8",
  230          )
  231  
  232          elapsed_ms = (
  233              result["inference_seconds"] * 1000
  234          )
  235  
  236          rows.append({
  237              "image": filename,
  238              "width": result["width"],
  239              "height": result["height"],
  240              "detection_count": (
  241                  result["detection_count"]
  242              ),
  243              "classes": sorted(classes),
  244              "prediction_ms": elapsed_ms,
  245              "status": "PASS",
  246          })
  247  
  248          print("Dimensions:", image.shape)
  249  
  250          print(
  251              "Detections:",
  252              result["detection_count"],
  253          )
  254  
  255          print("Classes:", sorted(classes))
  256  
  257          print(
  258              f"Prediction: {elapsed_ms:.2f} ms"
  259          )
  260  
  261          for detection in result["detections"]:
  262  
  263              print(
  264                  f"  {detection['class_name']:15s} "
  265                  f"{detection['confidence']:.2%}"
  266              )
  267  
  268          print("[PASS]", filename)
  269  
  270      average_ms = statistics.mean(
  271          row["prediction_ms"]
  272          for row in rows
  273      )
  274  
  275      summary = {
  276          "status": "PASS",
  277          "device": args.device,
  278          "network_isolated": True,
  279          "images_tested": len(rows),
  280          "images_passed": len(rows),
  281          "average_prediction_ms": average_ms,
  282          "results": rows,
  283      }
  284  
  285      (output_dir / "summary.json").write_text(
  286          json.dumps(
  287              summary,
  288              indent=2,
  289              allow_nan=False,
  290          ) + "\n",
  291          encoding="utf-8",
  292      )
  293  
  294      lines = [
  295          "# Static YOLO Validation",
  296          "",
  297          "- Status: PASS",
  298          f"- Device: {args.device}",
  299          "- Network: isolated",
  300          f"- Images tested: {len(rows)}",
  301          "",
  302          "| Image | Objects | Classes | Time |",
  303          "|---|---:|---|---:|",
  304      ]
  305  
  306      for row in rows:
  307  
  308          classes = ", ".join(row["classes"])
  309  
  310          lines.append(
  311              f"| {row['image']} "
  312              f"| {row['detection_count']} "
  313              f"| {classes or 'None'} "
  314              f"| {row['prediction_ms']:.2f} ms |"
  315          )
  316  
  317      lines.extend([
  318          "",
  319          "## Limitations",
  320          "",
  321          "- No complete ground-truth annotations.",
  322          "- Fastener detection is exploratory.",
  323          "- Single measured prediction per image.",
  324          "- COCO weights have no dedicated fastener classes.",
  325      ])
  326  
  327      (output_dir / "SUMMARY.md").write_text(
  328          "\n".join(lines) + "\n",
  329          encoding="utf-8",
  330      )
  331  
  332      print("\n========================================")
  333      print(" STATIC YOLO VALIDATION SUMMARY")
  334      print("========================================")
  335  
  336      print("Device:", args.device)
  337  
  338      print(
  339          f"Images passed: {len(rows)}/{len(IMAGES)}"
  340      )
  341  
  342      print(
  343          f"Average prediction: {average_ms:.2f} ms"
  344      )
  345  
  346      print("Reports:", output_dir)
  347  
  348      assert len(rows) == len(IMAGES)
  349  
  350      print("[PASS] STATIC YOLO VALIDATION")
  351  
  352      return 0
  353  
  354  
  355  if __name__ == "__main__":
  356      raise SystemExit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Validate the reusable YOLO engine on local images.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import socket | Python import | import socket | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import statistics | Python import | import statistics | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from datetime import datetime | Python import | from datetime import datetime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from booster_t2_perception.yolo_engine import YOLOEngine | Python import | from booster_t2_perception.yolo_engine import YOLOEngine | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | ROOT = Path(__file__).resolve().parents[3] | Assignment / annotation | Updates ROOT from Path(__file__).resolve().parents[3]. | Evaluated in module / file scope; state changes may affect later calls. | ROOT |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | IMAGE_DIR = ( | Assignment / annotation | Updates IMAGE_DIR from ROOT / 'ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo'. | Evaluated in module / file scope; state changes may affect later calls. | IMAGE_DIR |
| 21 | ROOT | Statement / continuation | Contributes ROOT to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | / "ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo" | Statement / continuation | Contributes / "ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | MODEL_PATH = ( | Assignment / annotation | Updates MODEL_PATH from ROOT / 'ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt'. | Evaluated in module / file scope; state changes may affect later calls. | MODEL_PATH |
| 26 | ROOT | Statement / continuation | Contributes ROOT to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | / "ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt" | Statement / continuation | Contributes / "ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | OUTPUT_ROOT = ( | Assignment / annotation | Updates OUTPUT_ROOT from Path.home() / 'booster_t2_validation/yolo/static_results'. | Evaluated in module / file scope; state changes may affect later calls. | OUTPUT_ROOT |
| 31 | Path.home() | Function or method call | Applies Path.home to the configured arguments. | Runs when module / file scope reaches the expression. | Path.home |
| 32 | / "booster_t2_validation/yolo/static_results" | Statement / continuation | Contributes / "booster_t2_validation/yolo/static_results" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | IMAGES = [ | Assignment / annotation | Updates IMAGES from ['yolo_01_office.jpg', 'yolo_02_bus.jpg', 'yolo_03_people.jpg', 'yolo_05_fasteners.jpg']. | Evaluated in module / file scope; state changes may affect later calls. | IMAGES |
| 36 | "yolo_01_office.jpg", | Statement / continuation | Contributes "yolo_01_office.jpg", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | "yolo_02_bus.jpg", | Statement / continuation | Contributes "yolo_02_bus.jpg", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | "yolo_03_people.jpg", | Statement / continuation | Contributes "yolo_03_people.jpg", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "yolo_05_fasteners.jpg", | Statement / continuation | Contributes "yolo_05_fasteners.jpg", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def verify_result(result, image): | Function definition | Binds verify_result with arguments result, image . | Defines the callable during module or class initialization; body runs on invocation. | verify_result |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | height, width = image.shape[:2] | Assignment / annotation | Updates (height, width) from image.shape[:2]. | Evaluated in verify_result; state changes may affect later calls. | (height, width) |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | assert result["width"] == width | Assertion | Checks result['width'] == width. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 48 | assert result["height"] == height | Assertion | Checks result['height'] == height. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | assert result["bbox_format"] == "xyxy" | Assertion | Checks result['bbox_format'] == 'xyxy'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | assert ( | Assertion | Checks result['bbox_coordinate_space'] == 'input_image'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 53 | result["bbox_coordinate_space"] | Statement / continuation | Contributes result["bbox_coordinate_space"] to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 54 | == "input_image" | Statement / continuation | Contributes == "input_image" to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 55 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | assert result["detection_count"] == len( | Assertion | Checks result['detection_count'] == len(result['detections']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 58 | result["detections"] | Statement / continuation | Contributes result["detections"] to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 59 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | assert math.isfinite( | Assertion | Checks math.isfinite(result['inference_seconds']). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 62 | result["inference_seconds"] | Statement / continuation | Contributes result["inference_seconds"] to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 63 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | assert result["inference_seconds"] &gt;= 0 | Assertion | Checks result['inference_seconds'] &gt;= 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | for detection in result["detections"]: | Iteration | Binds detection for members of result['detections']. | Repeats the enclosed operations in verify_result. | Loop body |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | assert 0 &lt;= detection["class_id"] &lt; 80 | Assertion | Checks 0 &lt;= detection['class_id'] &lt; 80. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | assert isinstance( | Assertion | Checks isinstance(detection['class_name'], str). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 72 | detection["class_name"], str | Statement / continuation | Contributes detection["class_name"], str to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 73 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | assert ( | Assertion | Checks 0.25 &lt;= detection['confidence'] &lt;= 1.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 76 | 0.25 &lt;= detection["confidence"] &lt;= 1.0 | Statement / continuation | Contributes 0.25 &lt;= detection["confidence"] &lt;= 1.0 to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 77 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | x1, y1, x2, y2 = ( | Assignment / annotation | Updates (x1, y1, x2, y2) from detection['bbox_xyxy']. | Evaluated in verify_result; state changes may affect later calls. | (x1, y1, x2, y2) |
| 80 | detection["bbox_xyxy"] | Statement / continuation | Contributes detection["bbox_xyxy"] to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 81 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | assert 0 &lt;= x1 &lt; x2 &lt;= width | Assertion | Checks 0 &lt;= x1 &lt; x2 &lt;= width. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | assert 0 &lt;= y1 &lt; y2 &lt;= height | Assertion | Checks 0 &lt;= y1 &lt; y2 &lt;= height. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | json.dumps( | Function or method call | Applies json.dumps to result. | Runs when verify_result reaches the expression. | json.dumps |
| 88 | result, | Statement / continuation | Contributes result, to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 89 | allow_nan=False, | Statement / continuation | Contributes allow_nan=False, to the surrounding expression, declaration or configuration. | Interpreted in verify_result; effects depend on adjacent lines. | Enclosing construct |
| 90 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | parser = argparse.ArgumentParser() | Assignment / annotation | Updates parser from argparse.ArgumentParser(). | Evaluated in main; state changes may affect later calls. | parser |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | parser.add_argument( | Function or method call | Applies parser.add_argument to '--device'. | Runs when main reaches the expression. | parser.add_argument |
| 98 | "--device", | Statement / continuation | Contributes "--device", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 99 | choices=["cpu", "cuda:0"], | Statement / continuation | Contributes choices=["cpu", "cuda:0"], to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 100 | default="cuda:0", | Statement / continuation | Contributes default="cuda:0", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | interfaces = { | Assignment / annotation | Updates interfaces from {name for _, name in socket.if_nameindex()}. | Evaluated in main; state changes may affect later calls. | interfaces |
| 106 | name | Statement / continuation | Contributes name to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 107 | for _, name in socket.if_nameindex() | Function or method call | Applies socket.if_nameindex to the configured arguments. | Runs when main reaches the expression. | socket.if_nameindex |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | assert interfaces == {"lo"} | Assertion | Checks interfaces == {'lo'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | print("[PASS] Strict network isolation") | Function or method call | Applies print to '[PASS] Strict network isolation'. | Runs when main reaches the expression. | print |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | run_id = datetime.now().strftime( | Assignment / annotation | Updates run_id from datetime.now().strftime('%Y%m%d_%H%M%S_%f'). | Evaluated in main; state changes may affect later calls. | run_id |
| 115 | "%Y%m%d_%H%M%S_%f" | Statement / continuation | Contributes "%Y%m%d_%H%M%S_%f" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 116 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | output_dir = OUTPUT_ROOT / run_id | Assignment / annotation | Updates output_dir from OUTPUT_ROOT / run_id. | Evaluated in main; state changes may affect later calls. | output_dir |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | output_dir.mkdir( | Function or method call | Applies output_dir.mkdir to the configured arguments. | Runs when main reaches the expression. | output_dir.mkdir |
| 121 | parents=True, | Statement / continuation | Contributes parents=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 122 | exist_ok=False, | Statement / continuation | Contributes exist_ok=False, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 123 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | print("\\n===== INITIALIZE YOLO ENGINE =====") | Function or method call | Applies print to '\\n===== INITIALIZE YOLO ENGINE ====='. | Runs when main reaches the expression. | print |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | engine = YOLOEngine( | Assignment / annotation | Updates engine from YOLOEngine(model_path=MODEL_PATH, device=args.device, image_size=640, min_confidence=0.25, iou_threshold=0.45, max_detections=100). | Evaluated in main; state changes may affect later calls. | engine |
| 128 | model_path=MODEL_PATH, | Statement / continuation | Contributes model_path=MODEL_PATH, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 129 | device=args.device, | Statement / continuation | Contributes device=args.device, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 130 | image_size=640, | Statement / continuation | Contributes image_size=640, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 131 | min_confidence=0.25, | Statement / continuation | Contributes min_confidence=0.25, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 132 | iou_threshold=0.45, | Statement / continuation | Contributes iou_threshold=0.45, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 133 | max_detections=100, | Statement / continuation | Contributes max_detections=100, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 134 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | assert len(engine.class_names) == 80 | Assertion | Checks len(engine.class_names) == 80. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | print("Model:", engine.model_path) | Function or method call | Applies print to 'Model:', engine.model_path. | Runs when main reaches the expression. | print |
| 139 | print("Device:", engine.device) | Function or method call | Applies print to 'Device:', engine.device. | Runs when main reaches the expression. | print |
| 140 | print("Classes:", len(engine.class_names)) | Function or method call | Applies print to 'Classes:', len(engine.class_names). | Runs when main reaches the expression. | print |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | print( | Function or method call | Applies print to 'Initialization:', f'{engine.initialization_time:.3f}s'. | Runs when main reaches the expression. | print |
| 143 | "Initialization:", | Statement / continuation | Contributes "Initialization:", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 144 | f"{engine.initialization_time:.3f}s", | Statement / continuation | Contributes f"{engine.initialization_time:.3f}s", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 145 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | print("\\n===== WARM-UP =====") | Function or method call | Applies print to '\\n===== WARM-UP ====='. | Runs when main reaches the expression. | print |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | warmup_image = cv2.imread( | Assignment / annotation | Updates warmup_image from cv2.imread(str(IMAGE_DIR / 'yolo_02_bus.jpg')). | Evaluated in main; state changes may affect later calls. | warmup_image |
| 150 | str(IMAGE_DIR / "yolo_02_bus.jpg") | Function or method call | Applies str to IMAGE_DIR / 'yolo_02_bus.jpg'. | Runs when main reaches the expression. | str |
| 151 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | assert warmup_image is not None | Assertion | Checks warmup_image is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | for index in range(3): | Iteration | Binds index for members of range(3). | Repeats the enclosed operations in main. | Loop body |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | engine.detect(warmup_image) | Function or method call | Applies engine.detect to warmup_image. | Runs when main reaches the expression. | engine.detect |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | print(f"Warm-up {index + 1}/3") | Function or method call | Applies print to f'Warm-up {index + 1}/3'. | Runs when main reaches the expression. | print |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | rows = [] | Assignment / annotation | Updates rows from []. | Evaluated in main; state changes may affect later calls. | rows |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | for filename in IMAGES: | Iteration | Binds filename for members of IMAGES. | Repeats the enclosed operations in main. | Loop body |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | print(f"\\n===== IMAGE: {filename} =====") | Function or method call | Applies print to f'\\n===== IMAGE: {filename} ====='. | Runs when main reaches the expression. | print |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | path = IMAGE_DIR / filename | Assignment / annotation | Updates path from IMAGE_DIR / filename. | Evaluated in main; state changes may affect later calls. | path |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | image = cv2.imread(str(path)) | Assignment / annotation | Updates image from cv2.imread(str(path)). | Evaluated in main; state changes may affect later calls. | image |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | assert image is not None | Assertion | Checks image is not None. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | original = image.copy() | Assignment / annotation | Updates original from image.copy(). | Evaluated in main; state changes may affect later calls. | original |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | result, raw_result = engine.detect( | Assignment / annotation | Updates (result, raw_result) from engine.detect(image). | Evaluated in main; state changes may affect later calls. | (result, raw_result) |
| 176 | image | Statement / continuation | Contributes image to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 177 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | verify_result(result, image) | Function or method call | Applies verify_result to result, image. | Runs when main reaches the expression. | verify_result |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | assert np.array_equal( | Assertion | Checks np.array_equal(original, image). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 182 | original, | Statement / continuation | Contributes original, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 183 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 184 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | annotated = engine.annotate( | Assignment / annotation | Updates annotated from engine.annotate(raw_result). | Evaluated in main; state changes may affect later calls. | annotated |
| 187 | raw_result | Statement / continuation | Contributes raw_result to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 188 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | assert annotated.shape == image.shape | Assertion | Checks annotated.shape == image.shape. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | assert annotated.dtype == np.uint8 | Assertion | Checks annotated.dtype == np.uint8. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | assert np.array_equal( | Assertion | Checks np.array_equal(original, image). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 195 | original, | Statement / continuation | Contributes original, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 196 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 197 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | classes = { | Assignment / annotation | Updates classes from {item['class_name'] for item in result['detections']}. | Evaluated in main; state changes may affect later calls. | classes |
| 200 | item["class_name"] | Statement / continuation | Contributes item["class_name"] to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 201 | for item in result["detections"] | Statement / continuation | Contributes for item in result["detections"] to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 202 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | if filename == "yolo_02_bus.jpg": | Conditional | Checks filename == 'yolo_02_bus.jpg'. | Only the matching branch executes in main. | Branch body |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | assert "bus" in classes | Assertion | Checks 'bus' in classes. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 207 | assert "person" in classes | Assertion | Checks 'person' in classes. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | if filename == "yolo_03_people.jpg": | Conditional | Checks filename == 'yolo_03_people.jpg'. | Only the matching branch executes in main. | Branch body |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | assert "person" in classes | Assertion | Checks 'person' in classes. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | case_dir = output_dir / path.stem | Assignment / annotation | Updates case_dir from output_dir / path.stem. | Evaluated in main; state changes may affect later calls. | case_dir |
| 214 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 215 | case_dir.mkdir() | Function or method call | Applies case_dir.mkdir to the configured arguments. | Runs when main reaches the expression. | case_dir.mkdir |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | assert cv2.imwrite( | Assertion | Checks cv2.imwrite(str(case_dir / 'annotated.jpg'), annotated). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 218 | str(case_dir / "annotated.jpg"), | Function or method call | Applies str to case_dir / 'annotated.jpg'. | Runs when main reaches the expression. | str |
| 219 | annotated, | Statement / continuation | Contributes annotated, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 220 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | (case_dir / "detections.json").write_text( | Function or method call | Applies (case_dir / 'detections.json').write_text to json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + '\\n'. | Runs when main reaches the expression. | (case_dir / 'detections.json').write_text |
| 223 | json.dumps( | Function or method call | Applies json.dumps to result. | Runs when main reaches the expression. | json.dumps |
| 224 | result, | Statement / continuation | Contributes result, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 225 | indent=2, | Statement / continuation | Contributes indent=2, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 226 | ensure_ascii=False, | Statement / continuation | Contributes ensure_ascii=False, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 227 | allow_nan=False, | Statement / continuation | Contributes allow_nan=False, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 228 | ) + "\\n", | Statement / continuation | Contributes ) + "\\n", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 229 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 230 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | elapsed_ms = ( | Assignment / annotation | Updates elapsed_ms from result['inference_seconds'] * 1000. | Evaluated in main; state changes may affect later calls. | elapsed_ms |
| 233 | result["inference_seconds"] * 1000 | Statement / continuation | Contributes result["inference_seconds"] * 1000 to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 234 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | rows.append({ | Function or method call | Applies rows.append to {'image': filename, 'width': result['width'], 'height': result['height'], 'detection_count': result['detection_count'], 'classes': sorted(classe…. | Runs when main reaches the expression. | rows.append |
| 237 | "image": filename, | Statement / continuation | Contributes "image": filename, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 238 | "width": result["width"], | Statement / continuation | Contributes "width": result["width"], to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 239 | "height": result["height"], | Statement / continuation | Contributes "height": result["height"], to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 240 | "detection_count": ( | Statement / continuation | Contributes "detection_count": ( to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 241 | result["detection_count"] | Statement / continuation | Contributes result["detection_count"] to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 242 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | "classes": sorted(classes), | Function or method call | Applies sorted to classes. | Runs when main reaches the expression. | sorted |
| 244 | "prediction_ms": elapsed_ms, | Statement / continuation | Contributes "prediction_ms": elapsed_ms, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 245 | "status": "PASS", | Statement / continuation | Contributes "status": "PASS", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 246 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | print("Dimensions:", image.shape) | Function or method call | Applies print to 'Dimensions:', image.shape. | Runs when main reaches the expression. | print |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | print( | Function or method call | Applies print to 'Detections:', result['detection_count']. | Runs when main reaches the expression. | print |
| 251 | "Detections:", | Statement / continuation | Contributes "Detections:", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 252 | result["detection_count"], | Statement / continuation | Contributes result["detection_count"], to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 253 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | print("Classes:", sorted(classes)) | Function or method call | Applies print to 'Classes:', sorted(classes). | Runs when main reaches the expression. | print |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | print( | Function or method call | Applies print to f'Prediction: {elapsed_ms:.2f} ms'. | Runs when main reaches the expression. | print |
| 258 | f"Prediction: {elapsed_ms:.2f} ms" | Statement / continuation | Contributes f"Prediction: {elapsed_ms:.2f} ms" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 259 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | for detection in result["detections"]: | Iteration | Binds detection for members of result['detections']. | Repeats the enclosed operations in main. | Loop body |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | print( | Function or method call | Applies print to f' {detection['class_name']:15s} {detection['confidence']:.2%}'. | Runs when main reaches the expression. | print |
| 264 | f"  {detection['class_name']:15s} " | Statement / continuation | Contributes f" {detection['class_name']:15s} " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 265 | f"{detection['confidence']:.2%}" | Statement / continuation | Contributes f"{detection['confidence']:.2%}" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 266 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | print("[PASS]", filename) | Function or method call | Applies print to '[PASS]', filename. | Runs when main reaches the expression. | print |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | average_ms = statistics.mean( | Assignment / annotation | Updates average_ms from statistics.mean((row['prediction_ms'] for row in rows)). | Evaluated in main; state changes may affect later calls. | average_ms |
| 271 | row["prediction_ms"] | Statement / continuation | Contributes row["prediction_ms"] to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 272 | for row in rows | Statement / continuation | Contributes for row in rows to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 273 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | summary = { | Assignment / annotation | Updates summary from {'status': 'PASS', 'device': args.device, 'network_isolated': True, 'images_tested': len(rows), 'images_passed': len(rows), 'average_prediction_ms': average_ms…. | Evaluated in main; state changes may affect later calls. | summary |
| 276 | "status": "PASS", | Statement / continuation | Contributes "status": "PASS", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 277 | "device": args.device, | Statement / continuation | Contributes "device": args.device, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 278 | "network_isolated": True, | Statement / continuation | Contributes "network_isolated": True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 279 | "images_tested": len(rows), | Function or method call | Applies len to rows. | Runs when main reaches the expression. | len |
| 280 | "images_passed": len(rows), | Function or method call | Applies len to rows. | Runs when main reaches the expression. | len |
| 281 | "average_prediction_ms": average_ms, | Statement / continuation | Contributes "average_prediction_ms": average_ms, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 282 | "results": rows, | Statement / continuation | Contributes "results": rows, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 283 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | (output_dir / "summary.json").write_text( | Function or method call | Applies (output_dir / 'summary.json').write_text to json.dumps(summary, indent=2, allow_nan=False) + '\\n'. | Runs when main reaches the expression. | (output_dir / 'summary.json').write_text |
| 286 | json.dumps( | Function or method call | Applies json.dumps to summary. | Runs when main reaches the expression. | json.dumps |
| 287 | summary, | Statement / continuation | Contributes summary, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 288 | indent=2, | Statement / continuation | Contributes indent=2, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 289 | allow_nan=False, | Statement / continuation | Contributes allow_nan=False, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 290 | ) + "\\n", | Statement / continuation | Contributes ) + "\\n", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 291 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 292 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | lines = [ | Assignment / annotation | Updates lines from ['# Static YOLO Validation', '', '- Status: PASS', f'- Device: {args.device}', '- Network: isolated', f'- Images tested: {len(rows)}', '', '\| Image \| Objects \|…. | Evaluated in main; state changes may affect later calls. | lines |
| 295 | "# Static YOLO Validation", | Statement / continuation | Contributes "# Static YOLO Validation", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 296 | "", | Statement / continuation | Contributes "", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 297 | "- Status: PASS", | Statement / continuation | Contributes "- Status: PASS", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 298 | f"- Device: {args.device}", | Statement / continuation | Contributes f"- Device: {args.device}", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 299 | "- Network: isolated", | Statement / continuation | Contributes "- Network: isolated", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 300 | f"- Images tested: {len(rows)}", | Function or method call | Applies len to rows. | Runs when main reaches the expression. | len |
| 301 | "", | Statement / continuation | Contributes "", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 302 | "\| Image \| Objects \| Classes \| Time \|", | Statement / continuation | Contributes "\| Image \| Objects \| Classes \| Time \|", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 303 | "\|---\|---:\|---\|---:\|", | Statement / continuation | Contributes "\|---\|---:\|---\|---:\|", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 304 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | for row in rows: | Iteration | Binds row for members of rows. | Repeats the enclosed operations in main. | Loop body |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | classes = ", ".join(row["classes"]) | Assignment / annotation | Updates classes from ', '.join(row['classes']). | Evaluated in main; state changes may affect later calls. | classes |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | lines.append( | Function or method call | Applies lines.append to f'\| {row['image']} \| {row['detection_count']} \| {classes or 'None'} \| {row['prediction_ms']:.2f} ms \|'. | Runs when main reaches the expression. | lines.append |
| 311 | f"\| {row['image']} " | Statement / continuation | Contributes f"\| {row['image']} " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 312 | f"\| {row['detection_count']} " | Statement / continuation | Contributes f"\| {row['detection_count']} " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 313 | f"\| {classes or 'None'} " | Statement / continuation | Contributes f"\| {classes or 'None'} " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 314 | f"\| {row['prediction_ms']:.2f} ms \|" | Statement / continuation | Contributes f"\| {row['prediction_ms']:.2f} ms \|" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 315 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | lines.extend([ | Function or method call | Applies lines.extend to ['', '## Limitations', '', '- No complete ground-truth annotations.', '- Fastener detection is exploratory.', '- Single measured prediction per …. | Runs when main reaches the expression. | lines.extend |
| 318 | "", | Statement / continuation | Contributes "", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 319 | "## Limitations", | Statement / continuation | Contributes "## Limitations", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 320 | "", | Statement / continuation | Contributes "", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 321 | "- No complete ground-truth annotations.", | Statement / continuation | Contributes "- No complete ground-truth annotations.", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 322 | "- Fastener detection is exploratory.", | Statement / continuation | Contributes "- Fastener detection is exploratory.", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 323 | "- Single measured prediction per image.", | Statement / continuation | Contributes "- Single measured prediction per image.", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 324 | "- COCO weights have no dedicated fastener classes.", | Statement / continuation | Contributes "- COCO weights have no dedicated fastener classes.", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 325 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | (output_dir / "SUMMARY.md").write_text( | Function or method call | Applies (output_dir / 'SUMMARY.md').write_text to '\\n'.join(lines) + '\\n'. | Runs when main reaches the expression. | (output_dir / 'SUMMARY.md').write_text |
| 328 | "\\n".join(lines) + "\\n", | Function or method call | Applies '\\n'.join to lines. | Runs when main reaches the expression. | '\\n'.join |
| 329 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 330 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 332 | print("\\n========================================") | Function or method call | Applies print to '\\n========================================'. | Runs when main reaches the expression. | print |
| 333 | print(" STATIC YOLO VALIDATION SUMMARY") | Function or method call | Applies print to ' STATIC YOLO VALIDATION SUMMARY'. | Runs when main reaches the expression. | print |
| 334 | print("========================================") | Function or method call | Applies print to '========================================'. | Runs when main reaches the expression. | print |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 | print("Device:", args.device) | Function or method call | Applies print to 'Device:', args.device. | Runs when main reaches the expression. | print |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | print( | Function or method call | Applies print to f'Images passed: {len(rows)}/{len(IMAGES)}'. | Runs when main reaches the expression. | print |
| 339 | f"Images passed: {len(rows)}/{len(IMAGES)}" | Function or method call | Applies len to rows. | Runs when main reaches the expression. | len |
| 340 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | print( | Function or method call | Applies print to f'Average prediction: {average_ms:.2f} ms'. | Runs when main reaches the expression. | print |
| 343 | f"Average prediction: {average_ms:.2f} ms" | Statement / continuation | Contributes f"Average prediction: {average_ms:.2f} ms" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 344 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 345 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 346 | print("Reports:", output_dir) | Function or method call | Applies print to 'Reports:', output_dir. | Runs when main reaches the expression. | print |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | assert len(rows) == len(IMAGES) | Assertion | Checks len(rows) == len(IMAGES). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | print("[PASS] STATIC YOLO VALIDATION") | Function or method call | Applies print to '[PASS] STATIC YOLO VALIDATION'. | Runs when main reaches the expression. | print |
| 351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 352 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 353 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 356 | raise SystemExit(main()) | Exception | Raises SystemExit(main()). | Unwinds until a compatible handler catches it. | Exception handlers |

